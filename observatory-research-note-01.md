# Healthcare AI Search Observatory

## Research note 01: Does an llms.txt file tell us much about homepage markup?

Published 29 December 2026 • Surolia Marketing • Research lead: Bhagyashree Surolia

This is a secondary analysis of the public 24 December 2026 technical snapshot, not a new crawl. The question is whether publishing a usable llms.txt file and publishing structured healthcare identity information on the homepage occur together in this convenience sample.

### Results

Of 50 US healthcare provider domains attempted, 38 homepages were fully retrieved. The comparison includes 36 domains with both complete homepage HTML and an unambiguous llms.txt result (valid text or HTTP 404). Two complete homepages were excluded because the root file result was not comparable. Inaccessible endpoints are not counted as absent.

| Observed homepage feature | Valid llms.txt (n=19) | HTTP 404 llms.txt (n=17) |
| --- | ---: | ---: |
| Healthcare-specific schema | 12 (63.2%) | 7 (41.2%) |
| Parsed JSON-LD | 17 (89.5%) | 14 (82.4%) |
| LinkedIn sameAs | 8 (42.1%) | 4 (23.5%) |
| dateModified markup | 9 (47.4%) | 7 (41.2%) |

Seven sites in the valid-file group lacked healthcare-specific types in static homepage HTML, while seven sites without an llms.txt file had those types. These assets are not interchangeable. This comparison is descriptive: the sample is small and nonrandom, the specialties differ, and the study did not observe AI citations, rankings, live crawler traffic, patient outcomes, or causality. A missing type on the homepage is not necessarily a defect; appropriate markup may appear on an inner page instead.

### Reproduce

Run this code from the repository root with Python 3.9+. The dataset is the existing v2 CSV, timestamp 2026-12-24 10:03:50 UTC.

```python
import csv
from collections import defaultdict

with open("healthcare_ai_crawl_entity_audit_2026-12-24_v2.csv", newline="", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))
groups = defaultdict(list)
for row in rows:
    if row["homepage_fetch_state"] != "ok" or row["homepage_truncated"] != "False":
        continue
    if row["llms_txt_status"] == "200" and row["llms_txt_real"] == "True":
        groups["valid"].append(row)
    elif row["llms_txt_status"] == "404":
        groups["absent"].append(row)
for name, group in sorted(groups.items()):
    fields = ["has_healthcare_schema", "has_jsonld", "same_as_has_linkedin", "has_date_modified"]
    print(name, len(group), {field: sum(r[field] == "True" for r in group) for field in fields})
```

### Practical implication

Before purchasing AI search tooling, separate three questions: can appropriate crawlers access the public information, does that information represent the actual practice accurately, and do search products retrieve or cite it? Measure each independently. Do not use file presence or schema count as a proxy for recommendations or patient acquisition.

### About the Observatory

An independent research initiative from Surolia Marketing examining how healthcare organizations are represented in search and AI retrieval systems. Studies distinguish direct observations, hypotheses and unknowns. Public data only; client and patient information is excluded. This note was computed from the existing dataset with AI-assisted analysis and drafting.

[Original study](https://suroliamarketing.com/insights/healthcare-homepage-markup-ai-crawler-audit-2026/) · [Dataset](healthcare_ai_crawl_entity_audit_2026-12-24_v2.csv) · [Research methodology](README.md)

For corrections, replication or editorial inquiries: bhagyashree@suroliamarketing.com.
