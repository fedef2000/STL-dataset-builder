"""Step 11 without a model (src/evaluation/evaluate.py): reading an answer, the accuracy per complexity, the reports."""
from src.evaluation import evaluate


def test_extract_formula():
    assert evaluate.extract_formula('{"formula": "F[0,5] p"}') == ("F[0,5] p", True)
    # a note after the JSON: the formula is read, the format is not strict
    assert evaluate.extract_formula('{"formula": "F[0,5] p"}\n(Note: p is the goal)') == ("F[0,5] p", False)
    assert evaluate.extract_formula('Here it is: {"formula": "G[0,1] q"}') == ("G[0,1] q", False)
    assert evaluate.extract_formula('```json\n{"formula": "G[0,1] q"}\n```') == ("G[0,1] q", True)
    # the first object with a non-empty formula
    assert evaluate.extract_formula('{"a": 1} {"formula": ""} {"formula": "p"}') == ("p", False)
    assert evaluate.extract_formula("F[0,5] p") == (None, False)
    assert evaluate.extract_formula('{"formula": "F[0,5] p"') == (None, False)


def test_extract_formula_skips_thinking():
    text = '<think>maybe {"formula": "wrong"}</think>\n{"formula": "F[0,5] p"}'
    assert evaluate.extract_formula(text) == ("F[0,5] p", True)
    assert evaluate.extract_formula('<think>{"formula": "wrong"} still thinking') == (None, False)


def row(complexity: int, correct: bool, part: str = "test", **extra) -> dict:
    return {"complexity": complexity, "correct": correct, "part": part, "domain": "generic", "formula": "p",
            "level": "equivalent" if correct else "different", "strict_format": True, "sat": None,
            "id": f"x{complexity}{correct}", "nl": "d", "stl": "p", "raw_answer": "{}", "augmented_from": "o"} | extra


def test_accuracy_by_complexity_is_plain_mean():
    rows = [row(1, True)] * 9 + [row(1, False)] + [row(2, False)] * 2 + [row(3, True)] + [row(4, False)]
    table, macro = evaluate.accuracy_by_complexity(rows)
    assert table == {1: (9, 10), 2: (0, 2), 3: (1, 1), 4: (0, 1)}
    assert abs(macro - (0.9 + 0 + 1 + 0) / 4) < 1e-9


def test_accuracy_skips_empty_complexity():
    table, macro = evaluate.accuracy_by_complexity([row(1, True), row(2, False)])
    assert table[3] == (0, 0) and abs(macro - 0.5) < 1e-9
    assert evaluate.accuracy_by_complexity([]) [1] is None


def test_summary_and_report_render():
    rows = [row(1, True), row(2, False), row(4, True), row(1, True, "paraphrases"), row(1, False, "paraphrases")]
    text = evaluate.summary({"m": rows})
    assert "| m | 1/1 (100%) | 0/1 (0%) | - | 1/1 (100%) | 2/3 (67%) |" in text
    report = evaluate.report("no-such-model", rows)
    assert "## Test" in report and "## Paraphrases" in report and "## The answers (test)" in report


def test_outcome():
    assert evaluate.outcome(row(1, True)) == "correct"
    assert evaluate.outcome(row(1, False)) == "wrong formula"
    assert evaluate.outcome(row(1, False, level="unparseable")) == "unreadable formula"
    assert evaluate.outcome(row(1, False, formula=None, level="unparseable")) == "no formula"


def test_export_sheets():
    rows = [row(1, True, nl="orig", id="o", formula="F p"),
            row(2, False, id="t2", formula=None, level="unparseable", raw_answer="I think it is eventually p"),
            row(1, True, "paraphrases", id="o:A1", nl="para", formula="F[0,1] p", augmented_from="o"),
            row(1, False, "paraphrases", id="o:A2")]
    sheets = evaluate.export_sheets({"m": rows})
    (_, correct), (_, paraphrases), (columns, every) = (sheets[s] for s in
                                                        ("correct answers", "correct paraphrases", "all answers"))
    assert correct == [["m", "o", 1, "orig", "p", "F p", ""]]
    # the correct paraphrase next to its original and the model's answer to it
    assert paraphrases == [["m", "o:A1", 1, "para", "p", "F[0,1] p", "", "orig", "F p", "yes"]]
    assert len(every) == 4 and [r[-1] for r in every] == ["correct", "no formula", "correct", "wrong formula"]
    # no formula: the whole answer
    assert every[1][6] == "I think it is eventually p" and len(columns) == len(every[0])


def test_export_writes_xlsx(tmp_path):
    from openpyxl import load_workbook
    rows = [row(1, True, id="o", formula="F p"), row(1, True, "paraphrases", id="o:A1", augmented_from="o")]
    counts = evaluate.export({"m": rows}, tmp_path / "a.xlsx")
    assert counts == {"correct answers": 1, "correct paraphrases": 1, "all answers": 2}
    book = load_workbook(tmp_path / "a.xlsx")
    assert book.sheetnames == ["correct answers", "correct paraphrases", "all answers"]
    assert book["all answers"]["H2"].value == "correct"


def test_reason_and_summary_why_wrong():
    none = dict(formula=None, level="unparseable")
    assert evaluate.reason(row(1, False, cut=True, **none)) == "no formula: cut at the token limit"
    assert evaluate.reason(row(1, False, cut=False, **none)) == "no formula: broken JSON"
    assert evaluate.reason(row(1, False, level="unparseable")) == "unreadable formula"
    rows = [row(1, True), row(1, False), row(2, False, cut=True, **none), row(3, False, **none)]
    text = evaluate.summary({"m": rows})
    assert "## Why the answers are wrong" in text
    assert "| m | 4 | 1 (25%) | 1 (25%) | 0 (0%) | 1 (25%) | 1 (25%) |" in text


def test_cut():
    settings = {"max_new_tokens": 256}
    assert evaluate.cut({"output_tokens": 256, "settings": settings})
    assert not evaluate.cut({"output_tokens": 40, "settings": settings})
    assert not evaluate.cut({"output_tokens": 256})


def test_cut_last_line_is_left_out(tmp_path):
    """A job stopped while writing leaves its last line cut: it is not an answer, and is removed before the next
    answer is appended; a broken line elsewhere is an error."""
    import json
    import pytest
    path = tmp_path / "model.jsonl"
    path.write_text(json.dumps({"id": "a"}) + "\n" + '{"id": "b", "raw', encoding="utf-8")
    assert [r["id"] for r in evaluate._answer_lines(path)[0]] == ["a"]
    assert evaluate.drop_cut_line(path)
    assert path.read_text(encoding="utf-8") == json.dumps({"id": "a"}) + "\n"
    assert not evaluate.drop_cut_line(path)
    # a whole answer stopped before its newline gets one
    path.write_text(json.dumps({"id": "a"}), encoding="utf-8")
    assert not evaluate.drop_cut_line(path)
    assert path.read_text(encoding="utf-8").endswith("\n")
    path.write_text('{"id": "a", "raw\n' + json.dumps({"id": "b"}) + "\n", encoding="utf-8")
    with pytest.raises(json.JSONDecodeError):
        evaluate._answer_lines(path)


def test_score_accepts_an_alternative(monkeypatch):
    """Correct when the answer matches the dataset's formula or one of its alternatives; level stays that of the
    dataset's formula, `alternative` names the one matched only when the formula itself didn't match."""
    import pytest
    from src.evaluation.stlgen import StlgenError, parse_many
    try:
        parse_many({"x": "p"})
    except StlgenError:
        pytest.skip("stlgen of stl-nl with the parse command not built")
    base = {"part": "test", "formula_id": "f", "augmented_from": None, "complexity": 1, "domain": "generic",
            "nl": "d", "stl": "F[3,10] (x <= 3)", "alternatives": ["F[3,13] (x <= 3)"], "key": "k"}
    items = [base | {"id": "a"}, base | {"id": "b"}, base | {"id": "c"}, base | {"id": "d", "alternatives": []}]
    answers = {"a": "F[3,10] (x <= 3)", "b": "F[3,13] (y <= 3)", "c": "F[0,13] (x <= 3)", "d": "F[3,13] (x <= 3)"}
    monkeypatch.setattr(evaluate, "items", lambda part: items)
    monkeypatch.setattr(evaluate, "read_answers", lambda model: {
        i: {"key": "k", "formula": f, "raw_answer": f, "strict_format": True} for i, f in answers.items()})

    class Exists:
        def exists(self):
            return True
    monkeypatch.setattr(evaluate, "PARTS", {"test": Exists()})
    rows = {r["id"]: r for r in evaluate.score("m", use_sat=False)}
    assert rows["a"]["correct"] and rows["a"]["alternative"] is None and rows["a"]["level"] == "equivalent"
    # renamed to the alternative: correct, the level is still that of the dataset's formula
    assert rows["b"]["correct"] and rows["b"]["alternative"] == "F[3,13] (x <= 3)"
    assert rows["b"]["level"] == "different" and rows["b"]["stl"] == "F[3,10] (x <= 3)"
    assert not rows["c"]["correct"] and rows["c"]["alternative"] is None
    # without alternatives the same answer is wrong
    assert not rows["d"]["correct"]
