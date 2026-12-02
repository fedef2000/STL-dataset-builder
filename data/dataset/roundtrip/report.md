# Round-trip check

How the round trip filters the candidates, step by step. Each description is given, alone, to two models (gemini-3.8-flash:off, gpt-6-luna:medium, one answer each; prompt: `src/evaluation/roundtrip.py`), which write the formula from it. Each answer is then compared with the dataset's formula, first by how it is written (syntactic check, `src/evaluation/compare.py`), then, when that finds no match, by what it means (semantic check, stlsat, `src/evaluation/sat.py`). A description is in the dataset when at least one of its two answers matches at either check. Counts are per description: of its two answers, the closer one counts. Groups: set 1 (every description of the papers, step 7) and its paraphrases (step 9).

## 1. At the start

|  | set 1 | paraphrases |
|---|---|---|
| candidates (descriptions) | 1712 | 1144 |
| their formulas | 1607 | 558 |
| given to the models | 1712 | 1144 |

## 2. Not checkable at all

stlgen can't read the dataset's formula, so there is no tree to compare an answer with: neither check can be made, and the description is out (sheet "set 1, not checkable" of roundtrip.xlsx). Why (a description may have two reasons):

|  | set 1 | paraphrases |
|---|---|---|
| not checkable | 106 (6.2%) | 0 (0.0%) |
| - decimal bound | 45 | 0 |
| - power (^) | 27 | 0 |
| - bound with an expression | 27 | 0 |
| - F or G with both ends open | 8 | 0 |
| - a name both a signal and a bound | 4 | 0 |

## 3. Syntactic check (compare.py)

On every checkable description. equivalent: the same formula; renamed: the same with other names; near: the same apart from < vs <=, an open vs a closed interval end, or an outer G[0,inf] — these three are a match. different: anything else; unparseable: the answer can't be read (or the model wrote no formula). The different ones go on to the semantic check. Shares of the checked descriptions.

|  | set 1 | paraphrases |
|---|---|---|
| checked | 1606 | 1144 |
| - equivalent | 323 (20.1%) | 620 (54.2%) |
| - renamed | 155 (9.7%) | 309 (27.0%) |
| - near | 86 (5.4%) | 139 (12.2%) |
| - different | 1023 (63.7%) | 70 (6.1%) |
| - unparseable | 19 (1.2%) | 6 (0.5%) |
| **match** | 564 (35.1%) | 1068 (93.4%) |
| **no match: to the semantic check** | 1023 (63.7%) | 70 (6.1%) |

Equivalent: both formulas are brought to one standard form (compare.py: -> and negations rewritten, && and || flattened and sorted, G split over && and F over ||, a comparison as one polynomial against 0, divided by its largest coefficient), which is then compared as text:

| Dataset's formula | Answer | Standard form of both | What it shows |
|---|---|---|---|
| `G[0,20] !b` | `!(F[0,20] b)` | `G[0,20] !b` | negation pushed down to the atoms: !F b = G !b |
| `G[0,t] F[0,5] (x - 2 > 0)` | `G[0,t] (F[0,5] (x > 2))` | `G[0,t] (F[0,5] (2 - x < 0))` | a comparison as one polynomial against 0 |
| `G[0,inf] (\|c_e\| <= 2.25)` | `G[0,inf] ((c_e >= -2.25) && (c_e <= 2.25))` | `(G[0,inf] (-9/4 - c_e <= 0)) && (G[0,inf] (-9/4 + c_e <= 0))` | an absolute value against a number opened into two comparisons; G split over && |
| `G[0,inf] (alpha -> (!F[0,delta] beta))` | `G[0,inf] (alpha -> G[0,delta] !beta)` | `G[0,inf] ((G[0,delta] !beta) \|\| !alpha)` | a -> b = !a \|\| b, and !F = G ! |

Renamed: the same standard form once the answer's names (signals, atoms, parameters) are replaced one to one by the dataset's:

| Dataset's formula | Answer | Renaming | What it shows |
|---|---|---|---|
| `(G[0,T] (x >= c_1)) && (G[0,T] (x <= c_2))` | `G[0,H] ((signal >= c1) && (signal <= c2))` | H -> T, c2 -> c_2, signal -> x, c1 -> c_1 | a signal and three parameters; G split over && |
| `varphi_1 U[t_1,t_2] varphi_2` | `phi_1 U[t1,t2] phi_2` | t1 -> t_1, t2 -> t_2, phi_1 -> varphi_1, phi_2 -> varphi_2 | the parameters of an interval |
| `G[0,inf] (p -> (F[0,b] q))` | `G[0,inf] (request -> (F[0,T] response))` | T -> b, response -> q, request -> p | atoms and a parameter |

Near: the same once a detail a description seldom states is set aside:

| Dataset's formula | Answer | What differs |
|---|---|---|
| `G[0,inf] (x < p)` | `G[0,inf] (x <= p)` | strict: < vs <= |
| `F[0,3) phi` | `F[0,3] phi` | open_end: [0,3) vs [0,3] |

## 4. Semantic check (stlsat)

On the descriptions the syntactic check found different. stlsat says whether the answer means the same as the dataset's formula, the original (discrete time, inclusive until): equivalent (a match), generated implies original (the answer asks more: it implies the original, not the converse), original implies generated (the converse), incomparable (neither implies the other), unknown (past its time). inf and the named interval ends get values, the same in both formulas (a parameter above every number of the two, inf the highest bound plus 10): the outcome holds for those. It can't take arithmetic beyond affine, nor the answers with other numbers of atoms, signals or parameters than the dataset's formula: when neither answer can be checked, the description isn't (why below, per answer: a description may have two reasons).

|  | set 1 | paraphrases |
|---|---|---|
| to check | 1023 | 70 |
| not checkable by stlsat | 689 (67.4%) | 21 (30.0%) |
| - a different number of atoms | 500 | 14 |
| - a different number of parameters | 111 | 5 |
| - a different number of signals | 113 | 2 |
| - the answer can't be read (unparseable or empty) | 31 | 1 |
| - too many renamings to try | 11 | 0 |
| - arithmetic beyond affine | 6 | 0 |
| checked | 334 (32.6%) | 49 (70.0%) |
| - equivalent | 8 (2.4%) | 12 (24.5%) |
| - generated implies original | 121 (36.2%) | 17 (34.7%) |
| - original implies generated | 77 (23.1%) | 11 (22.4%) |
| - incomparable | 122 (36.5%) | 9 (18.4%) |
| - unknown | 6 (1.8%) | 0 (0.0%) |
| **match** (equivalent) | 8 | 12 |
| **no match** | 1015 | 58 |

Not in the count above: stlsat checks the answers at near too, already a match for the syntactic check, and finds most of them not equivalent (mostly < vs <=). The descriptions whose closest answer is near, by the best outcome of their near answers:

|  | set 1 | paraphrases |
|---|---|---|
| near | 86 | 139 |
| - equivalent | 3 | 1 |
| - generated implies original | 44 | 74 |
| - original implies generated | 28 | 44 |
| - incomparable | 9 | 16 |
| - unknown | 0 | 0 |
| - sat_skipped | 2 | 4 |

## 5. The dataset

How the candidates are split (src/dataset/sets.py, split).

|  | set 1 | paraphrases |
|---|---|---|
| **in the dataset** | 572 (33.4%) | 1080 (94.4%) |
| - syntactic match | 564 | 1068 |
| - semantic match (stlsat only) | 8 | 12 |
| **out** | 1140 (66.6%) | 64 (5.6%) |
| - both miss | 1034 | 64 |
| - not checkable | 106 | 0 |

The dataset: 572 set 1 + 1080 paraphrases = 1652 pairs.

## To read

Sheets of `roundtrip.xlsx`:

| Sheet | Descriptions | Why |
|---|---|---|
| set 1, both miss | 1034 | neither model wrote the formula back, so the pair is out |
| set 1, not checkable | 106 | stlgen can't read the formula, so the pair is out: the column why not checkable says what it has that stlgen doesn't take, the models' formulas are there to compare by eye |
| paraphrase loses it | 64 | the original's formula was matched, the paraphrase's not: it may lose something |
| stlsat checked | 683 | the descriptions with at least one answer stlsat checked (not equivalent or renamed already, not skipped), both groups: its outcome in the columns sat |
| all | 2856 | every description |
