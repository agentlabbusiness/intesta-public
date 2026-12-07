# Benchmark evidence

These are dated studies, not product-wide accuracy or performance guarantees.

## August 18: one mining-pool case study

[Study and method](https://intesta.io/benchmark). One pool, 10 questions,
9 correct in each arm. The site-only scraper made one numerical error, while
the MCP arm returned not-found once. The passport and reference snapshot
both drew on the pool API, whereas the scrape arm was limited to HTML/JS.
Only network time was recorded comparably; full MCP elapsed time was not
measured. There is no public complete August replay package linked.

## September: scoped RAG comparison

[Method, limitations and raw JSONL](https://intesta.io/benchmark-rag).
The reported confidently-wrong count for Intesta went from 26 to 3 across
the same 44 questions. Run 4 still had three incorrect outcomes. The RAG
arm had zero entries labeled `wrong`, with ten distinct
`stale_served` entries. These are separate metrics.

Run the included [scoring check](../examples/recount-rag.py) to recount the
published files. This is a reproduction of the published counts, not a
rerun of the models or an independent audit. A general benchmark would need
multiple unrelated verticals, frozen comparable inputs, a held-out test
set, pinned model versions and matched end-to-end timing.
