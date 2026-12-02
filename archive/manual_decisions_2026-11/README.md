# Decisions by hand until 2026-12-02 — archived

The decisions taken by hand on set 1 and its paraphrases (`data/dataset/set_1/manual.jsonl`, see "Decisions by hand"
in the readme) up to 2026-12-02. They were moved here so that the dataset's count comes from the round trip alone
(step 8), with no decision by hand; `data/dataset/set_1/manual.jsonl` starts empty and takes new decisions as before.

- `manual.jsonl`: the 44 decisions, as they were applied (format in `src/dataset/manual.py`).
- `roundtrip.xlsx`: the round trip's sheets with the decisions in the columns `decision`, `fixed formula`, `note`,
  where they were written. Moved too: left in `data/dataset/roundtrip/`, step 8 would have seen its decisions as not
  imported into the empty `manual.jsonl` and refused to rewrite it.

## The decisions

|  | keep | fix | drop |
|---|---|---|---|
| set 1 | 22 | 15 | 3 |
| paraphrases | 1 | — | 3 |

One drop (`arxiv_2603.25531:F4:D1:A1`) concerns a paraphrase that no longer existed.

## What they changed, and the dataset without them

| | with the decisions | without (2026-12-02) |
|---|---|---|
| set 1 in / out | 572 / 1140 | 572 / 1140 |
| paraphrases in / out | 1075 / 61 | 1080 / 64 |
| pairs (set 1 + paraphrases) | 1647 | 1652 |

Without the decisions, decided by the round trip:

- keep, set 1 (22): all still in: after stlsat every one is a match. The keep had no effect any more.
- fix (15): back to the paper's formula, compared with the answers already stored (no new call): 12 still in (match),
  3 out (both miss): `W1511164163:F4:D1`, `W1523101422:F3:D1`, `W2233433391:F8:D1`; their 6 paraphrases are no
  longer written (step 9 paraphrases only the pairs in). The paraphrases of the 12 still in were kept: step 9's prompt
  has step 6's formula, never the fixed one.
- drop, set 1 (3): asked to the models for the first time, all in (equivalent): `W2995364870:F11:D1`,
  `W2995364870:F7:D1`, `W4399032625:F11:D1`; their paraphrases were written (step 9) and checked.
- drop, paraphrases (2 that exist): `W4225679458:F5:D1:A1`, `:A2`: out anyway (both miss).
- keep, paraphrase (1): `W2531762107:P10:D1:A2`: out (both miss).

Cost of the rerun: about $0.03 (4 round-trip calls for the ex-drops, 5 paraphrase calls, 20 round-trip calls for the
new paraphrases).

## Using one again

Copy its line into `data/dataset/set_1/manual.jsonl`, then run steps 7 (only needed for a fix), 8, 9, 8.
