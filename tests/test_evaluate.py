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
            "id": f"x{complexity}{correct}", "stl": "p", "raw_answer": "{}", "augmented_from": "o"} | extra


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
