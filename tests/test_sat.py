"""The second stage of the comparator (src/evaluation/sat.py): stlsat on trees parsed by stlgen."""
import pytest

from src.evaluation import sat
from src.evaluation.stlgen import StlgenError, parse_many


def _tools_work() -> bool:
    try:
        return parse_many({"x": "p"})["x"]["ok"] and sat.satisfiable("p && !p") == "unsat"
    except (StlgenError, sat.StlsatError):
        return False


pytestmark = pytest.mark.skipif(not _tools_work(), reason="stlgen (parse) or stlsat not built")


def trees(*formulas: str) -> list[dict]:
    parsed = parse_many({str(n): f for n, f in enumerate(formulas)})
    return [parsed[str(n)]["ast"] for n in range(len(formulas))]


def check(reference: str, candidate: str) -> dict:
    r, c = trees(reference, candidate)
    return sat.check(r, c)


@pytest.mark.parametrize("reference, candidate, outcome", [
    ("F[0,5] F[0,3] p", "F[0,8] p", "equivalent"),                       # nested operators merged: compare.py misses it
    ("G[0,3] p", "G[0,5] p", "stronger"),                                # the answer asks more
    ("G[0,5] p", "G[0,3] p", "weaker"),
    ("F[0,4] p", "G[0,4] !p", "incomparable"),
    ("F(0,3] p", "F[1,3] p", "equivalent"),                              # an open end is one step in
    ("G[0,10] (|x - 2*y| / 2 <= 1/2)", "G[0,10] ((x - 2*y <= 1) && (2*y - x <= 1))", "equivalent"),
    ("p U[0,0] q", "p && q", "equivalent"),                              # inclusive until
    ("x - 0.5 * y > 1", "2 * x > y + 2", "equivalent"),
])
def test_outcomes(reference, candidate, outcome):
    assert check(reference, candidate)["sat"] == outcome


def test_renaming_one_name():
    result = check("F[0,5] F[0,3] door_open", "F[0,8] open")
    assert result["sat"] == "equivalent" and result["sat_mapping"] == {"open": "door_open"}


def test_renaming_finds_the_right_order():
    result = check("F[0,5] F[0,3] ((x > 2) && (y < 1))", "F[0,8] ((s2 < 1) && (s1 > 2))")
    assert result["sat"] == "equivalent" and result["sat_mapping"] == {"s1": "x", "s2": "y"}


def test_renamings_likeliest_first():
    r, c = trees("(speed > 80) && (temp < 3) && F[0,2] (speed > temp)", "F[0,2] (t < 3) && (v > 80) && (v > t)")
    first = sat.renamings(r, c)[0]
    assert {k[1]: v[1] for k, v in first.items()} == {"v": "speed", "t": "temp"}


def test_shared_names_keep_their_place():
    # the model swapped two of the reference's names: no renaming may move them back
    result = check("G[0,10] (door -> F[0,3] alarm)", "G[0,10] (alarm -> F[0,3] door)")
    assert result["sat"] == "incomparable" and result["sat_mapping"] == {}
    r, c = trees("(x > 1) && (y > 2) && (p || q)", "(x > 1) && (s > 2) && (q || u)")
    for way in sat.renamings(r, c):
        assert way[("var", "x")] == ("var", "x") and way[("atom", "q")] == ("atom", "q")


def test_names_equal_but_for_underscores_keep_their_place():
    result = check("F[0,5] F[0,3] ((x_1 > 1) && (x_2 > 2))", "F[0,8] ((x2 > 1) && (x1 > 2))")
    assert result["sat"] == "incomparable" and result["sat_mapping"] == {"x2": "x_2", "x1": "x_1"}


def test_search_stops_after_max_seconds(monkeypatch):
    # past the time of an answer no other renaming is tried: the outcome is the best of those tried
    monkeypatch.setattr(sat, "MAX_SECONDS", 0)
    result = check("F[0,5] ((x > 1) && (y > 2) && (z > 3))", "F[0,5] ((c > 4) && (a > 1) && (b > 2))")
    assert result["sat_reason"].startswith("stopped after 0 s, 1 of 6 renamings tried")
    assert result["sat"] in ("stronger", "weaker", "incomparable")


def test_up_to_720_renamings():
    result = check("F[0,5] ((x1 > 1) && (x2 > 2) && (x3 > 3) && (x4 > 4) && (x5 > 5) && (x6 > 6))",
                   "F[0,5] ((y6 > 6) && (y5 > 5) && (y4 > 4) && (y3 > 3) && (y2 > 2) && (y1 > 1))")
    assert result["sat"] == "equivalent" and result["sat_reason"] is None


def test_shared_names_are_not_counted():
    # five signals, four of them shared: one way to try, not 5! = 120
    result = check("F[0,5] F[0,3] ((x1 > 1) && (x2 > 2) && (x3 > 3) && (x4 > 4) && (x5 > 5))",
                   "F[0,8] ((x1 > 1) && (x2 > 2) && (x3 > 3) && (x4 > 4) && (y > 5))")
    assert result["sat"] == "equivalent" and result["sat_mapping"] == {"y": "x5"}


@pytest.mark.parametrize("reference, candidate, reason", [
    ("G[0,T] p", "G[0,5] p", "a different number of parameters"),
    ("G[0,5] p", "G[0,T] p", "a different number of parameters"),
    ("G[T,2] p && F[0,1] q", "G[T,2] p && F[0,1] q", "no values for the parameters"),   # T < 2, and 0 and 1 are taken
    ("x * y > 1", "x > 1", "arithmetic beyond affine"),
    ("p && q", "a", "a different number of atoms"),
    ("(x1 > 1) && (x2 > 2) && (x3 > 3) && (x4 > 4) && (x5 > 5) && (x6 > 6) && (x7 > 7)",
     "(y1 > 1) && (y2 > 2) && (y3 > 3) && (y4 > 4) && (y5 > 5) && (y6 > 6) && (y7 > 7)", "too many renamings"),
])
def test_sat_skipped(reference, candidate, reason):
    result = check(reference, candidate)
    assert result["sat"] == "sat_skipped" and result["sat_reason"].startswith(reason)


@pytest.mark.parametrize("reference, candidate, outcome", [
    ("G[0,inf] p", "G[0,inf] p", "equivalent"),
    ("F[0,inf] p", "F[0,100] p", "stronger"),                            # inf is past the highest bound
    ("G[0,inf] (p -> F[0,5] q)", "G[0,inf] (p -> F[0,3] q)", "stronger"),
    ("G[0,T] p", "G[0,T_max] p", "equivalent"),
    ("G[t_1,t_2] p", "G[t_1,t_2] p && G[t_1,t_2] p", "equivalent"),
    ("G[0,T] p && F[0,10] q", "G[0,T] p && F[0,T] q", "weaker"),   # T = 11, never 10: not equivalent
])
def test_infinite_and_named_ends(reference, candidate, outcome):
    assert check(reference, candidate)["sat"] == outcome


def test_values_shown_with_the_reference_names():
    result = check("G[0,T] p && F[0,inf] q", "G[0,T_max] p && F[0,inf] q")
    assert result["sat"] == "equivalent" and result["sat_mapping"] == {"T_max": "T"}
    assert result["sat_values"] == {"T": 1, "inf": 1 + sat.INF_MARGIN}


def test_assign_values():
    def values(formula):
        tree, = trees(formula)
        return sat.assign_values([(tree, lambda i: i[1])])
    assert values("G[0,10] F[t_2,inf] (p U[t_1,t_2] q)") == {"t_1": 11, "t_2": 12, "inf": 12 + sat.INF_MARGIN}
    assert values("G[T,5] p && F[0,4] q") == {"T": 3}                    # below 5, and 4 is taken
    assert values("G[3,T] p") == {"T": 4}
    assert values("G(0,T) p") == {"T": 2}                               # (0,1) would be empty
    assert values("G(t_1,t_2) p") == {"t_1": 1, "t_2": 3}
    assert values("G[0,5] p") == {}


def test_reference_flag():
    unsat, valid, plain = trees("p U[7,9] !p", "G[0,3] (p || !p)", "F[0,2] p")
    assert sat.reference_flag(unsat) == "unsatisfiable"
    assert sat.reference_flag(valid) == "valid"
    assert sat.reference_flag(plain) is None


def test_text_for_stlsat():
    tree, = trees("G[0,10] (|x - 2*y| / 2 <= 1/2) -> (a U(0,4) (3 < x - 0.5*z))")
    assert sat.to_stlsat(tree, lambda i: i[1]) == \
        "((G[0,10] ((|1/2*x - y| - 1/2 <= 0))) -> (((a) U[1,3] ((0 - x + 1/2*z + 3 < 0)))))"
