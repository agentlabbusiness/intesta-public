#!/usr/bin/env python3
"""Verify and recount published benchmark verdicts, without running inference."""
from collections import Counter
import hashlib
import json
from urllib.request import Request, urlopen

BASE = "https://intesta.io/benchmark-rag/data/"
FILES = {
    "run1.jsonl": "28191e69ca2a532cfde02f78bfe5a16c71406290d726049d09c666fa565241ae",
    "run4.jsonl": "dfc63ac719965e59d89a63340776b18b595f65ffa355077dda44d3c2872764b7",
}
VOCABULARY = {
    "intesta": {"correct", "refused", "wrong"},
    "rag": {"correct", "refused", "wrong", "stale_served"},
}


def recount():
    reference = None
    results = []
    for name, digest in FILES.items():
        req = Request(BASE + name, headers={"User-Agent": "Intesta-public-examples/1.0"})
        with urlopen(req, timeout=15) as result:
            raw = result.read()
        if hashlib.sha256(raw).hexdigest() != digest:
            raise ValueError(f"{name}: published snapshot SHA-256 changed")
        rows = [json.loads(line) for line in raw.splitlines() if line.strip()]
        if len(rows) != 44:
            raise ValueError(f"{name}: expected 44 records, found {len(rows)}")
        cases = [(r["group"], r["q"], r["expect"]) for r in rows]
        if reference is not None and cases != reference:
            raise ValueError(f"{name}: ordered questions or reference labels differ")
        reference = cases
        scores = {}
        for arm, allowed in VOCABULARY.items():
            counts = Counter(row[arm]["verdict"] for row in rows)
            if set(counts) - allowed:
                raise ValueError(f"{name}: unexpected {arm} verdict")
            scores[arm] = {label: counts[label] for label in sorted(allowed)}
        results.append({"file": name, "records": len(rows), "sha256": digest, **scores})
    for result in results:
        print(json.dumps(result, sort_keys=True))


if __name__ == "__main__":
    recount()
