"""The test set (src/dataset/testset.py): complexity, classes of formulas, the draw, the paraphrases."""
import pytest

from src.dataset import testset
from src.evaluation.compare import class_key
from src.evaluation.stlgen import StlgenError, parse_many


def _stlgen_works() -> bool:
    try:
        return parse_many({"x": "p"})["x"]["ok"]
    except StlgenError:
        return False


needs_stlgen = pytest.mark.skipif(not _stlgen_works(), reason="stlgen of stl-nl with the parse command not built")


@pytest.mark.parametrize("pattern, expected", [
    ("F[#,#] φ", 1),
    ("G[#,#] !φ", 2),
    ("G[#,inf] (φ -> F[#,#] ψ)", 3),
    ("(F[#,#] φ) && (F[#,#] ψ) && (G[#,#] χ)", 4),
    ("(F[#,#] G[#,#] φ) && (F[#,#] ψ) && (G[#,#] !χ)", 4),
])
def test_complexity(pattern, expected):
    assert testset.complexity(pattern) == expected


def key(text: str, near: bool = True) -> str:
    return class_key(parse_many({"f": text})["f"]["ast"], near)


@needs_stlgen
@pytest.mark.parametrize("a, b", [
    ("F[a,b] mu", "F[t_1,t_2] Phi"),                 # renamed: signal and parameters
    ("G[0,5] (x < 3)", "G[0,5] (y <= 3)"),           # near: strict
    ("F[0,3) phi", "F[0,3] psi"),                    # near: open end
    ("G[0,inf] (p -> F[0,10] q)", "p -> F[0,10] q"),  # near: outer always
    ("!(F[0,5] p)", "G[0,5] !q"),                    # equivalent once standard
])
def test_same_class(a, b):
    assert key(a) == key(b)


@needs_stlgen
@pytest.mark.parametrize("a, b", [
    ("G[0,5] (x < 3)", "G[0,6] (x < 3)"),            # another number
    ("G[0,5] p", "F[0,5] p"),
    ("p U[0,5] q", "q U[0,5] p && r"),
])
def test_other_class(a, b):
    assert key(a) != key(b)


def test_strict_not_near():
    if not _stlgen_works():
        pytest.skip("stlgen not built")
    assert key("G[0,5] (x < 3)", near=False) != key("G[0,5] (x <= 3)", near=False)


def row(i: int, formula: str, pattern: str = "F[#,#] φ") -> dict:
    return {"id": f"P{i}:F1:D1", "formula_id": f"P{i}:F1", "stl": formula, "pattern": pattern}


def groups_of(spec: dict[str, tuple[int, int]]) -> dict[str, list[dict]]:
    """class name -> (descriptions, operators): rows with that many operators in the pattern."""
    patterns = {1: "F[#,#] φ", 2: "G[#,#] !φ", 3: "G[#,inf] (φ -> F[#,#] ψ)", 4: "(F φ) && (F ψ) && (G !χ)"}
    out, n = {}, 0
    for name, (size, ops) in spec.items():
        out[name] = [row(n + i, name, patterns[ops]) for i in range(size)]
        n += size
    return out


def test_draw_quota_and_max_class():
    spec = {f"c{i}": (1 + i % 3, 1 + i % 4) for i in range(80)} | {"big": (9, 1)}
    groups = groups_of(spec)
    quota = {1: 5, 2: 4, 3: 4, 4: 3}
    drawn = testset.draw(groups, seed=1, quota=quota, max_class=5)
    assert all("big" not in keys for keys in drawn.values())
    for c, keys in drawn.items():
        count = sum(len(groups[k]) for k in keys)
        assert count >= quota[c]
        assert count - len(groups[keys[-1]]) < quota[c]     # the last class taken is the one that reached the quota
        assert all(testset.class_complexity(groups[k]) == c for k in keys)


def test_draw_depends_only_on_seed():
    groups = groups_of({f"c{i}": (1, 1 + i % 4) for i in range(60)})
    reordered = dict(reversed(list(groups.items())))
    quota = {1: 3, 2: 3, 3: 3, 4: 3}
    assert testset.draw(groups, seed=7, quota=quota) == testset.draw(reordered, seed=7, quota=quota)
    assert testset.draw(groups, seed=7, quota=quota) != testset.draw(groups, seed=8, quota=quota)


def test_class_complexity_majority_then_higher():
    rows = [row(0, "a", "G[#,inf] φ"), row(1, "a", "φ")]
    assert testset.class_complexity(rows) == 1
    rows = [row(0, "a", "G[#,#] !φ"), row(1, "a", "G[#,#] !φ"), row(2, "a", "F[#,#] φ")]
    assert testset.class_complexity(rows) == 2


def test_selection_and_rows(tmp_path):
    originals = [row(0, "f0"), row(1, "f1"), row(2, "f0"), row(3, "f2")]
    keys = {"f0": "K0", "f1": "K1", "f2": "K2"}
    groups = testset.classes(originals, keys)
    path = tmp_path / "selection.json"
    testset.write_selection({1: ["K0"]}, groups, path)
    selection = testset.read_selection(path)
    assert selection["classes"]["1"] == [["P0:F1", "P2:F1"]]
    # a description added later with a formula of the drawn class joins; a formula id gone is reported
    later = [r for r in originals if r["formula_id"] != "P2:F1"] + [row(4, "f0")]
    found, missing = testset.selected_keys(selection, later, keys)
    assert found == {"K0"} and missing == ["P2:F1"]
    paraphrases = [{"id": "P0:F1:D1:A1", "augmented_from": "P0:F1:D1", "pattern": "F[#,#] φ", "stl": "f0"},
                   {"id": "P1:F1:D1:A1", "augmented_from": "P1:F1:D1", "pattern": "F[#,#] φ", "stl": "f1"}]
    test, para = testset.test_rows(later, paraphrases, found, keys)
    assert {r["id"] for r in test} == {"P0:F1:D1", "P4:F1:D1"}
    assert [r["id"] for r in para] == ["P0:F1:D1:A1"]
    assert all(r["complexity"] == 1 for r in test + para)


def test_apply_alternatives():
    test = [{"id": "P0:F1:D1", "stl": "f0"}, {"id": "P1:F1:D1", "stl": "f1"}]
    para = [{"id": "P0:F1:D1:A1", "stl": "f0"}]
    alternatives = {
        "P0:F1:D1": {"id": "P0:F1:D1", "alternatives": ["g0", "bad", "f0", "g0"], "stl_before": "f0"},
        "P1:F1:D1": {"id": "P1:F1:D1", "alternatives": ["g1"], "stl_before": "old"},
        "P9:F1:D1": {"id": "P9:F1:D1", "alternatives": ["g9"]},
    }
    parsed = {"g0": {"ok": True}, "g1": {"ok": True}, "g9": {"ok": True}, "f0": {"ok": True},
              "bad": {"ok": False, "error": "STL parse error"}}
    warnings = testset.apply_alternatives(test, para, alternatives, parsed)
    assert test[0]["alternatives"] == ["g0"] and test[1]["alternatives"] == ["g1"]
    # a paraphrase doesn't take its original's alternatives
    assert para[0]["alternatives"] == []
    assert len(warnings) == 4
    assert any("P9:F1:D1: not in the test" in w for w in warnings)
    assert any("P1:F1:D1: the formula is now" in w for w in warnings)
    assert any("doesn't parse" in w for w in warnings) and any("the formula itself" in w for w in warnings)
