"""
The second stage of the comparator: whether two formulas are equivalent in meaning, checked with stlsat (a
satisfiability checker for STL: ~/repos/stlsat, config.STLSAT_BIN). compare.py only sees formulas that are written the
same way; F[0,5] F[0,3] p and F[0,8] p are different for it and the same for stlsat.

Two checks for the dataset's formula `ref` and a model's formula `cand`, with the names of `cand` renamed to those of
`ref`:
    ref && !cand  unsatisfiable: ref implies cand
    cand && !ref  unsatisfiable: cand implies ref
and the outcome:
    equivalent    both unsatisfiable
    stronger      only cand implies ref (cand asks more: G[0,5] p against G[0,3] p)
    weaker        only ref implies cand
    incomparable  neither
    unknown       stlsat ran past its time (TIMEOUT seconds) under every renaming tried
    sat_skipped   a formula stlsat can't take (below), or no renaming to try: not checked
The dataset's formula alone gets a flag: unsatisfiable (nothing satisfies it) or valid (everything does); then
"equivalent" says little.

stlsat's semantics, which the outcome depends on: discrete time (one step = 1, the bounds are integers), until
inclusive (p U[a,b] q: q at some i in [t+a,t+b], p on all of [t,i]), signals unconstrained real values and atoms free
Booleans. A named threshold (x > c) is a signal for stlsat, which may change over time: an "equivalent" holds
for every c, so also for a constant one; a "different" may (rarely) come from that.

Infinite and named interval ends (decided on 2026-11-30; skipped until then): stlsat has only finite numbers, so they
get values, the same in ref and cand (assign_values). A parameter (G[0,T]) gets a value above every number bound of
the two formulas (M+1, M+2, ... in the order their intervals ask: [t_1,t_2] gives t_1 < t_2), so that it never equals
a number written in either formula (G[0,T] p && F[0,T] q against G[0,T] p && F[0,10] q stays different); one that
must stay below a number ([T,5]) gets the highest integer below it that isn't a number of the formulas. Then inf is
the highest bound (numbers and parameter values) plus INF_MARGIN: F[0,inf] p and F[0,M] p stay different. An outcome
holds for those values (sat_values), not for every value: an equivalent counts as a match all the same.

Skipped (sat_skipped): arithmetic beyond affine (x * y, x / y); intervals that leave a parameter no value. Open ends
are moved by one step: (0,5] = [1,5]. Until 2026-11-25 this outcome was called not_checkable: renamed so that "not
checkable" says only that stlgen can't read the dataset's formula (roundtrip.py).

Renaming: the names of cand are given one to one to those of ref of the same kind (atom to atom, signal to signal,
parameter to parameter); a name in both formulas, of the same kind, keeps its own (compare.shared_names, also s1 and
s_1; 2026-12-03: a model's swap of two of the reference's names is never an equivalence). A different number of names of one kind, or
more than MAX_RENAMINGS ways of renaming the other names, is skipped. The ways are tried from the likeliest (names in
the same conditions: speed > 80 and v > 80),
and the first equivalent one stops the search; otherwise the best certain outcome wins (stronger, weaker, then
incomparable). After MAX_TIMEOUTS renamings that ran past their time, or after MAX_SECONDS on one answer, the search
stops: the outcome is the best of the renamings tried (unknown if none gave one), and sat_reason says why it stopped.
"""
import subprocess
import tempfile
import threading
import time
from fractions import Fraction
from itertools import permutations, product
from pathlib import Path

from config import STLSAT_BIN
from src.evaluation.compare import identifiers, nnf, polynomial, shared_names

TIMEOUT = 10          # seconds per stlsat call
MAX_RENAMINGS = 720   # 6! (2026-12-04, was 24): the 9 answers past 24 took 37 s in all
MAX_TIMEOUTS = 3      # renamings that ran past their time, after which an answer is given up (unknown)
MAX_SECONDS = 60      # per answer: past it no other renaming is tried
OUTCOMES = ("equivalent", "stronger", "weaker", "incomparable", "unknown", "sat_skipped")
INF_MARGIN = 10       # steps after the highest bound of the two formulas, for inf
# The names written for stlsat: a0, a1, ... and v0, v1, ...; the parameters' (t0, t1, ...) only key their values
PREFIX = {"atom": "a", "var": "v", "param": "t"}
KIND_NAMES = {"atom": "atoms", "var": "signals", "param": "parameters"}


class Skipped(Exception):
    """A formula stlsat can't take; the message says why."""


class StlsatError(Exception):
    """stlsat is missing or failed on a formula (not a timeout)."""


class StlsatCrash(StlsatError):
    """stlsat ran but failed on a formula (a panic, or no answer): a fault of stlsat on that formula, not of the setup."""


# ---------------------------------------------------------------- tree -> stlsat text

def _number(value: Fraction) -> str:
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def _affine(p: dict, name) -> str:
    """A polynomial (compare.polynomial) as an stlsat sum: coefficient*signal, |sum|, numbers; signs written apart."""
    terms = []
    for monomial, c in sorted(p.items(), key=repr):
        if not monomial:
            text, size = _number(abs(c)), None
        elif len(monomial) > 1 or monomial[0][0] == "div":
            raise Skipped("arithmetic beyond affine (a product or a division by a signal)")
        elif monomial[0][0] == "var":
            text = name(("var", monomial[0][1]))
            if abs(c) != 1:
                text = f"{_number(abs(c))}*{text}"
        else:   # |e| with coefficient c: |c| * |e| = | |c| * e |
            inner = {m: abs(c) * k for m, k in dict(monomial[0][1]).items()}
            text = f"|{_affine(inner, name)}|"
        terms.append(("-" if c < 0 else "+", text))
    if not terms:
        return "0"
    first_sign, first = terms[0]
    out = first if first_sign == "+" else f"0 - {first}"
    return out + "".join(f" {sign} {text}" for sign, text in terms[1:])


def _end(bound, name, values: dict | None) -> int:
    """A number end as it is; inf and a parameter as their value in `values` (assign_values), Skipped without one."""
    if not isinstance(bound, dict):
        return bound
    key = "inf" if bound["type"] == "infinity" else name(("param", bound["name"]))
    if values is None or key not in values:
        raise Skipped("an infinite interval end" if bound["type"] == "infinity" else "a named interval end")
    return values[key]


def _interval(bounds: dict, name, values: dict | None) -> str:
    lower, upper = _end(bounds["lower"], name, values), _end(bounds["upper"], name, values)
    lower += 1 if bounds.get("lower_open") else 0
    upper -= 1 if bounds.get("upper_open") else 0
    if lower > upper:
        raise Skipped("an empty interval")
    return f"[{lower},{upper}]"


def to_stlsat(tree: dict, name, values: dict | None = None) -> str:
    """
    An stlgen tree as stlsat text, every operand in parentheses; `name((kind, name))` gives the name to write;
    `values` those of inf and of the parameters (assign_values, keyed by the parameters' written names).
    """
    def sub(t):
        return to_stlsat(t, name, values)
    kind = tree["type"]
    if kind in ("true", "false"):
        return kind
    if kind == "atom":
        return name(("atom", tree["name"]))
    if kind == "relation":
        p = {m: c for m, c in polynomial(tree["left"]).items()}
        for m, c in polynomial(tree["right"]).items():
            p[m] = p.get(m, Fraction(0)) - c
        p = {m: c for m, c in p.items() if c != 0}
        return f"({_affine(p, name)} {tree['comparison']} 0)"
    if kind == "not":
        return f"!({sub(tree['child'])})"
    if kind in ("and", "or"):
        joint = " && " if kind == "and" else " || "
        return "(" + joint.join(f"({sub(c)})" for c in tree["children"]) + ")"
    if kind == "implies":
        return f"(({sub(tree['left'])}) -> ({sub(tree['right'])}))"
    if kind in ("globally", "eventually"):
        op = "G" if kind == "globally" else "F"
        return f"{op}{_interval(tree['interval'], name, values)} ({sub(tree['child'])})"
    if kind in ("until", "release"):
        op = "U" if kind == "until" else "R"
        return f"(({sub(tree['left'])}) {op}{_interval(tree['interval'], name, values)} ({sub(tree['right'])}))"
    raise ValueError(f"unknown node {kind!r}")


def names_of(tree: dict) -> set[tuple[str, str]]:
    """(kind, name) of the atoms, signals and parameters (the named interval ends)."""
    return identifiers(nnf(tree))


def _intervals(tree: dict):
    """Every interval of the tree."""
    if "interval" in tree:
        yield tree["interval"]
    for child in [tree[k] for k in ("child", "left", "right") if isinstance(tree.get(k), dict)] + tree.get("children", []):
        yield from _intervals(child)


def assign_values(parts: list[tuple[dict, object]]) -> dict:
    """
    The values of the parameters and of inf for formulas checked together: `parts` = [(tree, name)], each with the
    name() it is written with, so that a candidate's parameter takes the value of the reference's one it is renamed
    to. -> {written parameter name: value, "inf": value (when an interval has an infinite end)}; see the docstring
    on top. Skipped when the intervals leave a parameter no value.
    """
    def kind(bound, name):
        if not isinstance(bound, dict):
            return ("num", bound)
        return ("inf",) if bound["type"] == "infinity" else ("param", name(("param", bound["name"])))
    # (lower end, upper end, gap): the upper end at least `gap` above the lower, 1 or what the open ends take away,
    # so that the interval isn't empty once they are moved in by one step ((0,T) needs T >= 2)
    ends = [(kind(i["lower"], name), kind(i["upper"], name), max(1, bool(i.get("lower_open")) + bool(i.get("upper_open"))))
            for tree, name in parts for i in _intervals(tree)]
    numbers = {e[1] for lo, hi, _ in ends for e in (lo, hi) if e[0] == "num"}
    params = sorted({e[1] for lo, hi, _ in ends for e in (lo, hi) if e[0] == "param"})
    above = {p: {} for p in params}         # the parameters p must be below, with the gap
    below = {p: {} for p in params}         # the parameters p must be above, with the gap
    least = {p: 0 for p in params}          # the lowest value p may take
    cap = {p: None for p in params}         # the highest value p may take, None for no number above it
    for lo, hi, gap in ends:
        if lo == hi:
            continue
        if lo[0] == "param" and hi[0] == "param":
            above[lo[1]][hi[1]] = max(above[lo[1]].get(hi[1], 0), gap)
            below[hi[1]][lo[1]] = max(below[hi[1]].get(lo[1], 0), gap)
        elif lo[0] == "param" and hi[0] == "num":
            cap[lo[1]] = hi[1] - gap if cap[lo[1]] is None else min(cap[lo[1]], hi[1] - gap)
        elif lo[0] == "num" and hi[0] == "param":
            least[hi[1]] = max(least[hi[1]], lo[1] + gap)
    order, waiting = [], {p: len(below[p]) for p in params}   # lowest first (Kahn)
    ready = [p for p in params if not waiting[p]]
    while ready:
        p = ready.pop(0)
        order.append(p)
        for q in sorted(above[p]):
            waiting[q] -= 1
            if not waiting[q]:
                ready.append(q)
    if len(order) < len(params):
        raise Skipped("no values for the parameters (their intervals ask a cycle)")
    for p in reversed(order):       # a cap passes down: p + gap <= q <= cap of q
        for q, gap in above[p].items():
            if cap[q] is not None:
                cap[p] = cap[q] - gap if cap[p] is None else min(cap[p], cap[q] - gap)
    values, taken = {}, set(numbers)
    top = max(numbers, default=0)
    for p in order:
        low = max([least[p]] + [values[q] + gap for q, gap in below[p].items()])
        if cap[p] is None:
            v = max(low, top + 1)
            while v in taken:
                v += 1
        else:
            v = cap[p]
            while v >= low and v in taken:
                v -= 1
            if v < low:
                raise Skipped("no values for the parameters (their intervals leave none)")
        values[p] = v
        taken.add(v)
    if any(e[0] == "inf" for lo, hi, _ in ends for e in (lo, hi)):
        values["inf"] = max(numbers | set(values.values()), default=0) + INF_MARGIN
    return values


def why_skipped(tree: dict) -> str | None:
    """None if stlsat can take the formula, else why not."""
    try:
        to_stlsat(tree, lambda i: i[1], assign_values([(tree, lambda i: i[1])]))
    except Skipped as exc:
        return str(exc)
    return None


# ---------------------------------------------------------------- stlsat

_cache: dict[str, str] = {}
_lock = threading.Lock()


def satisfiable(text: str, binary: Path = STLSAT_BIN, timeout: int = TIMEOUT) -> str:
    """'sat', 'unsat' or 'unknown' (past `timeout` seconds, or stlsat's own unknown) for one formula."""
    with _lock:
        if text in _cache:
            return _cache[text]
    binary = Path(binary)
    if not binary.is_file():
        raise StlsatError(f"stlsat not found at {binary} (set STLSAT_BIN, or build it: cargo build --release)")
    with tempfile.TemporaryDirectory(prefix="stlsat-") as directory:
        source = Path(directory) / "formula.stl"
        source.write_text(text + "\n", encoding="utf-8")
        try:
            result = subprocess.run([str(binary), "--smtlib-result", str(source)],
                                    capture_output=True, text=True, timeout=timeout, check=False)
        except subprocess.TimeoutExpired:
            answer = "unknown"
        else:
            answer = result.stdout.strip().splitlines()[-1] if result.stdout.strip() else ""
            if result.returncode != 0 or answer not in ("sat", "unsat", "unknown"):
                raise StlsatCrash(f"stlsat exited {result.returncode} on {text!r}: {result.stderr.strip()[:300]}")
    with _lock:
        _cache[text] = answer
    return answer


# ---------------------------------------------------------------- renaming

def _conditions(tree: dict, own) -> dict:
    """For each name, the conditions it appears in, written with that name as @ and the others as their kind."""
    found = {}

    def walk(node):
        if node["type"] == "relation":    # its left and right are arithmetic, not formulas
            for i in names_of(node):
                text = to_stlsat(node, lambda other, i=i: "@" if other == i else PREFIX[other[0]])
                found.setdefault(i, []).append(text)
            return
        for child in [node[k] for k in ("child", "left", "right") if k in node] + node.get("children", []):
            walk(child)
    walk(tree)
    return {i: sorted(found.get(i, [])) for i in own}


def renamings(reference: dict, candidate: dict) -> list[dict]:
    """
    The one-to-one ways of giving the candidate's names those of the reference, kind by kind, likeliest first:
    {(kind, candidate name): (kind, reference name)}. A name in both formulas (compare.shared_names) keeps its own;
    only the others are permuted. Skipped when a kind has a different number of names, or there are more than
    MAX_RENAMINGS ways.
    """
    ref_names, cand_names = names_of(reference), names_of(candidate)
    pairs = shared_names(ref_names, cand_names)   # {candidate's: reference's}, kept
    by_kind = {}
    for kind in PREFIX:
        r = sorted(n for n in ref_names if n[0] == kind)
        c = sorted(n for n in cand_names if n[0] == kind)
        if len(r) != len(c):
            raise Skipped(f"a different number of {KIND_NAMES[kind]} ({len(r)} vs {len(c)})")
        by_kind[kind] = ([n for n in r if n not in pairs.values()], [n for n in c if n not in pairs])
    count = 1
    for r, _ in by_kind.values():
        for n in range(2, len(r) + 1):
            count *= n
    if count > MAX_RENAMINGS:
        raise Skipped(f"too many renamings to try ({count})")
    ref_cond, cand_cond = _conditions(reference, ref_names), _conditions(candidate, cand_names)

    def score(mapping):
        return -sum(len(set(cand_cond[c]) & set(ref_cond[r])) for c, r in mapping.items())
    ways = []
    for choice in product(*[[dict(zip(c, order)) for order in permutations(r)] for r, c in by_kind.values()]):
        mapping = dict(pairs)
        for part in choice:
            mapping |= part
        ways.append(mapping)
    return sorted(ways, key=lambda m: (score(m), sorted(m.items())))


# ---------------------------------------------------------------- the check

def _writer(reference_names):
    """name() for the reference's names: a0, a1, ... / v0, v1, ... / t0, t1, ... in sorted order."""
    numbered = {}
    for kind in PREFIX:
        for n, i in enumerate(sorted(x for x in reference_names if x[0] == kind)):
            numbered[i] = f"{PREFIX[kind]}{n}"
    return numbered.__getitem__


def reference_flag(reference: dict) -> str | None:
    """'unsatisfiable', 'valid', 'unknown' or None (neither) for the dataset's formula; Skipped if stlsat can't take it."""
    write = _writer(names_of(reference))
    text = to_stlsat(reference, write, assign_values([(reference, write)]))
    if satisfiable(text) == "unsat":
        return "unsatisfiable"
    answer = satisfiable(f"!({text})")
    return "valid" if answer == "unsat" else ("unknown" if answer == "unknown" else None)


def _outcome(a: str, b: str) -> str:
    """The outcome from ref && !cand (a) and cand && !ref (b)."""
    if "unknown" in (a, b):
        return "unknown"
    return {("unsat", "unsat"): "equivalent", ("sat", "unsat"): "stronger",
            ("unsat", "sat"): "weaker", ("sat", "sat"): "incomparable"}[(a, b)]


def check(reference: dict, candidate: dict) -> dict:
    """
    -> {"sat": outcome, "sat_mapping": {candidate's name: reference's name} for the names that differ,
    "sat_values": {reference's parameter or "inf": the value it was given} (assign_values), "sat_reason": why
    sat_skipped, or why the search stopped before trying every renaming (MAX_TIMEOUTS, MAX_SECONDS), else None}.
    """
    def skipped(reason):
        return {"sat": "sat_skipped", "sat_mapping": {}, "sat_values": {}, "sat_reason": reason}
    try:
        for tree in (reference, candidate):
            reason = why_skipped(tree)
            if reason:
                return skipped(reason)
        ways = renamings(reference, candidate)
    except Skipped as exc:
        return skipped(str(exc))
    ref_names = names_of(reference)
    write = _writer(ref_names)
    param_of = {write(i): i[1] for i in ref_names if i[0] == "param"}
    rank = {"equivalent": 0, "stronger": 1, "weaker": 2, "incomparable": 3}
    best, best_mapping, best_values, timeouts, reason = "unknown", {}, {}, 0, None
    started, stopped = time.monotonic(), None
    for n, mapping in enumerate(ways):
        if n and time.monotonic() - started > MAX_SECONDS:   # the likeliest is always tried
            stopped = f"stopped after {MAX_SECONDS} s, {n} of {len(ways)} renamings tried"
            break
        cand_name = lambda i, mapping=mapping: write(mapping[i])
        try:
            values = assign_values([(reference, write), (candidate, cand_name)])
            ref_text, cand_text = to_stlsat(reference, write, values), to_stlsat(candidate, cand_name, values)
        except Skipped as exc:      # this renaming leaves a parameter no value: try the next
            reason = str(exc)
            continue
        a = satisfiable(f"({ref_text}) && !({cand_text})")
        b = "unknown" if a == "unknown" else satisfiable(f"({cand_text}) && !({ref_text})")
        outcome = _outcome(a, b)
        if outcome == "unknown":
            timeouts += 1
            if timeouts >= MAX_TIMEOUTS:
                stopped = f"stopped after {MAX_TIMEOUTS} timeouts, {n + 1} of {len(ways)} renamings tried"
                break
            continue
        if best == "unknown" or rank[outcome] < rank[best]:
            best, best_mapping, best_values = outcome, mapping, values
        if best == "equivalent":
            break
    if best == "unknown" and not timeouts and not stopped and reason:   # every renaming was skipped
        return skipped(reason)
    shown = {c[1]: r[1] for c, r in best_mapping.items() if c[1] != r[1]}
    return {"sat": best, "sat_mapping": shown, "sat_values": {param_of.get(k, k): v for k, v in best_values.items()},
            "sat_reason": stopped}
