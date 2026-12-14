# Models on the test set

Correct answers per complexity of the test (step 10); mean: the plain mean of the four. Each model's report: `data/evaluation/<model>/report.md`.

| Model | complexity 1 | complexity 2 | complexity 3 | complexity 4+ | all | mean | paraphrases: all | paraphrases: mean |
|---|---|---|---|---|---|---|---|---|
| Luciole-1B-Instruct-1.1 | 5/30 (17%) | 0/25 (0%) | 0/25 (0%) | 0/15 (0%) | 5/95 (5%) | 4.2% | 38/544 (7%) | 5.9% |
| Luciole-8B-Instruct-1.1 | 3/30 (10%) | 2/25 (8%) | 2/25 (8%) | 0/15 (0%) | 7/95 (7%) | 6.5% | 35/496 (7%) | 6.2% |

## Why the answers are wrong


### Test

| Model | answers | correct | wrong formula | unreadable formula | no formula: cut at the token limit | no formula: broken JSON |
|---|---|---|---|---|---|---|
| Luciole-1B-Instruct-1.1 | 95 | 5 (5%) | 13 (14%) | 73 (77%) | 0 (0%) | 4 (4%) |
| Luciole-8B-Instruct-1.1 | 95 | 7 (7%) | 31 (33%) | 44 (46%) | 7 (7%) | 6 (6%) |

### Paraphrases

| Model | answers | correct | wrong formula | unreadable formula | no formula: cut at the token limit | no formula: broken JSON |
|---|---|---|---|---|---|---|
| Luciole-1B-Instruct-1.1 | 544 | 38 (7%) | 100 (18%) | 377 (69%) | 17 (3%) | 12 (2%) |
| Luciole-8B-Instruct-1.1 | 496 | 35 (7%) | 93 (19%) | 298 (60%) | 39 (8%) | 31 (6%) |
