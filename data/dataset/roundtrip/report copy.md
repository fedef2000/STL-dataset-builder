# Round-trip check

How the round trip filters the candidates, step by step. Each description is given, alone, to two models (gemini-3.8-flash:off, gpt-6-luna:medium, one answer each; prompt: `src/evaluation/roundtrip.py`), which write the formula from it. Each answer is then compared with the dataset's formula, first by how it is written (syntactic check, `src/evaluation/compare.py`), then, when that finds no match, by what it means (semantic check, stlsat, `src/evaluation/sat.py`). A description is in the dataset when at least one of its two answers matches at either check. Counts are per description: of its two answers, the closer one counts. Groups: set 1 (every description of the papers, step 7) and its paraphrases (step 9).


##  Not checkable at all

stlgen can't read the dataset's formula, so there is no tree to compare an answer with: no check can be made and the description is out.

|  | set 1 | paraphrases |
|---|---|---|
| not checkable | 106 (6.2%) | 0 (0.0%) |
| - decimal bound | 45 | 0 |
| - bound with an expression | 27 | 0 |
| - power (^) | 27 | 0 |
| - F or G with both ends open | 8 | 0 |
| - a name both a signal and a bound | 4 | 0 |

##  Tree comparison

- equivalent: the same formula; 
- renamed: the same with other names; 
- near: the same apart from < vs <=, an open vs a closed interval end, or an outer G[0,inf]. 
- different: anything else; 
- unparseable: the answer can't be read (or the model wrote no formula).

|  | set 1 | paraphrases |
|---|---|---|
| checked | 1606 | 3432 |
| - equivalent | 323 (20.1%) | 1835 (53.5%) |
| - renamed | 155 (9.7%) | 921 (26.8%) |
| - near | 84 (5.2%) | 419 (12.2%) |
| - different | 1025 (63.8%) | 243 (7.1%) |
| - unparseable | 19 (1.2%) | 14 (0.4%) |
| **match** | 562 (35.0%) | 3175 (92.5%) |
| **no match: to the stlsat check** | 1025 (63.8%) | 243 (7.1%) |

both formulas are brought to one standard form (negations rewritten, && and || flattened and sorted, G split over && and F over ||, a comparison as one polynomial against 0, divided by its largest coefficient), which is then compared as text:

| Dataset's formula | Answer | Standard form of both |  |
|---|---|---|---|
| `G[0,20] !b` | `!(F[0,20] b)` | `G[0,20] !b` | negation pushed down to the atoms |
| `G[0,t] F[0,5] (x - 2 > 0)` | `G[0,t] (F[0,5] (x > 2))` | `G[0,t] (F[0,5] (2 - x < 0))` | a comparison as one polynomial against 0 |
| `G[0,inf] (\|c_e\| <= 2.25)` | `G[0,inf] ((c_e >= -2.25) && (c_e <= 2.25))` | `(G[0,inf] (-9/4 - c_e <= 0)) && (G[0,inf] (-9/4 + c_e <= 0))` | an absolute value against a number opened into two comparisons; G split over && |
| `G[0,inf] (alpha -> (!F[0,delta] beta))` | `G[0,inf] (alpha -> G[0,delta] !beta)` | `G[0,inf] ((G[0,delta] !beta) \|\| !alpha)` | a -> b = !a \|\| b, and !F = G ! |

**Renamed**: the same standard form once the answer's names (signals, atoms, parameters) are replaced

| Dataset's formula | Answer | Renaming |  |
|---|---|---|---|
| `(G[0,T] (x >= c_1)) && (G[0,T] (x <= c_2))` | `G[0,H] ((signal >= c1) && (signal <= c2))` | c1 -> c_1, c2 -> c_2, H -> T, signal -> x | a signal and three parameters; G split over && |
| `varphi_1 U[t_1,t_2] varphi_2` | `phi_1 U[t1,t2] phi_2` | t1 -> t_1, t2 -> t_2, phi_1 -> varphi_1, phi_2 -> varphi_2 | the parameters of an interval |
| `G[0,inf] (p -> (F[0,b] q))` | `G[0,inf] (request -> (F[0,T] response))` | T -> b, response -> q, request -> p | atoms and a parameter |

**Near**: the same once a detail a description seldom states is set aside:

| Dataset's formula | Answer | What differs |
|---|---|---|
| `G[0,inf] (x < p)` | `G[0,inf] (x <= p)` | strict: < vs <= |
| `F[0,3) phi` | `F[0,3] phi` | open_end: [0,3) vs [0,3] |

## Stlsat check

stlsat says whether the answer implies the dataset's formula and viceversa: equivalent, generated implies original (the answer asks more: it implies the original, not the converse), original implies generated (the converse), incomparable (neither implies the other), unknown (past its time). inf and the named interval ends get values, the same in both formulas. It can't take multiplication and divisions, nor the answers with other numbers of atoms, signals or parameters than the dataset's formula.

|  | set 1 | paraphrases |
|---|---|---|
| to check | 1025 | 243 |
| not checkable by stlsat | 678 (66.1%) | 81 (33.3%) |
| - a different number of atoms | 497 | 68 |
| - a different number of parameters | 111 | 14 |
| - a different number of signals | 113 | 6 |
| - the answer can't be read (unparseable or empty) | 30 | 5 |
| - arithmetic beyond affine | 6 | 0 |
| checked | 347 (33.9%) | 162 (66.7%) |
| - equivalent | 8 (2.3%) | 35 (21.6%) |
| - generated implies original | 126 (36.3%) | 44 (27.2%) |
| - original implies generated | 76 (21.9%) | 36 (22.2%) |
| - incomparable | 130 (37.5%) | 47 (29.0%) |
| - unknown | 7 (2.0%) | 0 (0.0%) |
| **match** (equivalent) | 8 | 35 |
| **no match** | 1017 | 208 |

## The dataset


|  | set 1 | paraphrases |
|---|---|---|
| **in the dataset** | 570 (33.3%) | 3210 (93.5%) |
| - tree match | 562 | 3175 |
| - stlsat match only | 8 | 35 |
| **out** | 1142 (66.7%) | 222 (6.5%) |
| - both miss | 1036 | 210 |
| - not checkable | 106 | 0 |
|  |  |  |

The dataset: 570 set 1 + 3210 paraphrases = 3780 pairs.


## Name pairing problem

swap that is detected

Original formula: `G[0,inf] (door -> F[0,3] alarm)`

Model answer:     `G[0,inf] (alarm -> F[0,3] door)`

1. the names that are in both formulas (same name and kind) are not renamed. With `door` and `alarm` fixed, the two formulas differ.
2. To check if there's a swap, every name is renamed with a placeholder and both formulas become
   `G[0,inf] (§0§ -> F[0,3] §1§)`: they match, but only by mapping `alarm -> door` and `door -> alarm`.
3. A match that exists only if shared names move is a swap: the answer is marked `different`, with
   `swapped: alarm, door`, and the formulas are marked as `different`

swap that goes undetected

Original formula: `G[0,inf] (door -> F[0,3] alarm)`

Model answer:     `G[0,inf] (a_on -> F[0,3] d_open)`

No name is shared, so all of them are renamed. Both formulas become `G[0,inf] (§0§ -> F[0,3] §1§)` and the
formulas are marked as `renamed`



