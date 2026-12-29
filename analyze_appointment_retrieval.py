"""Reproduce descriptive counts from the published web retrieval CSV."""
import csv
from collections import Counter, defaultdict
from pathlib import Path

rows = defaultdict(list)
with Path(__file__).with_name("appointment-web-retrieval-2026-12-29.csv").open(newline="", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        rows[row["query_id"]].append(row["root_domain"])
counts = [Counter(domains) for domains in rows.values()]
assert len(counts) == 10 and all(sum(c.values()) == 5 for c in counts)
print("Queries:", len(counts))
print("Returned slots:", sum(sum(c.values()) for c in counts))
print("Mean distinct root domains:", sum(len(c) for c in counts) / len(counts))
print("Single-domain queries:", sum(len(c) == 1 for c in counts))
print("Queries with largest domain count >= 3:", sum(max(c.values()) >= 3 for c in counts))
print("Largest domain slots summed across queries:", sum(max(c.values()) for c in counts))
