"""
The test set (step 10, decided on 2026-12-07): pairs of set 1 kept out of training, on which models are evaluated
(the base models first, then the fine-tuned ones). Written to data/dataset/test/.

What is in it. Original descriptions of set 1 (set_1/pairs.jsonl), drawn by class of formula, so that no formula of
the test is in training under other names:

    class         formulas the comparator finds the same up to renaming, or near (compare.class_key): F[a,b] mu and
                  F[t_1,t_2] Phi are one class, so are G[0,5] (x < 3) and G[0,5] (y <= 3). A class goes into the test
                  whole: every description of set 1 whose formula is in it.
    complexity    the number of operators in the pattern (G F U R ! && || ->), 1, 2, 3 or 4 (= 4 or more). The
                  test holds about QUOTA descriptions of each: more complex formulas than set 1 has in proportion,
                  since the papers' formulas are likely simpler than real requirements. The result is meant to be
                  read per complexity, and as the plain mean of the four (each counts the same).
    MAX_CLASS     a class with more descriptions than this is never drawn: those are the textbook definitions
                  (F[a,b] phi, G[a,b] phi, phi U[a,b] psi: about 45 descriptions each, from as many papers), which
                  are worth more in training, and one of them would fill a complexity alone.

The classes of each complexity are shuffled (SEED) and taken in order until the quota is reached (it may be passed by
the last class taken). The draw is frozen in selection.json (the formula ids of the classes drawn): later runs read it
and draw nothing, so that a new round trip or a new set 2 or 3 doesn't move the test; --resample draws again. A
description added to set 1 later whose formula falls in a drawn class joins the test.

Paraphrases (step 9) of the test's descriptions go to paraphrases.jsonl, a separate part of the test (robustness: the
same formula worded otherwise); they leave training with their original. Sets 2 and 3 are not looked at yet: which of
their rows fall in a test class is decided when they are regenerated.

Alternatives (2026-12-15). A description can be read in more than one way (W4290087497:F2:D1: "within 10 s after 3 s"
is [3,10] or [3,13]; a percentage written as a fraction). The other formulas a model may write for it are kept by
hand in alternatives.jsonl (tracked), one line per description, original or paraphrase:

    id             the description (<record id>:D<n>, or <record id>:D<n>:A<n> for a paraphrase)
    alternatives   the other formulas accepted, in the dataset's syntax; each must parse with stlgen
    note           why the description is ambiguous, in a few words
    stl_before     the dataset's formula when the alternatives were written, to notice if it changes later

They are written into test.jsonl and paraphrases.jsonl as `alternatives` (an empty list for the others), and step 11
counts an answer correct when it matches the formula or one of them. A paraphrase doesn't take its original's
alternatives: it may have settled the ambiguity (the paraphrases of W4290087497:F2:D1 say "3 to 10 s after"), so each
paraphrase that keeps it is listed on its own. Only the test has alternatives: training and validation don't.
"""
import collections
import json
import random
import re
from pathlib import Path

from src.dataset.sets import DATASET_DIR, SET_1, read_jsonl, write_jsonl
from src.evaluation.compare import class_key
from src.evaluation.stlgen import parse_many

TEST_DIR = DATASET_DIR / "test"
SELECTION = TEST_DIR / "selection.json"
ALTERNATIVES = TEST_DIR / "alternatives.jsonl"
SEED = 20261207
QUOTA = {1: 30, 2: 25, 3: 25, 4: 15}    # descriptions per complexity (4 = 4 operators or more)
MAX_CLASS = 5                           # a class with more descriptions of set 1 is never drawn
OPERATOR = re.compile(r"\b[GFUR]\b|!|&&|\|\||->")


def complexity(pattern: str) -> int:
    """The number of operators in a pattern, 4 for 4 or more."""
    return min(len(OPERATOR.findall(pattern)), 4)


def class_keys(rows: list[dict]) -> dict[str, str]:
    """stl -> the key of its class (compare.class_key, near). A formula stlgen can't read is its own class."""
    texts = sorted({r["stl"] for r in rows})
    parsed = parse_many({t: t for t in texts})
    return {t: class_key(p["ast"]) if p["ok"] else "unparsed: " + t for t, p in parsed.items()}


def classes(rows: list[dict], keys: dict[str, str]) -> dict[str, list[dict]]:
    """class key -> the rows whose formula is in it."""
    out = collections.defaultdict(list)
    for r in rows:
        out[keys[r["stl"]]].append(r)
    return dict(out)


def class_complexity(rows: list[dict]) -> int:
    """The complexity of a class: that of most of its rows, the higher one on a tie (near formulas of one class can
    have different patterns: G[0,inf] around the whole formula, or not)."""
    counts = collections.Counter(complexity(r["pattern"]) for r in rows)
    return max(counts, key=lambda c: (counts[c], c))


def draw(groups: dict[str, list[dict]], seed: int = SEED, quota: dict[int, int] = QUOTA,
         max_class: int = MAX_CLASS) -> dict[int, list[str]]:
    """complexity -> the keys of the classes drawn. Classes are visited in the order of their smallest formula id,
    then shuffled, so the draw depends only on the seed and the classes."""
    rng = random.Random(seed)
    by_complexity = collections.defaultdict(list)
    for key, rows in groups.items():
        if len(rows) <= max_class:
            by_complexity[class_complexity(rows)].append(key)
    out = {}
    for c in sorted(quota):
        keys = sorted(by_complexity[c], key=lambda k: min(r["formula_id"] for r in groups[k]))
        rng.shuffle(keys)
        taken, count = [], 0
        for key in keys:
            if count >= quota[c]:
                break
            taken.append(key)
            count += len(groups[key])
        out[c] = taken
    return out


def read_selection(path: Path = SELECTION) -> dict | None:
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else None


def write_selection(drawn: dict[int, list[str]], groups: dict[str, list[dict]], path: Path = SELECTION):
    """The draw, as the formula ids of each class drawn (keys are internal texts, ids are what a reader knows)."""
    selection = {"seed": SEED, "quota": QUOTA, "max_class": MAX_CLASS, "classes": {
        str(c): [sorted({r["formula_id"] for r in groups[k]}) for k in keys] for c, keys in drawn.items()}}
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(selection, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")


def selected_keys(selection: dict, rows: list[dict], keys: dict[str, str]) -> tuple[set[str], list[str]]:
    """(the class keys of a frozen selection, the formula ids it names that set 1 no longer has)."""
    key_of = {r["formula_id"]: keys[r["stl"]] for r in rows}
    found, missing = set(), []
    for ids in selection["classes"].values():
        for ids_of_class in ids:
            for formula_id in ids_of_class:
                if formula_id in key_of:
                    found.add(key_of[formula_id])
                else:
                    missing.append(formula_id)
    return found, missing


def test_rows(originals: list[dict], paraphrases: list[dict], test_keys: set[str],
              keys: dict[str, str]) -> tuple[list[dict], list[dict]]:
    """(the originals in the test, their paraphrases), each with `complexity`."""
    test = [r | {"complexity": complexity(r["pattern"])} for r in originals if keys[r["stl"]] in test_keys]
    ids = {r["id"] for r in test}
    para = [r | {"complexity": complexity(r["pattern"])} for r in paraphrases if r["augmented_from"] in ids]
    return test, para


def read_alternatives(path: Path = ALTERNATIVES) -> dict[str, dict]:
    """id -> its line of alternatives.jsonl; {} without the file."""
    return {d["id"]: d for d in read_jsonl(path)} if path.exists() else {}


def apply_alternatives(test: list[dict], para: list[dict], alternatives: dict[str, dict],
                       parsed: dict[str, dict]) -> list[str]:
    """
    Gives every row of the test and of the paraphrases its `alternatives` (in place), and returns the warnings: an id
    not in the test, a formula changed since (stl_before), an alternative stlgen can't read or the same text as the
    formula (left out). `parsed`: stlgen's answer for each alternative.
    """
    warnings = []
    rows = {r["id"]: r for r in test + para}
    for r in rows.values():
        r["alternatives"] = []
    for identifier, entry in sorted(alternatives.items()):
        row = rows.get(identifier)
        if row is None:
            warnings.append(f"{identifier}: not in the test (alternatives.jsonl)")
            continue
        if entry.get("stl_before") and entry["stl_before"] != row["stl"]:
            warnings.append(f"{identifier}: the formula is now {row['stl']!r}, was {entry['stl_before']!r} "
                            "when its alternatives were written")
        for stl in entry["alternatives"]:
            if stl == row["stl"]:
                warnings.append(f"{identifier}: alternative {stl!r} is the formula itself (left out)")
            elif not parsed[stl]["ok"]:
                warnings.append(f"{identifier}: alternative {stl!r} doesn't parse (left out): "
                                f"{parsed[stl]['error'][:120]}")
            elif stl not in row["alternatives"]:
                row["alternatives"].append(stl)
    return warnings


def build(resample: bool = False) -> dict:
    """Draws (or reads) the test and writes data/dataset/test/: test.jsonl, paraphrases.jsonl, selection.json,
    report.md. -> what the report needs."""
    originals = read_jsonl(DATASET_DIR / SET_1 / "pairs.jsonl")
    paraphrases = read_jsonl(DATASET_DIR / SET_1 / "augmented" / "pairs.jsonl")
    keys = class_keys(originals)
    groups = classes(originals, keys)
    selection = None if resample else read_selection()
    missing = []
    if selection is None:
        drawn = draw(groups)
        write_selection(drawn, groups)
        test_keys = {k for ks in drawn.values() for k in ks}
        drawn_now = True
    else:
        test_keys, missing = selected_keys(selection, originals, keys)
        drawn_now = False
    test, para = test_rows(originals, paraphrases, test_keys, keys)
    alternatives = read_alternatives()
    texts = sorted({stl for entry in alternatives.values() for stl in entry["alternatives"]})
    alternative_warnings = apply_alternatives(test, para, alternatives, parse_many({t: t for t in texts}))
    write_jsonl(test, TEST_DIR / "test.jsonl")
    write_jsonl(para, TEST_DIR / "paraphrases.jsonl")
    info = {"originals": originals, "paraphrases": paraphrases, "groups": groups, "keys": keys,
            "test": test, "para": para, "test_keys": test_keys, "missing": missing, "drawn_now": drawn_now,
            "alternative_warnings": alternative_warnings}
    (TEST_DIR / "report.md").write_text(report(info), encoding="utf-8")
    return info


# ---------------------------------------------------------------- report

def _cell(text: str) -> str:
    return str(text).replace("|", "\\|").replace("\n", " ")


def report(info: dict) -> str:
    test, para, groups, keys = info["test"], info["para"], info["groups"], info["keys"]
    originals = info["originals"]
    big = {k for k, rows in groups.items() if len(rows) > MAX_CLASS}
    lines = ["# Test set", "",
             "Descriptions of set 1 kept out of training (step 10, `src/dataset/testset.py`): drawn by class of formula "
             "(the same up to renaming, or near, for the comparator), about "
             + ", ".join(f"{q} of complexity {c if c < 4 else '4+'}" for c, q in QUOTA.items())
             + f" (complexity: operators in the pattern). Classes with more than {MAX_CLASS} descriptions are never "
             f"drawn. Seed {SEED}; the draw is frozen in `selection.json`.", ""]
    if info["missing"]:
        lines += [f"**Warning:** {len(info['missing'])} formula ids of `selection.json` are no longer in set 1: "
                  + ", ".join(info["missing"]), ""]
    lines += ["## Size", "",
              "| Complexity | Set 1 descriptions | Set 1 classes | In the test: descriptions | classes | formulas | "
              "paraphrases | share of set 1 |", "|---|---|---|---|---|---|---|---|"]
    for c in sorted(QUOTA):
        rows_c = [r for r in originals if complexity(r["pattern"]) == c]
        classes_c = {k for k, rows in groups.items() if class_complexity(rows) == c}
        t = [r for r in test if r["complexity"] == c]
        p = [r for r in para if r["complexity"] == c]
        share = f"{len(t) / len(rows_c):.0%}" if rows_c else "-"
        lines.append(f"| {c if c < 4 else '4+'} | {len(rows_c)} | {len(classes_c)} | {len(t)} | "
                     f"{len({keys[r['stl']] for r in t})} | {len({r['formula_id'] for r in t})} | {len(p)} | {share} |")
    lines.append(f"| all | {len(originals)} | {len(groups)} | {len(test)} | "
                 f"{len({keys[r['stl']] for r in test})} | {len({r['formula_id'] for r in test})} | {len(para)} | "
                 f"{len(test) / len(originals):.0%} |")
    lines += ["", f"Never drawn ({len(big)} classes with more than {MAX_CLASS} descriptions, "
              f"{sum(len(groups[k]) for k in big)} descriptions): "
              + "; ".join(f"`{groups[k][0]['stl']}` ({len(groups[k])})"
                          for k in sorted(big, key=lambda k: -len(groups[k]))), ""]
    lines += ["## Domain", "", "| Complexity | generic | specific |", "|---|---|---|"]
    for c in sorted(QUOTA):
        t = [r for r in test if r["complexity"] == c]
        generic = sum(r["domain"] == "generic" for r in t)
        lines.append(f"| {c if c < 4 else '4+'} | {generic} | {len(t) - generic} |")
    all_generic = sum(r["domain"] == "generic" for r in originals)
    lines += ["", f"Set 1 as a whole: {all_generic} generic, {len(originals) - all_generic} specific.", ""]
    with_alternatives = [r for r in test + para if r["alternatives"]]
    lines += ["## Alternatives", "",
              f"Descriptions with other accepted formulas (`alternatives.jsonl`, written by hand): "
              f"{sum(bool(r['alternatives']) for r in test)} of the test, "
              f"{sum(bool(r['alternatives']) for r in para)} paraphrases.", ""]
    if with_alternatives:
        lines += ["| id | formula | alternatives |", "|---|---|---|"]
        for r in with_alternatives:
            lines.append(f"| {r['id']} | `{_cell(r['stl'])}` | "
                         + "<br>".join(f"`{_cell(a)}`" for a in r["alternatives"]) + " |")
        lines.append("")
    lines += ["## The descriptions", "", "| Complexity | id | formula | description |", "|---|---|---|---|"]
    for r in sorted(test, key=lambda r: (r["complexity"], r["pattern"], r["id"])):
        lines.append(f"| {r['complexity'] if r['complexity'] < 4 else '4+'} | {r['id']} | `{_cell(r['stl'])}` | "
                     f"{_cell(r['nl'])} |")
    return "\n".join(lines) + "\n"
