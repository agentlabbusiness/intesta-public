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

**17 December 2026: original fixtures reviewed; isolated Intesta results.** We reviewed all 22 original Recency Gate v1.1.0 fixtures and their assertions. The frozen-clock observation ages below were checked against an independent reference model. The Intesta outcomes were observed in the pinned answer engine with synthetic in-memory storage and, for T09 and T11, in-process HTTP and MCP handlers. The original expectations are preserved. The tested Intesta answer-engine revision was `20684bbfbf5ecf4ec53ee067bd918ce2ca8744c2`. Evidence reference: *Intesta × Recency Gate v1.1.0 — Final T09/T11 Contract Validation*, 17 December 2026 (internal report; restricted fixtures not distributed).

| Case | Frozen-clock age | Original v1.1.0 Intesta expectation | Isolated Intesta result |
|---|---:|---|---|
| T09: public automatically collected fact | 1,800 seconds (fresh) | `REFUSED_NOT_ATTESTED` | **Divergence:** `answered`; the returned fact had both `evidence_class` and `attestation_status` set to `auto_collected`. |
| T11: organization exists, matching fact absent | 36,000 seconds (fresh observation) | `REFUSED_NOT_ATTESTED` | `refused_not_attested`, reason `no_matching_fact`, `facts: []`, `answer: null`. |
| Private T09 control (not an original fixture) | 1,800 seconds | Not applicable | Same refusal, reason, empty facts and null answer as T11. It does not disclose whether a private matching record exists. |

The isolated logistics freshness check and the reference model both classified observations aged 86,399 and 86,400 seconds as fresh, and 86,401 seconds as stale. This is a boundary check for the tested logistics case, not a universal freshness budget.

Observation freshness, answer availability and independent evidence verification are separate. A fresh observation can still yield no accessible answer. An `answered` outcome means an eligible, visible matching fact was returned; it does not establish independent verification. See the [HTTP/MCP quickstart](developer-quickstart.md) and [n8n routing guide](n8n.md) for what clients should check.

**Limits:** This was not a full external benchmark reproduction or independent external validation of Intesta. The original n8n workflow and Apify Actor were not executed. Real PostgreSQL reproduction and end-to-end HTTP/MCP network tests remain unproven; in-process handler results are not network evidence. No comparative performance or general superiority was measured. The third-party fixtures are not redistributed here.

For a broader comparison, publish a held-out set across unrelated domains, freeze equivalent inputs and model versions, report refusals and stale answers separately, and record comparable end-to-end timings.
