# Healthcare AI Search Observatory | Research Note 02

## Why missing data changes a healthcare AI readiness audit

29 December 2026. Research lead: Bhagyashree Surolia, Surolia Marketing.

### Question

How does incomplete endpoint retrieval change the interpretation of a technical readiness snapshot? This is a secondary analysis of the 24 December v2 dataset, not a new crawl or citation study.

| Specialty | Domains attempted | Complete homepage HTML | Complete robots.txt (HTTP 200) | Verified llms.txt text | Comparable llms.txt endpoints |
| --- | ---: | ---: | ---: | ---: | ---: |
| Addiction Treatment | 10 | 6 | 6 | 2 | 6 |
| Plastic Surgery | 10 | 9 | 9 | 6 | 9 |
| Fertility & IVF | 10 | 8 | 8 | 3 | 8 |
| Longevity & Regenerative | 10 | 9 | 9 | 6 | 8 |
| Multi-Location Groups | 10 | 6 | 6 | 2 | 5 |
| Total | 50 | 38 | 38 | 19 | 36 |

Comparable means a verified text file or HTTP 404. It excludes HTML soft errors and other ambiguous responses. This stricter denominator differs from analyses that report every clean 200 or 404 response, including an HTML response.

### Interpretation

The 19 verified text files are 38% of all 50 attempted domains, or 52.8% of the 36 strictly comparable endpoints. Neither is a representative adoption estimate. Fourteen domains have unknown or ambiguous file status under this definition. If every unknown had a valid file, the logical upper bound would be 33 of 50 (66%); if none did, the lower bound would be 19 of 50 (38%). These are descriptive worst-case bounds, not confidence intervals.

Capture coverage differs between specialties. Treating every failed request as a negative feature would penalize the specialties with fewer observable sites. HTTP restrictions may reflect a firewall, a transient error, or a client's access context; they do not establish that an AI platform cannot access the site.

### Reproduce

Run from the repository root:

```python
import csv
from collections import defaultdict
with open("healthcare_ai_crawl_entity_audit_2026-12-24_v2.csv", newline="", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))
groups = defaultdict(list)
for r in rows:
    groups[r["specialty"]].append(r)
for name, group in groups.items():
    print(name, len(group),
          sum(r["homepage_fetch_state"] == "ok" and r["homepage_truncated"] == "False" for r in group),
          sum(r["robots_status"] == "200" and r["robots_truncated"] == "False" for r in group),
          sum(r["llms_txt_real"] == "True" for r in group),
          sum(r["llms_txt_real"] == "True" or r["llms_txt_status"] == "404" for r in group))
```

### Recommended reporting rule

Publish four values, not just a percentage: attempted endpoints, usable observations, positive observations and unknowns. Recheck access failures under authorized, ordinary request conditions; do not attempt to evade site access restrictions. Distinguish explicitly named crawler directives from effective path permission and technical accessibility from actual citation. Do not claim causation without a separate design.

Original research: https://suroliamarketing.com/insights/healthcare-homepage-markup-ai-crawler-audit-2026/

Methodology: AI-assisted secondary computation from the existing open dataset. No patient or nonpublic client data.
