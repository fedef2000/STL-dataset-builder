# Models on the test set

Correct answers per complexity of the test (step 10); mean: the plain mean of the four. Each model's report: `data/evaluation/<model>/report.md`.

| Model | complexity 1 | complexity 2 | complexity 3 | complexity 4+ | all | mean | paraphrases: all | paraphrases: mean |
|---|---|---|---|---|---|---|---|---|
| Luciole-14B-KD-Math-Instruct-1.1 | 21/30 (70%) | 5/25 (20%) | 7/25 (28%) | 3/15 (20%) | 36/95 (38%) | 34.5% | 230/544 (42%) | 38.6% |
| Luciole-1B-Instruct-1.1 | 5/30 (17%) | 0/25 (0%) | 0/25 (0%) | 0/15 (0%) | 5/95 (5%) | 4.2% | 38/544 (7%) | 5.9% |
| Luciole-23B-Instruct-1.1 | 20/30 (67%) | 5/25 (20%) | 6/25 (24%) | 2/15 (13%) | 33/95 (35%) | 31.0% | 230/544 (42%) | 39.1% |
| Luciole-8B-Instruct-1.1 | 3/30 (10%) | 2/25 (8%) | 2/25 (8%) | 0/15 (0%) | 7/95 (7%) | 6.5% | 35/496 (7%) | 6.2% |
| Luciole-8B-KD-Math-Instruct-1.1 | 16/30 (53%) | 3/25 (12%) | 5/25 (20%) | 1/15 (7%) | 25/95 (26%) | 23.0% | 164/544 (30%) | 27.1% |
| Qwen3-30B-A3B-Instruct-2507 | 21/30 (70%) | 15/25 (60%) | 14/25 (56%) | 7/15 (47%) | 57/95 (60%) | 58.2% | 371/544 (68%) | 66.0% |
| claude-sonnet-5.5 | 28/30 (93%) | 21/25 (84%) | 23/25 (92%) | 12/15 (80%) | 84/95 (88%) | 87.3% | - | - |

## Why the answers are wrong

Each answer by its outcome (share of the answers given). Wrong formula: stlgen reads it, but it is not the dataset's formula (comparator and stlsat). Unreadable formula: the answer has a formula, but stlgen can't read it (made-up notation, quantifiers, `x(t)`, ...). No formula, cut at the token limit: the model was still writing (mostly prose) when it reached its limit of new tokens. No formula, broken JSON: the model stopped by itself, but no JSON with a formula can be read in its answer.

### Test

| Model | answers | correct | wrong formula | unreadable formula | no formula: cut at the token limit | no formula: broken JSON |
|---|---|---|---|---|---|---|
| Luciole-14B-KD-Math-Instruct-1.1 | 95 | 36 (38%) | 22 (23%) | 35 (37%) | 1 (1%) | 1 (1%) |
| Luciole-1B-Instruct-1.1 | 95 | 5 (5%) | 13 (14%) | 73 (77%) | 0 (0%) | 4 (4%) |
| Luciole-23B-Instruct-1.1 | 95 | 33 (35%) | 42 (44%) | 17 (18%) | 2 (2%) | 1 (1%) |
| Luciole-8B-Instruct-1.1 | 95 | 7 (7%) | 31 (33%) | 44 (46%) | 7 (7%) | 6 (6%) |
| Luciole-8B-KD-Math-Instruct-1.1 | 95 | 25 (26%) | 39 (41%) | 28 (29%) | 0 (0%) | 3 (3%) |
| Qwen3-30B-A3B-Instruct-2507 | 95 | 57 (60%) | 31 (33%) | 7 (7%) | 0 (0%) | 0 (0%) |
| claude-sonnet-5.5 | 95 | 84 (88%) | 9 (9%) | 2 (2%) | 0 (0%) | 0 (0%) |

### Paraphrases

| Model | answers | correct | wrong formula | unreadable formula | no formula: cut at the token limit | no formula: broken JSON |
|---|---|---|---|---|---|---|
| Luciole-14B-KD-Math-Instruct-1.1 | 544 | 230 (42%) | 127 (23%) | 184 (34%) | 1 (0%) | 2 (0%) |
| Luciole-1B-Instruct-1.1 | 544 | 38 (7%) | 100 (18%) | 377 (69%) | 17 (3%) | 12 (2%) |
| Luciole-23B-Instruct-1.1 | 544 | 230 (42%) | 193 (35%) | 119 (22%) | 1 (0%) | 1 (0%) |
| Luciole-8B-Instruct-1.1 | 496 | 35 (7%) | 93 (19%) | 298 (60%) | 39 (8%) | 31 (6%) |
| Luciole-8B-KD-Math-Instruct-1.1 | 544 | 164 (30%) | 162 (30%) | 211 (39%) | 3 (1%) | 4 (1%) |
| Qwen3-30B-A3B-Instruct-2507 | 544 | 371 (68%) | 143 (26%) | 29 (5%) | 0 (0%) | 1 (0%) |
| claude-sonnet-5.5 | 0 | - | - | - | - | - |
