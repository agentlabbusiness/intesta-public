#!/usr/bin/env python3
"""Recount public, pre-scored benchmark JSONL. Does not rerun inference."""
from collections import Counter
import json
from urllib.request import Request, urlopen

base = "https://intesta.io/benchmark-rag/data/"
for number in (1, 4):
    name = f"run{number}.jsonl"
    req = Request(base + name, headers={"User-Agent": "Intesta-public-examples/1.0"})
    with urlopen(req, timeout=15) as result:
        rows = [json.loads(line) for line in result if line.strip()]
    assert len(rows) == 44, f"{name}: expected 44 records"
    scores = {
        arm: dict(sorted(Counter(row[arm]["verdict"] for row in rows).items()))
        for arm in ("intesta", "rag")
    }
    print(json.dumps({"file": name, "records": len(rows), **scores}, sort_keys=True))
