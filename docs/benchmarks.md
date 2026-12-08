# Intesta benchmark evidence

These historical comparisons are not current production measurements, general accuracy guarantees or independent audits.

| Study | Finding | What can be reproduced publicly |
|---|---|---|
| [August 2026: MCP versus scraping](https://intesta.io/benchmark) | Both arms answered 9 of 10 questions correctly. Scraping gave one incorrect value; MCP returned not-found once. | Published method and totals; no complete replay bundle. |
| [September 2026: evidence-gated retrieval versus RAG](https://intesta.io/benchmark-rag) | Across the same 44 labeled questions, Intesta's pre-scored `wrong` count was 26 in run 1 and 3 in run 4. Correct answers remained at 14. | Download published JSONL and recount its verdict labels. No new model execution. |

## September: independently recount the published labels

| File | Arm | Correct | Refused | Wrong | Stale served as current |
|---|---|---:|---:|---:|---:|
| Run 1 | Intesta | 14 | 4 | 26 | 0 |
| Run 4 | Intesta | 14 | 27 | 3 | 0 |
| Run 1 and run 4 (each) | RAG | 15 | 19 | 0 | 10 |

The two arms have different error categories: `wrong` and `stale_served` are not merged. More refusals are not more correct answers. Run 3 is labeled contaminated by the study and excluded here. The August scraper had access to HTML/JS only, while the passport and ground truth drew on the pool API. August network timings are not end-to-end timings.

From this repository root, with Python 3 and an internet connection:

```sh
python3 examples/recount-rag.py
```

The script verifies the two raw JSONL snapshots by SHA-256, checks 44 records per run and the same ordered questions and reference labels, then prints counts from existing verdicts. It does not judge answers, rerun models, call n8n or modify Intesta. Files: [run 1](https://intesta.io/benchmark-rag/data/run1.jsonl) and [run 4](https://intesta.io/benchmark-rag/data/run4.jsonl). Public data and counts were checked again on 8 December 2026.

## External Recency Gate comparison

**External artifacts pending; no results.** The original v1.1.0 frozen-clock workflow, case definitions and fixture/assertion bundle were not available for a replay. Intesta's internal regression results do not stand in for the external benchmark; no result is reported for T09 or T11.

For a broader comparison, publish a held-out set across unrelated domains, freeze equivalent inputs and model versions, report refusals and stale answers separately, and record comparable end-to-end timings.
