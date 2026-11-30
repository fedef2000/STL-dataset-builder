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
| - power (^) | 27 | 0 |
| - bound with an expression | 27 | 0 |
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

On the descriptions the syntactic check didn't match. stlsat says whether the answer means the same as the dataset's formula (discrete time, inclusive until): equivalent (a match), stronger (the answer asks more: it implies the dataset's formula, not the converse), weaker (the converse), incomparable (neither implies the other), unknown (past its time). inf and the named interval ends get values, the same in both formulas (a parameter above every number of the two, inf the highest bound plus 10): the outcome holds for those. It can't take arithmetic beyond affine, nor the answers with other numbers of atoms, signals or parameters than the dataset's formula: when neither answer can be checked, the description isn't (why below, per answer: a description may have two reasons).

|  | set 1 | paraphrases |
|---|---|---|
| to check | 1038 | 71 |
| not checkable by stlsat | 705 (67.9%) | 24 (33.8%) |
| - a different number of atoms | 497 | 13 |
| - a different number of parameters | 111 | 5 |
| - a different number of signals | 113 | 2 |
| - the answer can't be read (unparseable or empty) | 50 | 5 |
| - too many renamings to try | 11 | 0 |
| - arithmetic beyond affine | 6 | 0 |
| checked | 333 (32.1%) | 47 (66.2%) |
| - equivalent | 7 (2.1%) | 11 (23.4%) |
| - stronger | 121 (36.3%) | 16 (34.0%) |
| - weaker | 77 (23.1%) | 12 (25.5%) |
| - incomparable | 122 (36.6%) | 8 (17.0%) |
| - unknown | 6 (1.8%) | 0 (0.0%) |
| **match** (equivalent) | 7 | 11 |
| **no match** | 1031 | 60 |

Not in the count above: stlsat checks the answers at near too, already a match for the syntactic check, and finds most of them not equivalent (mostly < vs <=). The descriptions whose closest answer is near, by the best outcome of their near answers:

|  | set 1 | paraphrases |
|---|---|---|
| near | 76 | 127 |
| - equivalent | 3 | 1 |
| - stronger | 40 | 70 |
| - weaker | 24 | 39 |
| - incomparable | 7 | 13 |
| - unknown | 0 | 0 |
| - sat_skipped | 2 | 4 |

## 5. The dataset

How the candidates are split (src/dataset/sets.py, split). A fixed formula is the one checked (step 7 applies the fix before the round trip), so a fixed description is in by its match like the others; "by hand only" are those kept with no match.

|  | set 1 | paraphrases |
|---|---|---|
| **in the dataset** | 572 (33.4%) | 1075 (94.6%) |
| - syntactic match | 565 | 1063 |
| - semantic match (stlsat only) | 7 | 11 |
| - by hand only (kept with no match) | 0 | 1 |
|   of the pairs in, read by hand: kept | 22 | 1 |
|   of the pairs in, read by hand: fixed | 15 | 0 |
| **out** | 1140 (66.6%) | 61 (5.4%) |
| - dropped by hand | 3 | 2 |
| - both miss | 1031 | 59 |
| - not checkable | 106 | 0 |

The dataset: 572 set 1 + 1075 paraphrases = 1647 pairs.

## Details

### Matches per model

Share of the checkable descriptions whose formula each model matched (either check), both matched, or neither did.

| Group | gemini-3.8-flash:off | gpt-6-luna:medium | Both | Neither |
|---|---|---|---|---|
| set 1 | 548 (34.2%) | 516 (32.2%) | 492 (30.7%) | 1031 (64.3%) |
| paraphrases | 1042 (91.9%) | 1001 (88.3%) | 969 (85.4%) | 60 (5.3%) |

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
| set 1 | gemini-3.8-flash:off | 1098 | 7 | 131 | 108 | 138 | 10 | 704 |
| set 1 | gpt-6-luna:medium | 1105 | 9 | 141 | 97 | 137 | 4 | 717 |
| paraphrases | gemini-3.8-flash:off | 216 | 13 | 91 | 56 | 27 | 0 | 29 |
| paraphrases | gpt-6-luna:medium | 259 | 21 | 84 | 55 | 26 | 0 | 73 |

Matches found only by stlsat (the answer's level is same_pattern or different), per model:

| Group | gemini-3.8-flash:off | gpt-6-luna:medium |
|---|---|---|
| set 1 | 6 | 7 |
| paraphrases | 12 | 20 |

Why stlsat skipped an answer (both models together, near answers included):

| Reason | Answers |
|---|---|
| a different number of atoms | 1027 |
| a different number of parameters | 257 |
| a different number of signals | 195 |
| too many renamings to try | 31 |
| arithmetic beyond affine | 13 |

### Formulas stlsat flags

Dataset formulas that nothing satisfies (unsatisfiable) or everything does (valid), for stlsat: against them, equivalent says little.

| Flag | Formula | Descriptions |
|---|---|---|
| unsatisfiable | `(!Q_i_pi_1 && !Q_j_pi_2) U[0,inf] (Q_i_pi_1 && (F[tau,inf] Q_j_pi_2))` | W2980274526:P8:D1 |
| unsatisfiable | `(!Q_pi_1 && !Q_pi_2) U[0,inf] (Q_pi_1 && (F[0,delta] Q_pi_2))` | W2980274526:P6:D1 |
| unsatisfiable | `(!varphi) U[0,alpha] (G[0,beta) varphi)` | W4293399553:P1:D1, W4293399553:P8:D1, W4293399553:P9:D1, W4293399553:P10:D1, W4293399553:P10:D2, W4293399553:P11:D1, W4293399553:P11:D2, W4293399553:P13:D1, W4293399553:P13:D2, W4293399553:P13:D3, W4375852066:P7:D1, W4293399553:P9:D1:A1, W4293399553:P9:D1:A2, W4293399553:P13:D1:A1, W4293399553:P13:D1:A2, W4293399553:P13:D3:A1, W4293399553:P13:D3:A2 |
| unsatisfiable | `((!pi_B) U[0,T] pi_A) && ((!pi_C) U[0,T] pi_B) && (F[0,T] pi_C) && (G[0,T] !pi_O)` | arxiv_2605.02361:P3:D1 |
| unsatisfiable | `(F[0,20] ((0 <= z) && (z <= 20))) && (F[0,20] ((15 <= z) && (z <= 30))) && (((30 <= z) && (z <= 60)) U[40,50] ((55 <= z) && (z <= 60)))` | W4402300289:F1:D1 |
| unsatisfiable | `(F[0,T] pi_A) && ((F[0,T] pi_B) || (F[0,T] pi_C)) && (F[0,T] pi_R) && ((!pi_B) U[0,T] pi_A) && ((!pi_C) U[0,T] pi_A) && (((!pi_R) U[0,T] pi_B) || ((!pi_R) U[0,T] pi_C))` | arxiv_2607.03781:P3:D1 |
| unsatisfiable | `(F[0,T] pi_A) && (F[0,T] pi_B) && (F[0,T] pi_R) && ((!pi_B) U[0,T] pi_A) && ((!pi_R) U[0,T] pi_B)` | arxiv_2607.03781:P2:D1 |
| unsatisfiable | `(G[0,18] ((x < 1.69) && (x > -0.35) && (y < 1.15) && (y > -1.1))) && (G[15,25] ((x < 3.16) && (x > 2.16) && (y < 1.27) && (y > -1.35)))` | arxiv_2604.24907:F9:D1 |
| unsatisfiable | `(G[11,29] F[0,15] (a >= 80)) && (F[8,23] (a >= 80)) && (F[9,24] (a >= 80)) && (F[10,25] (a >= 80)) && (G[10,25] (a < 80))` | W4413131612:F15:D1, W4413131612:F15:D1:A1, W4413131612:F15:D1:A2 |
| unsatisfiable | `(I_bar > 0) U[100,t] (I_bar == 0)` | W4280651927:P3:D1 |
| unsatisfiable | `(X_I > 0) U[100,120] (X_I == 0)` | W4387225991:F1:D1 |
| valid | `F[0,30] ((v > 100) -> (G[0,20] (v > 100)))` | W2549790574:F31:D1 |
| valid | `F[0,30] (p_1 -> (G[0,20] p_1))` | W2549790574:F5:D1 |
| valid | `G[0,inf] (((TL_color == red) && ((D_stopline < 2) || (D_junction < 2)) && !(direction == right)) -> (((F[0,3] (speed < 0.5)) && ((TL_color == red) && ((D_stopline < 2) || (D_junction < 2)) && (direction == right) && !PriorityV_20 && !PriorityP_20)) -> (F[0,2] (speed > 0.5))))` | W4394769501:F1:D1 |
| valid | `G[0,inf] ((c_e >= 1.25) -> (((F[0,2] G[0,1] (theta_e <= 0)) && (c_e <= -1.25)) -> (F[0,2] G[0,1] (theta_e >= 0))))` | W4316813665:F9:D1, W4413156306:F4:D1 |
| valid | `G[0,inf] (true -> (F[1,inf] true))` | W7169019529:F12:D1, W7169019529:F12:D1:A1, W7169019529:F12:D1:A2 |

### Paraphrases against their originals

The closest syntactic level of a paraphrase's two answers against that of its original's.

| Paraphrase | Paraphrases |
|---|---|
| closer | 23 (2.0%) |
| as close | 1016 (89.6%) |
| farther | 95 (8.4%) |
| original matched, paraphrase not | 60 (5.3%) |

## To read

Sheets of `roundtrip.xlsx`:

| Sheet | Descriptions | Why |
|---|---|---|
| set 1, both miss | 1031 | neither model wrote the formula back, so the pair is out: keep it when the description is enough after all, fix the formula when the description is right and the formula opaque (phi for a condition the description spells out) |
| set 1, not checkable | 106 | stlgen can't read the formula, so the pair is out: the column why not checkable says what it has that stlgen doesn't take, the models' formulas are there to compare by eye; keep it when the description is right, fix the formula into one stlgen reads (then it is checked) |
| paraphrase loses it | 60 | the original's formula was matched, the paraphrase's not: it may lose something |
| stlsat checked | 662 | the descriptions with at least one answer stlsat checked (not equivalent or renamed already, not skipped), both groups: its outcome in the columns sat |
| all | 2843 | every description |
