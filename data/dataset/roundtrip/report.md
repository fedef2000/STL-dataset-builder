# Round-trip check

How the round trip filters the candidates, step by step. Each description is given, alone, to two models (gemini-3.8-flash:off, gpt-6-luna:medium, one answer each; prompt: `src/evaluation/roundtrip.py`), which write the formula from it. Each answer is then compared with the dataset's formula, first by how it is written (syntactic check, `src/evaluation/compare.py`), then, when that finds no match, by what it means (semantic check, stlsat, `src/evaluation/sat.py`). A description is in the dataset when at least one of its two answers matches at either check, or when it was kept or fixed by hand. Counts are per description: of its two answers, the closer one counts. Groups: set 1 (every description of the papers, step 7) and its paraphrases (step 9).

## 1. At the start

|  | set 1 | paraphrases |
|---|---|---|
| candidates (descriptions) | 1712 | 1136 |
| their formulas | 1607 | 554 |
| dropped by hand before the check (not asked) | 3 | 2 |
| given to the models | 1709 | 1134 |

## 2. Not checkable at all

stlgen can't read the dataset's formula, so there is no tree to compare an answer with: neither check can be made, and the description is out unless kept or fixed by hand (sheet "set 1, not checkable" of roundtrip.xlsx). Why (a description may have two reasons):

|  | set 1 | paraphrases |
|---|---|---|
| not checkable | 106 (6.2%) | 0 (0.0%) |
| - decimal bound | 45 | 0 |
| - bound with an expression | 27 | 0 |
| - power (^) | 27 | 0 |
| - F or G with both ends open | 8 | 0 |
| - a name both a signal and a bound | 4 | 0 |

## 3. Syntactic check (compare.py)

On every checkable description. equivalent: the same formula; renamed: the same with other names; near: the same apart from < vs <=, an open vs a closed interval end, or an outer G[0,inf] — these three are a match. same_pattern: the same structure, other bounds or conditions; different; unparseable: the answer can't be read (or the model wrote no formula). These go on to the semantic check. Shares of the checked descriptions.

|  | set 1 | paraphrases |
|---|---|---|
| checked | 1603 | 1134 |
| - equivalent | 334 (20.8%) | 624 (55.0%) |
| - renamed | 155 (9.7%) | 312 (27.5%) |
| - near | 76 (4.7%) | 127 (11.2%) |
| - same_pattern | 114 (7.1%) | 13 (1.1%) |
| - different | 905 (56.5%) | 54 (4.8%) |
| - unparseable | 19 (1.2%) | 4 (0.4%) |
| **match** | 565 (35.2%) | 1063 (93.7%) |
| **no match: to the semantic check** | 1038 (64.8%) | 71 (6.3%) |

## 4. Semantic check (stlsat)

On the descriptions the syntactic check didn't match. stlsat says whether the answer means the same as the dataset's formula (discrete time, inclusive until): equivalent (a match), stronger (the answer asks more: it implies the dataset's formula, not the converse), weaker (the converse), incomparable (neither implies the other), unknown (past its time). It can't take formulas with an infinite or a named interval end, or arithmetic beyond affine, nor the answers with other numbers of atoms or signals than the dataset's formula: when neither answer can be checked, the description isn't (why below, per answer: a description may have two reasons).

|  | set 1 | paraphrases |
|---|---|---|
| to check | 1038 | 71 |
| not checkable by stlsat | 909 (87.6%) | 46 (64.8%) |
| - an infinite interval end | 443 | 12 |
| - a parametric interval end | 329 | 27 |
| - a different number of atoms | 128 | 2 |
| - the answer can't be read (unparseable or empty) | 54 | 8 |
| - a different number of signals | 28 | 1 |
| - too many renamings to try | 5 | 0 |
| - arithmetic beyond affine | 3 | 0 |
| checked | 129 (12.4%) | 25 (35.2%) |
| - equivalent | 3 (2.3%) | 9 (36.0%) |
| - stronger | 34 (26.4%) | 9 (36.0%) |
| - weaker | 29 (22.5%) | 3 (12.0%) |
| - incomparable | 56 (43.4%) | 4 (16.0%) |
| - unknown | 7 (5.4%) | 0 (0.0%) |
| **match** (equivalent) | 3 | 9 |
| **no match** | 1035 | 62 |

Not in the count above: stlsat checks the answers at near too, already a match for the syntactic check, and finds most of them not equivalent (mostly < vs <=). The descriptions whose closest answer is near, by the best outcome of their near answers:

|  | set 1 | paraphrases |
|---|---|---|
| near | 76 | 127 |
| - equivalent | 0 | 0 |
| - stronger | 25 | 44 |
| - weaker | 11 | 17 |
| - incomparable | 3 | 5 |
| - unknown | 0 | 0 |
| - sat_skipped | 37 | 61 |

## 5. The dataset

How the candidates are split (src/dataset/sets.py, split). A fixed formula is the one checked (step 7 applies the fix before the round trip), so a fixed description is in by its match like the others; "by hand only" are those kept with no match.

|  | set 1 | paraphrases |
|---|---|---|
| **in the dataset** | 568 (33.2%) | 1073 (94.5%) |
| - syntactic match | 565 | 1063 |
| - semantic match (stlsat only) | 3 | 9 |
| - by hand only (kept with no match) | 0 | 1 |
|   of the pairs in, read by hand: kept | 22 | 1 |
|   of the pairs in, read by hand: fixed | 15 | 0 |
| **out** | 1144 (66.8%) | 63 (5.5%) |
| - dropped by hand | 3 | 2 |
| - both miss | 1035 | 61 |
| - not checkable | 106 | 0 |

The dataset: 568 set 1 + 1073 paraphrases = 1641 pairs.

## Details

### Matches per model

Share of the checkable descriptions whose formula each model matched (either check), both matched, or neither did.

| Group | gemini-3.8-flash:off | gpt-6-luna:medium | Both | Neither |
|---|---|---|---|---|
| set 1 | 545 (34.0%) | 514 (32.1%) | 491 (30.6%) | 1035 (64.6%) |
| paraphrases | 1041 (91.8%) | 996 (87.8%) | 965 (85.1%) | 62 (5.5%) |

### Syntactic levels: gemini-3.8-flash:off

| Group | equivalent | renamed | near | same_pattern | different | unparseable |
|---|---|---|---|---|---|---|
| set 1 | 323 (20.1%) | 149 (9.3%) | 70 (4.4%) | 109 (6.8%) | 919 (57.3%) | 33 (2.1%) |
| paraphrases | 605 (53.4%) | 299 (26.4%) | 126 (11.1%) | 24 (2.1%) | 66 (5.8%) | 14 (1.2%) |

### Syntactic levels: gpt-6-luna:medium

| Group | equivalent | renamed | near | same_pattern | different | unparseable |
|---|---|---|---|---|---|---|
| set 1 | 307 (19.2%) | 139 (8.7%) | 63 (3.9%) | 101 (6.3%) | 941 (58.7%) | 52 (3.2%) |
| paraphrases | 580 (51.1%) | 283 (25.0%) | 118 (10.4%) | 28 (2.5%) | 113 (10.0%) | 12 (1.1%) |

### Near: what differs

Answers at level near, by the details they differ in (one answer may differ in two).

| Detail | gemini-3.8-flash:off | gpt-6-luna:medium |
|---|---|---|
| strict | 115 | 95 |
| open_end | 61 | 67 |
| outer_always | 33 | 35 |

### stlsat per answer

Every answer at near, same_pattern or different, per model (given: the answers stlsat was given, skipped ones included).

| Group | Model | Given | equivalent | stronger | weaker | incomparable | unknown | sat_skipped |
|---|---|---|---|---|---|---|---|---|
| set 1 | gemini-3.8-flash:off | 1098 | 3 | 51 | 40 | 59 | 7 | 938 |
| set 1 | gpt-6-luna:medium | 1105 | 5 | 49 | 36 | 45 | 3 | 967 |
| paraphrases | gemini-3.8-flash:off | 216 | 11 | 55 | 21 | 10 | 0 | 119 |
| paraphrases | gpt-6-luna:medium | 259 | 15 | 51 | 21 | 14 | 0 | 158 |

Matches found only by stlsat (the answer's level is same_pattern or different), per model:

| Group | gemini-3.8-flash:off | gpt-6-luna:medium |
|---|---|---|
| set 1 | 3 | 5 |
| paraphrases | 11 | 15 |

Why stlsat skipped an answer (both models together, near answers included):

| Reason | Answers |
|---|---|
| an infinite interval end | 1060 |
| a named interval end | 809 |
| a different number of atoms | 246 |
| a different number of signals | 52 |
| arithmetic beyond affine | 8 |
| too many renamings to try | 7 |

### Formulas stlsat flags

Dataset formulas that nothing satisfies (unsatisfiable) or everything does (valid), for stlsat: against them, equivalent says little.

| Flag | Formula | Descriptions |
|---|---|---|
| unsatisfiable | `(F[0,20] ((0 <= z) && (z <= 20))) && (F[0,20] ((15 <= z) && (z <= 30))) && (((30 <= z) && (z <= 60)) U[40,50] ((55 <= z) && (z <= 60)))` | W4402300289:F1:D1 |
| unsatisfiable | `(G[0,18] ((x < 1.69) && (x > -0.35) && (y < 1.15) && (y > -1.1))) && (G[15,25] ((x < 3.16) && (x > 2.16) && (y < 1.27) && (y > -1.35)))` | arxiv_2604.24907:F9:D1 |
| unsatisfiable | `(G[11,29] F[0,15] (a >= 80)) && (F[8,23] (a >= 80)) && (F[9,24] (a >= 80)) && (F[10,25] (a >= 80)) && (G[10,25] (a < 80))` | W4413131612:F15:D1, W4413131612:F15:D1:A1, W4413131612:F15:D1:A2 |
| unsatisfiable | `(X_I > 0) U[100,120] (X_I == 0)` | W4387225991:F1:D1 |
| valid | `F[0,30] ((v > 100) -> (G[0,20] (v > 100)))` | W2549790574:F31:D1 |
| valid | `F[0,30] (p_1 -> (G[0,20] p_1))` | W2549790574:F5:D1 |

### Paraphrases against their originals

The closest syntactic level of a paraphrase's two answers against that of its original's.

| Paraphrase | Paraphrases |
|---|---|
| closer | 23 (2.0%) |
| as close | 1016 (89.6%) |
| farther | 95 (8.4%) |
| original matched, paraphrase not | 62 (5.5%) |

## To read

Sheets of `roundtrip.xlsx`:

| Sheet | Descriptions | Why |
|---|---|---|
| set 1, both miss | 1035 | neither model wrote the formula back, so the pair is out: keep it when the description is enough after all, fix the formula when the description is right and the formula opaque (phi for a condition the description spells out) |
| set 1, not checkable | 106 | stlgen can't read the formula, so the pair is out: the column why not checkable says what it has that stlgen doesn't take, the models' formulas are there to compare by eye; keep it when the description is right, fix the formula into one stlgen reads (then it is checked) |
| paraphrase loses it | 62 | the original's formula was matched, the paraphrase's not: it may lose something |
| stlsat checked | 303 | the descriptions with at least one answer stlsat checked (not equivalent or renamed already, not skipped), both groups: its outcome in the columns sat |
| all | 2843 | every description |
