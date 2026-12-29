# US Healthcare Homepage & Root-Endpoint Technical Markup Snapshot (v2)

A reproducible, static-HTTP Python audit of 50 public US healthcare clinic and medical group domains across five specialties, inspecting three root endpoints: homepage static HTML (`/`), `/robots.txt`, and `/llms.txt`.

**Author:** Bhagyashree Surolia (Surolia Marketing — https://suroliamarketing.com/)  
**Dataset Timestamp (v2):** `2026-12-24 10:03:50 UTC` (`2026-12-24 15:33:50 IST`)  
**Companion article:** https://suroliamarketing.com/insights/healthcare-homepage-markup-ai-crawler-audit-2026/  
**Scope:** Descriptive technical markup snapshot only. Does **not** measure search rankings, AI citations, retrieval rates, or site-wide E-E-A-T.

---

## Healthcare AI Search Observatory

[Research note 01: Does an llms.txt file tell us much about homepage markup?](observatory-research-note-01.md) — published 29 December 2026. Secondary analysis of the v2 dataset with explicit joint endpoint denominators and reproduction code.

[Research note 02: Why missing data changes a healthcare AI readiness audit](observatory-research-note-02.md) — published 29 December 2026. Endpoint coverage and missing data sensitivity analysis.

[Field guide 01: Separate search, training and user fetch permissions](observatory-field-guide-01.md) — official provider documentation review and a reproducible citation measurement protocol (not an empirical result).

[Original study 02: Healthcare appointment web retrieval concentration](appointment-web-retrieval-concentration-2026-12-29.md) — 29 December 2026. Ten independent web retrieval queries, 50 returned links; not AI citation or Google ranking data.

## Free tools and methodology

[Healthcare AI Visibility Framework](surolia-healthcare-ai-visibility-framework.md) · [Readiness Scorecard (standalone HTML)](healthcare-ai-readiness-scorecard.html) · [Blank AI Citation Tracker CSV](ai-citation-tracker-template.csv)

The scorecard is a locally run checklist, not a predictive visibility score.

## Reproducible Findings Summary (v2)

### Endpoint Fetch & Truncation Transparency (`MAX_BYTES = 2,000,000`)

| Endpoint | Attempted | Complete Parsed / Clean | Truncated | HTTP 200 (Valid) | HTTP 200 (Soft-404 HTML) | HTTP 404 | HTTP 403 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Homepage (`/`) | 50 | **38** | 0 | 38 | 0 | 0 | 12 |
| `/robots.txt` | 50 | **38** | 0 | 38 | 0 | 0 | 12 |
| `/llms.txt` | 50 | **37** (200/404) | 0 | **19** (non-HTML >30 B) | 1 | 17 | 13 |

### Key Verified Counts (Exact Denominators)
- **`/llms.txt` verified non-HTML files:** **19 / 50 attempted (38.0%)** · **19 / 37 cleanly responding endpoints (51.4%)**.
- **`/robots.txt` declared AI crawler directives (`n = 38` complete files):** Evaluated per [RFC 9309](https://www.rfc-editor.org/rfc/rfc9309) for `GPTBot`, `OAI-SearchBot`, `ClaudeBot`, `PerplexityBot`, `Google-Extended`, and `CCBot`:
  - **Explicitly named exact groups:** 36 `not_named`, 1 `explicit_allow`, 1 `explicit_partial_disallow`, 0 `explicit_disallow_root`.
  - **Effective root (`/`) permission (including `User-agent: *` wildcard fallback):** **38 / 38 (100.0%)** resolve to `effective_allow_root`.
  - *Note:* `robots.txt` governs declared crawl permission only; it does not establish actual AI crawling, indexing, retrieval, or citation.
- **Homepage static JSON-LD (`n = 38` complete homepages):**
  - Valid parsed JSON-LD: **32 / 38 (84.2%)** (+1 domain with a malformed JSON-LD block that failed strict `json.loads()`; 5 with zero static JSON-LD blocks).
  - Healthcare-specific [Schema.org](https://schema.org/) types (`MedicalOrganization`, `MedicalClinic`, `MedicalBusiness`, `Physician`, `PhysiciansOffice`, `PlasticSurgery`, `MedicalWebPage`, `MedicalProcedure`, `SurgicalProcedure`, `Hospital`): **19 / 38 (50.0%)** (**0 / 6** parsed Multi-Location Groups).
  - `FAQPage` schema on `/`: **3 / 38 (7.9%)**.
  - `sameAs` entity links: **22 / 38 (57.9%)** any; **12 / 38 (31.6%)** LinkedIn; **0 / 38 (0.0%)** Wikipedia or Wikidata.
  - Homepage date/review markup: `dateModified` **16 / 38 (42.1%)** (**0 / 9** in Longevity & Regenerative); `datePublished` **13 / 38 (34.2%)**; `author` **8 / 38 (21.1%)**; `reviewedBy`/`lastReviewed` **1 / 38 (2.6%)**; HTTP `Last-Modified` header **23 / 38 (60.5%)**.

---

## Standards & Primary References
- **Robots Exclusion Protocol:** IETF RFC 9309 — https://www.rfc-editor.org/rfc/rfc9309
- **Structured Data Vocabulary:** Schema.org Medical & Organization types — https://schema.org/MedicalOrganization
- **`/llms.txt` Proposal:** Community specification (not an established Google, OpenAI, or Anthropic ranking/citation requirement) — https://llmstxt.org/

---

## Limitations
1. **Convenience sample:** 50 recognizable public US healthcare domains (10 per specialty), not a random probability sample of US healthcare websites. Zero client or NDA domains are included.
2. **Homepage-only HTML scope:** Inner clinical condition pages, physician bios, and medical articles often carry `MedicalWebPage`, `Physician`, `reviewedBy`, and `dateModified` markup omitted on `/`.
3. **Static HTTP fetch (`urllib`):** Client-side JavaScript-injected JSON-LD is not executed or captured.
4. **WAF filtering:** 12–13 domains returned HTTP 403 to a standard non-browser HTTP client and were excluded without bypassing access controls, which may introduce survivorship bias.
5. **No causal claim:** Markup presence and `robots.txt` permissions do not prove ranking advantage or AI citation performance.

---

## Reproduce Locally (Python 3.9+, Standard Library Only)

```bash
# 1. Run unit tests (truncation boundary + RFC 9309 robots.txt parser)
python3 -m unittest discover -v

# 2. Re-run the live 50-domain audit
python3 audit_healthcare_markup.py --output healthcare_ai_crawl_entity_audit_rerun.csv
```

## License
MIT License — see `LICENSE`.
