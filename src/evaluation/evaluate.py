"""
Step 11 (2026-12-07): models evaluated on the test set of step 10 (data/dataset/test/): a model reads each description
and writes the formula, as in the round trip of step 8 (same prompt, roundtrip.build_messages), and the answer is
compared with the dataset's formula by the same two stages (compare.py, then stlsat for the answers it finds
different). First use: the base models (Luciole, before any fine-tuning), on this machine's CPU.

    generate   one answer per description, written as it arrives to data/processed/evaluation/<model>.jsonl (not
               tracked); a run makes only the answers not stored yet, so an interrupted run goes on where it stopped.
               Greedy decoding (no sampling); generation stops as soon as the answer holds a complete JSON object
               with "formula" (small models go on with notes after it).
    score      data/evaluation/<model>/results.jsonl and report.md, and data/evaluation/summary.md and answers.xlsx
               (every model).
    export     answers.xlsx alone, from the results already written: the correct answers of the test, the correct
               paraphrases next to their original, every answer with its outcome.

Reading an answer (extract_formula): text inside <think> ... </think> is left out; the formula is that of the first
JSON object with a non-empty "formula", wherever it is. `strict_format` says whether the answer is only that JSON
(roundtrip.check_answer, what the round trip asks of its models). Since generation stops once the JSON is closed,
what a model would write after it (small models add notes) is never generated: strict_format is False only for text
before the JSON, or no JSON at all.

Correct: as a match of the round trip (roundtrip.matched): level equivalent, renamed or near, or the same meaning for
stlsat, with the dataset's formula or with one of its alternatives (step 10, alternatives.jsonl: the other formulas
accepted for an ambiguous description). level, sat and the rest are those of the dataset's formula; `alternative` is
the alternative the answer matched, when only an alternative made it correct. The report reads the test per complexity (step 10) and as the plain mean of the four (each counts the same);
the paraphrases (a separate part of the test) apart.
"""
import copy
import json
import re
import time
from pathlib import Path

from config import DATA_DIR, PROCESSED_DIR
from src.dataset.sets import ILLEGAL_XML, read_jsonl, write_jsonl
from src.dataset.testset import QUOTA, TEST_DIR
from src.evaluation import roundtrip
from src.evaluation.compare import compare
from src.evaluation.stlgen import parse_many
from src.extraction.records import item_key, parse_model

PARTS = {"test": TEST_DIR / "test.jsonl", "paraphrases": TEST_DIR / "paraphrases.jsonl"}
ANSWERS_DIR = PROCESSED_DIR / "evaluation"
RESULTS_DIR = DATA_DIR / "evaluation"
MAX_NEW_TOKENS = 256
THINK = re.compile(r"<think>.*?(</think>|$)", re.DOTALL)
LEVELS = ("equivalent", "renamed", "near", "different", "unparseable")


# ---------------------------------------------------------------- the descriptions and the answers

def items(part: str) -> list[dict]:
    """One item per description of a part of the test: what the model reads and the formula to compare with."""
    out = []
    for r in read_jsonl(PARTS[part]):
        messages = roundtrip.build_messages(r["nl"])
        out.append({"part": part, "id": r["id"], "nl": r["nl"], "stl": r["stl"], "formula_id": r["formula_id"],
                    "augmented_from": r.get("augmented_from"), "complexity": r["complexity"],
                    "domain": r.get("domain"), "alternatives": r.get("alternatives", []), "messages": messages,
                    "key": item_key(messages)})
    return out


def answers_path(model: str) -> Path:
    return ANSWERS_DIR / f"{model}.jsonl"


def _answer_lines(path: Path) -> tuple[list[dict], bool]:
    """(the answers of a file, whether its last line is cut). A job stopped while writing (the HPC's jobs can be
    stopped and requeued at any time) leaves its last line cut: that line is not an answer. A broken line elsewhere
    is an error."""
    lines = path.read_text(encoding="utf-8").splitlines()
    rows, last_cut = [], False
    for n, line in enumerate(lines):
        if not line.strip():
            continue
        try:
            rows.append(json.loads(line))
        except json.JSONDecodeError:
            if n != len(lines) - 1:
                raise
            last_cut = True
    return rows, last_cut


def read_answers(model: str) -> dict[str, dict]:
    """id -> the stored answer of the model (the last one, when stored twice)."""
    path = answers_path(model)
    return {r["id"]: r for r in _answer_lines(path)[0]} if path.exists() else {}


def drop_cut_line(path: Path) -> bool:
    """Rewrites the file without its last line when that line is cut (so that the next answer starts on a line of
    its own); -> whether it was."""
    if not path.exists():
        return False
    rows, last_cut = _answer_lines(path)
    text = path.read_text(encoding="utf-8")
    if last_cut or (text and not text.endswith("\n")):   # also a whole answer stopped before its newline
        write_jsonl(rows, path)
    return last_cut


def extract_formula(text: str) -> tuple[str | None, bool]:
    """(the formula of the first JSON object with a non-empty "formula", or None; whether the answer is that JSON
    only). Text inside <think> ... </think> (or after an unclosed <think>) is left out."""
    visible = THINK.sub("", text)
    strict = roundtrip.check_answer(visible)[0] is not None
    decoder = json.JSONDecoder()
    for match in re.finditer(r"\{", visible):
        try:
            value, _ = decoder.raw_decode(visible, match.start())
        except ValueError:
            continue
        if isinstance(value, dict) and isinstance(value.get("formula"), str) and value["formula"].strip():
            return value["formula"].strip(), strict
    return None, strict


# ---------------------------------------------------------------- generation with transformers (CPU or one GPU)

def known_architecture(path: str) -> bool:
    """Whether transformers has its own implementation of the model's architecture (model_type of its config.json)."""
    from transformers.models.auto.configuration_auto import CONFIG_MAPPING
    model_type = json.loads((Path(path) / "config.json").read_text(encoding="utf-8")).get("model_type")
    return model_type in CONFIG_MAPPING


class TransformersModel:
    """A local model (a Hugging Face folder) answering one description at a time. The tokens shared by every prompt
    (the system prompt, about 1,000 tokens) are read once and their cache is reused (copied) for each description,
    which on CPU takes most of the time otherwise. Models whose cache can't be copied (none known yet) read the
    whole prompt each time."""

    def __init__(self, path: str, dtype: str | None = None, max_new_tokens: int = MAX_NEW_TOKENS):
        import torch
        from transformers import AutoModelForCausalLM, AutoTokenizer
        self.torch = torch
        self.tokenizer = AutoTokenizer.from_pretrained(path)
        # on GPUs (the HPC) the model is spread over every GPU the job has (device_map "auto", needs accelerate),
        # in bfloat16; without a GPU it stays on CPU, in float32
        gpus = torch.cuda.device_count() if torch.cuda.is_available() else 0
        dtype = dtype or ("bfloat16" if gpus else "float32")
        # use_kernels False: transformers' plain torch layers. Otherwise, when the `kernels` package is installed,
        # transformers fetches optimized layers from the Hub (kernels-community/...) for the models it has some for
        # (Qwen3-MoE: rotary), which fails offline (HF_HUB_OFFLINE on the HPC) and would make models differ by more
        # than their weights
        load = {"dtype": getattr(torch, dtype), "use_kernels": False} | ({"device_map": "auto"} if gpus else {})
        # transformers' own implementation when it knows the architecture: the code shipped with a model may need
        # GPU-only libraries (Luciole-8B-Instruct's modeling_nemotron_h.py imports mamba_ssm), while transformers'
        # nemotron_h runs on CPU. Decided before loading (not by trying and catching an error: a model half loaded on
        # the GPUs would stay there while the second try loads it again)
        self.remote_code = not known_architecture(path)
        self.model = AutoModelForCausalLM.from_pretrained(path, trust_remote_code=self.remote_code, **load)
        self.model.eval()
        self.device = self.model.device   # where the inputs go (the first GPU when the model is spread)
        self.max_new_tokens = max_new_tokens
        self.settings = {"backend": "transformers", "dtype": dtype, "decoding": "greedy",
                         "max_new_tokens": max_new_tokens, "model_code": "own" if self.remote_code else "transformers",
                         "device": f"cuda x{gpus} ({torch.cuda.get_device_name(0)})" if gpus else "cpu"}
        self.prefix, self.cache = None, None

    def _ids(self, messages: list[dict]):
        return self.tokenizer.apply_chat_template(messages, add_generation_prompt=True, return_tensors="pt",
                                                  return_dict=True)["input_ids"]

    def prepare_prefix(self, sample: list[list[dict]]):
        """The cache of the tokens every prompt starts with (found from two prompts), minus the last one (generate
        needs at least one token of the prompt not cached)."""
        if len(sample) < 2:
            return
        a, b = self._ids(sample[0])[0], self._ids(sample[1])[0]
        n = 0
        while n < min(len(a), len(b)) and a[n] == b[n]:
            n += 1
        if n < 2:
            return
        self.prefix = a[: n - 1]
        try:
            with self.torch.no_grad():
                self.cache = self.model(self.prefix.unsqueeze(0).to(self.device), use_cache=True).past_key_values
        except Exception:   # a model whose cache can't be built this way: no reuse
            self.prefix, self.cache = None, None

    def answer(self, messages: list[dict]) -> dict:
        from transformers import StoppingCriteria, StoppingCriteriaList
        ids = self._ids(messages)
        tokenizer, start = self.tokenizer, ids.shape[1]

        class JsonClosed(StoppingCriteria):
            def __call__(self, input_ids, scores, **kwargs):
                text = tokenizer.decode(input_ids[0, start:], skip_special_tokens=True)
                return extract_formula(text)[0] is not None and text.rstrip().endswith("}")

        kwargs = {"max_new_tokens": self.max_new_tokens, "do_sample": False, "temperature": None, "top_p": None,
                  "top_k": None, "stopping_criteria": StoppingCriteriaList([JsonClosed()]),
                  "pad_token_id": tokenizer.pad_token_id}
        cached = self.cache is not None and ids.shape[1] > len(self.prefix) \
            and bool((ids[0, : len(self.prefix)] == self.prefix).all())
        if cached:
            kwargs["past_key_values"] = copy.deepcopy(self.cache)
        started = time.time()
        ids = ids.to(self.device)   # compared with the prefix above on CPU, where both are
        with self.torch.no_grad():
            out = self.model.generate(input_ids=ids, attention_mask=self.torch.ones_like(ids), **kwargs)
        new = out[0, start:].cpu()
        return {"raw_answer": tokenizer.decode(new, skip_special_tokens=True), "prompt_tokens": int(start),
                "output_tokens": int(len(new)), "seconds": round(time.time() - started, 2),
                "prefix_cached": cached}


def generate(model_path: str, parts: list[str], limit: int | None = None, dtype: str | None = None,
             max_new_tokens: int = MAX_NEW_TOKENS) -> None:
    """Answers of the model (a local folder) to every description of the parts not answered yet, appended to
    data/processed/evaluation/<folder name>.jsonl one by one. dtype: None for bfloat16 on GPU, float32 on CPU."""
    name = Path(model_path).name
    if drop_cut_line(answers_path(name)):
        print(f"{name}: the last line of {answers_path(name).name} was cut (a stopped run): left out")
    todo_all = [i for part in parts for i in items(part)]
    stored = read_answers(name)
    todo = [i for i in todo_all if stored.get(i["id"], {}).get("key") != i["key"]]
    if limit is not None:
        todo = todo[:limit]
    print(f"{name}: {len(todo)} of {len(todo_all)} descriptions to answer ({', '.join(parts)})")
    if not todo:
        return
    started = time.time()
    llm = TransformersModel(model_path, dtype, max_new_tokens)
    print(f"  loaded in {time.time() - started:.0f} s")
    llm.prepare_prefix([i["messages"] for i in todo_all[:2]])
    print(f"  shared prompt prefix: {0 if llm.prefix is None else len(llm.prefix)} tokens, read once")
    path = answers_path(name)
    path.parent.mkdir(parents=True, exist_ok=True)
    started = time.time()
    for n, item in enumerate(todo, 1):
        answer = llm.answer(item["messages"])
        formula, strict = extract_formula(answer["raw_answer"])
        row = {"id": item["id"], "part": item["part"], "model": name, "key": item["key"], "settings": llm.settings,
               **answer, "formula": formula, "strict_format": strict}
        with open(path, "a", encoding="utf-8") as f:
            f.write(json.dumps(row, ensure_ascii=False) + "\n")
        elapsed = time.time() - started
        print(f"  {n}/{len(todo)} {item['id']} {answer['seconds']:.1f} s, {answer['output_tokens']} tokens "
              f"(left: about {elapsed / n * (len(todo) - n) / 60:.0f} min)", flush=True)


# ---------------------------------------------------------------- generation through OpenRouter (API models)

def api_name(spec: str) -> str:
    """'anthropic/claude-sonnet-5.5:off' -> 'claude-sonnet-5.5' (the name of its answers file); a reasoning level
    other than off is kept in the name ('...-medium'), so that two levels of one model are two models here."""
    model, reasoning = parse_model(spec)
    return model.split("/")[-1] + ("" if reasoning == "off" else f"-{reasoning}")


def generate_api(spec: str, parts: list[str], limit: int | None = None, workers: int = 8,
                 budget: float = 5.0) -> None:
    """Answers of a model called through OpenRouter (spec: 'provider/model:reasoning', as in steps 5, 8, 9) to every
    description of the parts not answered yet, appended to data/processed/evaluation/<api_name>.jsonl as they arrive.
    The call is the round trip's (roundtrip.ask: same prompt, strict JSON schema when the provider takes it); the
    formula is read from the answer as for the local models (extract_formula). A call that fails (network,
    provider) is not stored: the next run makes it again. No new call starts once `budget` dollars are spent."""
    from concurrent.futures import ThreadPoolExecutor, as_completed
    import threading
    from src.extraction.extractor import LOWEST_REASONING, ExtractionError
    model, reasoning = parse_model(spec)
    name = api_name(spec)
    path = answers_path(name)
    if drop_cut_line(path):
        print(f"{name}: the last line of {path.name} was cut (a stopped run): left out")
    todo_all = [i for part in parts for i in items(part)]
    stored = read_answers(name)
    todo = [i for i in todo_all if stored.get(i["id"], {}).get("key") != i["key"]]
    if limit is not None:
        todo = todo[:limit]
    print(f"{name}: {len(todo)} of {len(todo_all)} descriptions to answer ({', '.join(parts)}), "
          f"{model} reasoning {reasoning}")
    if not todo:
        return
    settings = {"backend": "openrouter", "model": model, "reasoning": reasoning,
                "max_new_tokens": roundtrip.MAX_OUTPUT_TOKENS}
    stop, spent, failed = threading.Event(), 0.0, 0

    def call(item):
        if stop.is_set():
            return item, None
        try:
            return item, roundtrip.ask(model, reasoning, item["messages"], keep_raw=True)
        except ExtractionError as exc:
            return item, exc

    path.parent.mkdir(parents=True, exist_ok=True)
    started = time.time()
    with open(path, "a", encoding="utf-8") as f, ThreadPoolExecutor(max_workers=workers) as pool:
        for n, future in enumerate(as_completed([pool.submit(call, i) for i in todo]), 1):
            item, answer = future.result()
            if answer is None:
                continue
            if isinstance(answer, ExtractionError):
                failed += 1
                print(f"  {n}/{len(todo)} {item['id']} FAILED: {answer}", flush=True)
                continue
            formula, strict = extract_formula(answer["raw_answer"])
            # ask's fallback (a model that can't answer without reasoning, as Sonnet 5.5): the level really used
            used = settings | ({"reasoning": LOWEST_REASONING} if any("without reasoning" in n for n in answer["notes"])
                               else {})
            row = {"id": item["id"], "part": item["part"], "model": name, "key": item["key"], "settings": used,
                   "raw_answer": answer["raw_answer"], "prompt_tokens": answer["input_tokens"],
                   **{k: answer[k] for k in ("output_tokens", "reasoning_tokens", "seconds", "cost", "notes",
                                             "problems")},
                   "formula": formula, "strict_format": strict}
            f.write(json.dumps(row, ensure_ascii=False) + "\n")
            f.flush()
            spent += answer["cost"]
            print(f"  {n}/{len(todo)} {item['id']} {answer['seconds']:.1f} s, {answer['output_tokens']} tokens, "
                  f"${spent:.3f} spent{'' if formula else ' (no formula)'}", flush=True)
            if spent >= budget and not stop.is_set():
                stop.set()
                print(f"  budget of ${budget:g} reached: no new call is started. Run again to go on.")
    print(f"{name}: done in {time.time() - started:.0f} s, ${spent:.3f}"
          + (f"; {failed} calls failed: run again to retry them" if failed else ""))


# ---------------------------------------------------------------- scoring

def cut(answer: dict) -> bool:
    """The answer stopped at the token limit (max_new_tokens), the model still writing, rather than by itself."""
    limit = (answer.get("settings") or {}).get("max_new_tokens")
    return bool(limit) and (answer.get("output_tokens") or 0) >= limit


def score(model: str, use_sat: bool = True, workers: int = 8) -> list[dict]:
    """One row per description answered: the answer, the comparator's level, stlsat's outcome, correct."""
    stored = read_answers(model)
    all_items = [i for part in PARTS if PARTS[part].exists() for i in items(part)]
    answered = [i for i in all_items if i["id"] in stored and stored[i["id"]]["key"] == i["key"]]
    # one comparison per formula accepted: the dataset's, then each alternative
    checks = [(item, stl) for item in answered for stl in [item["stl"], *item["alternatives"]]]
    references = roundtrip.reference_trees([{"stl": stl} for _, stl in checks])
    parsed = parse_many({i["id"]: stored[i["id"]]["formula"] for i in answered if stored[i["id"]]["formula"]})
    rows = []
    for item, stl in checks:
        answer = stored[item["id"]]
        formula = answer["formula"]
        p = parsed.get(item["id"])
        tree = p["ast"] if p and p["ok"] else None
        verdict = compare(references[stl], tree)
        v = {"formula": formula, **verdict, "tree": tree,
             "error": None if formula is None else (None if p["ok"] else p["error"])}
        rows.append({"id": item["id"], "part": item["part"], "formula_id": item["formula_id"],
                     "augmented_from": item["augmented_from"], "complexity": item["complexity"],
                     "domain": item["domain"], "nl": item["nl"], "stl": stl, "stl_flag": None,
                     "raw_answer": answer["raw_answer"], "strict_format": answer["strict_format"],
                     "seconds": answer.get("seconds"), "output_tokens": answer.get("output_tokens"),
                     "cut": cut(answer), "models": {model: v}})
    if use_sat:
        roundtrip.add_sat(rows, references, workers)
    by_id = {}
    for row in rows:
        v = row.pop("models")[model]
        v.pop("tree", None)
        v.setdefault("sat", None)
        by_id.setdefault(row["id"], []).append((row, v))
    out = []
    for item in answered:
        (row, v), *others = by_id[item["id"]]
        alternative = None if roundtrip.matched(v) else next(
            (r["stl"] for r, w in others if roundtrip.matched(w)), None)
        out.append(row | {k: v.get(k) for k in ("formula", "level", "mapping", "near", "swapped", "error", "sat",
                                                "sat_mapping", "sat_reason")}
                   | {"correct": roundtrip.matched(v) or alternative is not None, "alternative": alternative})
    return out


def _complexity_label(c: int) -> str:
    return "4+" if c >= 4 else str(c)


def accuracy_by_complexity(rows: list[dict]) -> tuple[dict[int, tuple[int, int]], float | None]:
    """complexity -> (correct, answered), and the plain mean of the accuracies of the complexities answered."""
    table = {}
    for c in sorted(QUOTA):
        rs = [r for r in rows if r["complexity"] == c]
        table[c] = (sum(r["correct"] for r in rs), len(rs))
    shares = [ok / n for ok, n in table.values() if n]
    return table, (sum(shares) / len(shares) if shares else None)


def _pct(ok: int, n: int) -> str:
    return f"{ok}/{n} ({ok / n:.0%})" if n else "-"


def _cell(text) -> str:
    return "" if text is None else str(text).replace("|", "\\|").replace("\n", " ")


def report(model: str, rows: list[dict]) -> str:
    lines = [f"# {model} on the test set", "",
             "Each description of the test set (step 10) given to the model with the round trip's prompt; the answer "
             "compared with the dataset's formula by the comparator, then stlsat (`src/evaluation/evaluate.py`). "
             "Correct: equivalent, renamed or near, or the same meaning for stlsat. Mean over complexities: the plain "
             "mean of the four accuracies, each counting the same. Strict format: the answer is the JSON alone "
             "(generation stops when the JSON is closed, so only text before it counts against).", ""]
    settings = next((r for r in read_answers(model).values()), {}).get("settings")
    if settings:
        lines += [f"Generation: {', '.join(f'{k} {v}' for k, v in settings.items())}.", ""]
    for part in PARTS:
        rs = [r for r in rows if r["part"] == part]
        if not rs:
            continue
        table, macro = accuracy_by_complexity(rs)
        total = sum(n for _, n in table.values())
        expected = len(read_jsonl(PARTS[part]))
        lines += [f"## {'Test' if part == 'test' else 'Paraphrases'}", ""]
        if total < expected:
            lines += [f"**Partial:** {total} of {expected} descriptions answered so far.", ""]
        lines += ["| Complexity | Correct | Answer in strict format | No formula found | Formula stlgen can't read |",
                  "|---|---|---|---|---|"]
        for c, (ok, n) in table.items():
            sub = [r for r in rs if r["complexity"] == c]
            lines.append(f"| {_complexity_label(c)} | {_pct(ok, n)} | {_pct(sum(r['strict_format'] for r in sub), n)} "
                         f"| {sum(r['formula'] is None for r in sub)} | "
                         f"{sum(r['formula'] is not None and r['level'] == 'unparseable' for r in sub)} |")
        ok_all = sum(r["correct"] for r in rs)
        lines += [f"| all | {_pct(ok_all, len(rs))} | {_pct(sum(r['strict_format'] for r in rs), len(rs))} | "
                  f"{sum(r['formula'] is None for r in rs)} | "
                  f"{sum(r['formula'] is not None and r['level'] == 'unparseable' for r in rs)} |", "",
                  f"Mean over complexities: **{'-' if macro is None else f'{macro:.1%}'}**.", ""]
        lines += ["| Complexity | " + " | ".join(LEVELS) + " | of the different, same meaning for stlsat |",
                  "|---|" + "---|" * (len(LEVELS) + 1)]
        for c in sorted(QUOTA):
            sub = [r for r in rs if r["complexity"] == c]
            lines.append(f"| {_complexity_label(c)} | " + " | ".join(str(sum(r["level"] == lv for r in sub))
                                                                for lv in LEVELS)
                         + f" | {sum(r['level'] == 'different' and r['sat'] == 'equivalent' for r in sub)} |")
        generic = [r for r in rs if r["domain"] == "generic"]
        specific = [r for r in rs if r["domain"] != "generic"]
        lines += ["", f"Generic domain: {_pct(sum(r['correct'] for r in generic), len(generic))}; specific: "
                  f"{_pct(sum(r['correct'] for r in specific), len(specific))}.", ""]
        if part == "paraphrases":
            by_original = {}
            for r in rs:
                by_original.setdefault(r["augmented_from"], []).append(r["correct"])
            all_ok = sum(all(v) for v in by_original.values())
            none_ok = sum(not any(v) for v in by_original.values())
            lines += [f"Per original description ({len(by_original)}): every paraphrase correct {all_ok}, none "
                      f"{none_ok}, some {len(by_original) - all_ok - none_ok}.", ""]
    test = [r for r in rows if r["part"] == "test"]
    if test:
        lines += ["## The answers (test)", "",
                  "| Complexity | id | dataset's formula | model's formula | level | stlsat | correct | answer as written |",
                  "|---|---|---|---|---|---|---|---|"]
        for r in sorted(test, key=lambda r: (r["complexity"], r["id"])):
            lines.append(f"| {_complexity_label(r['complexity'])} | {r['id']} | `{_cell(r['stl'])}` | "
                         f"{'`' + _cell(r['formula']) + '`' if r['formula'] else '-'} | {r['level']} | "
                         f"{_cell(r['sat']) or '-'} | {_correct_cell(r)} | "
                         f"{_cell(r['raw_answer'][:300])} |")
    return "\n".join(lines) + "\n"


def _correct_cell(row: dict) -> str:
    if not row["correct"]:
        return "no"
    return f"yes, as the alternative `{_cell(row['alternative'])}`" if row.get("alternative") else "yes"


def summary(models: dict[str, list[dict]]) -> str:
    lines = ["# Models on the test set", "",
             "Correct answers per complexity of the test (step 10); mean: the plain mean of the four. Each model's "
             "report: `data/evaluation/<model>/report.md`.", "",
             "| Model | " + " | ".join(f"complexity {_complexity_label(c)}" for c in sorted(QUOTA))
             + " | all | mean | paraphrases: all | paraphrases: mean |", "|---|" + "---|" * (len(QUOTA) + 4)]
    for model, rows in sorted(models.items()):
        test = [r for r in rows if r["part"] == "test"]
        para = [r for r in rows if r["part"] == "paraphrases"]
        table, macro = accuracy_by_complexity(test)
        _, para_macro = accuracy_by_complexity(para)
        lines.append(f"| {model} | " + " | ".join(_pct(*table[c]) for c in sorted(QUOTA))
                     + f" | {_pct(sum(r['correct'] for r in test), len(test))} | "
                     f"{'-' if macro is None else f'{macro:.1%}'} | "
                     f"{_pct(sum(r['correct'] for r in para), len(para))} | "
                     f"{'-' if para_macro is None else f'{para_macro:.1%}'} |")
    lines += ["", "## Why the answers are wrong", "",
              "Each answer by its outcome (share of the answers given). Wrong formula: stlgen reads it, but it is not "
              "the dataset's formula (comparator and stlsat). Unreadable formula: the answer has a formula, but stlgen "
              "can't read it (made-up notation, quantifiers, `x(t)`, ...). No formula, cut at the token limit: the "
              "model was still writing (mostly prose) when it reached its limit of new tokens. No formula, broken "
              "JSON: the model stopped by itself, but no JSON with a formula can be read in its answer.", ""]
    for part in PARTS:
        lines += [f"### {'Test' if part == 'test' else 'Paraphrases'}", "",
                  "| Model | answers | " + " | ".join(REASONS) + " |", "|---|---|" + "---|" * len(REASONS)]
        for model, rows in sorted(models.items()):
            rs = [r for r in rows if r["part"] == part]
            counts = [sum(reason(r) == name for r in rs) for name in REASONS]
            lines.append(f"| {model} | {len(rs)} | " + " | ".join(
                f"{n} ({n / len(rs):.0%})" if rs else "-" for n in counts) + " |")
        lines.append("")
    return "\n".join(lines).rstrip("\n") + "\n"


REASONS = ("correct", "wrong formula", "unreadable formula", "no formula: cut at the token limit",
           "no formula: broken JSON")


def reason(row: dict) -> str:
    """The outcome (outcome()), with no formula split by why: cut at the token limit, or a JSON that can't be read."""
    o = outcome(row)
    if o != "no formula":
        return o
    return "no formula: cut at the token limit" if row.get("cut") else "no formula: broken JSON"


def write(models: list[str] | None = None, use_sat: bool = True) -> dict[str, list[dict]]:
    """Scores the models (default: every model with stored answers) and writes their results and the summary."""
    if models is None:
        models = sorted(p.stem for p in ANSWERS_DIR.glob("*.jsonl")) if ANSWERS_DIR.exists() else []
    scored = {}
    for model in models:
        rows = score(model, use_sat)
        folder = RESULTS_DIR / model
        folder.mkdir(parents=True, exist_ok=True)
        write_jsonl(rows, folder / "results.jsonl")
        (folder / "report.md").write_text(report(model, rows), encoding="utf-8")
        scored[model] = rows
    if RESULTS_DIR.exists():
        every = {p.name: read_jsonl(p / "results.jsonl") for p in RESULTS_DIR.iterdir()
                 if (p / "results.jsonl").exists()}
        (RESULTS_DIR / "summary.md").write_text(summary(every), encoding="utf-8")
        export(every)
    return scored


# ---------------------------------------------------------------- the answers as a spreadsheet

XLSX = RESULTS_DIR / "answers.xlsx"
OUTCOMES = ("correct", "wrong formula", "unreadable formula", "no formula")


def outcome(row: dict) -> str:
    """correct; or wrong: a formula stlgen reads but not the dataset's, one it can't read, or no formula at all."""
    if row["correct"]:
        return "correct"
    if row["formula"] is None:
        return "no formula"
    return "unreadable formula" if row["level"] == "unparseable" else "wrong formula"


def answer_text(row: dict) -> str:
    """The formula the model wrote, or its whole answer when there is no formula in it."""
    return row["formula"] if row["formula"] is not None else row["raw_answer"]


def export_sheets(models: dict[str, list[dict]]) -> dict[str, tuple[list[tuple[str, int]], list[list]]]:
    """sheet -> (columns as (header, width), rows): the correct answers of the test, the correct paraphrases next to
    their original and the model's answer to it, and every answer with its outcome."""
    correct, paraphrases, every = [], [], []
    for model, rows in sorted(models.items()):
        order = sorted(rows, key=lambda r: (r["part"] != "test", r["complexity"], r["id"]))
        test = {r["id"]: r for r in rows if r["part"] == "test"}
        for r in order:
            every.append([model, r["part"], r["id"], r["complexity"], r["nl"], r["stl"], answer_text(r), outcome(r)])
            if r["correct"] and r["part"] == "test":
                correct.append([model, r["id"], r["complexity"], r["nl"], r["stl"], r["formula"],
                                r.get("alternative") or ""])
            if r["correct"] and r["part"] == "paraphrases":
                o = test.get(r["augmented_from"])
                correct_o = "not answered" if o is None else ("yes" if o["correct"] else "no")
                paraphrases.append([model, r["id"], r["complexity"], r["nl"], r["stl"], r["formula"],
                                    r.get("alternative") or "", o["nl"] if o else "", answer_text(o) if o else "",
                                    correct_o])
    base = [("model", 24), ("id", 26), ("complexity", 11), ("description", 60), ("dataset's formula", 40)]
    return {
        "correct answers": (base + [("model's formula", 40), ("alternative matched", 40)], correct),
        "correct paraphrases": (base[:3] + [("paraphrase", 60), ("dataset's formula", 40), ("model's formula", 40),
                                            ("alternative matched", 40), ("original description", 60), ("model's answer to the original", 40),
                                            ("original correct", 12)], paraphrases),
        "all answers": (base[:1] + [("part", 12)] + base[1:] + [("model's answer", 60), ("outcome", 18)], every),
    }


def export(models: dict[str, list[dict]] | None = None, path: Path = XLSX) -> dict[str, int]:
    """data/evaluation/answers.xlsx from the results of every model scored (default). Returns the rows per sheet."""
    from openpyxl import Workbook
    from openpyxl.styles import Alignment, Font
    from openpyxl.utils import get_column_letter

    if models is None:
        models = {p.name: read_jsonl(p / "results.jsonl") for p in RESULTS_DIR.iterdir()
                  if (p / "results.jsonl").exists()}
    book = Workbook()
    book.remove(book.active)
    wrap = Alignment(wrap_text=True, vertical="top")
    counts = {}
    for title, (columns, rows) in export_sheets(models).items():
        sheet = book.create_sheet(title)
        sheet.append([header for header, _ in columns])
        for cell in sheet[1]:
            cell.font = Font(bold=True)
        for row in rows:
            sheet.append([v if isinstance(v, int) else ILLEGAL_XML.sub("", str(v)) for v in row])
        for i, (_, width) in enumerate(columns, 1):
            sheet.column_dimensions[get_column_letter(i)].width = width
        for line in sheet.iter_rows(min_row=2):
            for cell in line:
                cell.alignment = wrap
        sheet.freeze_panes = "B2"
        sheet.auto_filter.ref = sheet.dimensions
        counts[title] = len(rows)
    path.parent.mkdir(parents=True, exist_ok=True)
    book.save(path)
    return counts
