# Healthcare AI Search Observatory

**Bhagyashree Surolia · Research collection · December 2026**

An open research collection examining how public healthcare information is structured, accessed and retrieved. The work is designed for healthcare leaders and search teams deciding what to verify before investing in AI discovery.

The collection separates technical accessibility, web retrieval, actual answer citations and patient acquisition. These are different stages, and success at one does not establish success at another.

[Research website](https://suroliamarketing.com/) · [Companion article](https://suroliamarketing.com/insights/healthcare-homepage-markup-ai-crawler-audit-2026/) · [Original public dataset](healthcare_ai_crawl_entity_audit_2026-12-24_v2.csv)

## Start with the evidence

| Observation | What it means for decision-making |
|---|---|
| 38 of 50 public US healthcare homepages were fully retrieved in the technical study. | Record access failures separately from absent features; a blocked request is not evidence that a provider lacks markup. |
| Nineteen of the 38 retrieved homepages contained healthcare-specific Schema.org types. | Inspect the underlying organization, location and clinician information; the appropriate markup may sit on a deeper page. |
| Nineteen domains published a verified non-HTML `llms.txt` file. | Treat root files as an observable technical feature, not proof of AI citation or patient demand. |
| In a separate ten-query web retrieval sample, the most frequent root domain in each query accounted for 28 of 50 returned links. | Count domain and organization diversity, not just the number of URLs. This was retrieval only, not a test of AI answers or Google search rankings. |

## Published research

| Publication | Evidence and scope |
|---|---|
| [US Healthcare Homepage & Root-Endpoint Technical Markup Snapshot](#study-01-technical-markup-and-crawler-access) · 24 Dec 2026 | Static HTTP observations across 50 public domains spanning five specialties. [Dataset](healthcare_ai_crawl_entity_audit_2026-12-24_v2.csv) · [Audit code](audit_healthcare_markup.py) · [Parser tests](test_audit_parser.py). |
| [Does an llms.txt file tell us much about homepage markup?](observatory-research-note-01.md) · 29 Dec 2026 | Secondary analysis of the 24 December snapshot with joint endpoint denominators. No fresh crawl or causal inference. |
| [Why missing data changes a healthcare AI readiness audit](observatory-research-note-02.md) · 29 Dec 2026 | Specialty coverage and missing-data sensitivity analysis. |
| [Healthcare appointment search: a ten-market retrieval concentration snapshot](appointment-web-retrieval-concentration-2026-12-29.md) · 29 Dec 2026 | Ten independent web retrieval queries and 50 returned links. [Data](appointment-web-retrieval-2026-12-29.csv) · [Analysis code](analyze_appointment_retrieval.py). Not AI citations or search rankings. |

| [Healthcare referral context: a matched-policy case series](research/referral-context-2027/README.md) · 2 Jan 2027 | Seven official pages, three purposively selected general/specialty pairs, one supplementary example. [Source CSV](research/referral-context-2027/referral-context.csv) · [Reproduction script](research/referral-context-2027/build.py) · [Denominator test](research/referral-context-2027/test.py). No model or ranking test. |

## Practical resources

- [Field guide: search discovery, model training and direct user fetch permissions](observatory-field-guide-01.md) — review of official provider documentation and a reproducible measurement protocol; not an empirical study.
- [Healthcare AI Visibility Framework](surolia-healthcare-ai-visibility-framework.md) — five evidence layers to examine from access to conversion.
- [Readiness Scorecard (standalone HTML)](healthcare-ai-readiness-scorecard.html) — download and open locally. An operational checklist, not a predictive visibility score.
- [Blank AI Citation Tracker (CSV)](ai-citation-tracker-template.csv) — a template for recording answer observations; no pre-filled results.

## Study 01: Technical markup and crawler access

A static-HTTP Python audit of 50 public US healthcare clinic and medical group domains across five specialties, inspecting homepage static HTML (`/`), `/robots.txt`, and `/llms.txt`.

**Author:** Bhagyashree Surolia, Surolia Marketing  
**Data collected:** 24 December 2026, 10:03:50 UTC (15:33:50 IST)  
**Dataset revision:** v2 — preserved in the filename for reproduction and provenance.  
**Scope:** A descriptive technical markup snapshot only. It does **not** measure rankings, AI citations, retrieval rates, or site-wide E-E-A-T. All findings below refer to the original December snapshot, not a new crawl.

### Endpoint coverage and truncation (`MAX_BYTES = 2,000,000`)

| Endpoint | Attempted | Complete Parsed / Clean | Truncated | HTTP 200 (Valid) | HTTP 200 (Soft-404 HTML) | HTTP 404 | HTTP 403 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Homepage (`/`) | 50 | **38** | 0 | 38 | 0 | 0 | 12 |
| `/robots.txt` | 50 | **38** | 0 | 38 | 0 | 0 | 12 |
| `/llms.txt` | 50 | **37** (200/404) | 0 | **19** (non-HTML >30 B) | 1 | 17 | 13 |

### Verified findings and denominators
- **`/llms.txt` verified non-HTML files:** **19 / 50 attempted (38.0%)** · **19 / 37 recorded HTTP 200/404 responses (51.4%)**, including one HTML soft-404 in the denominator. Excluding that ambiguous response gives **19 / 36 strictly comparable endpoints (52.8%)**. Neither denominator represents population-wide adoption.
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

## Standards and primary references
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

## Reproduce the audit (Python 3.9+, standard library only)

```bash
# 1. Run unit tests (truncation boundary + RFC 9309 robots.txt parser)
python3 -m unittest discover -v

# 2. Re-run the live 50-domain audit
python3 audit_healthcare_markup.py --output healthcare_ai_crawl_entity_audit_rerun.csv
```

## License and correspondence

MIT License — see [LICENSE](LICENSE).

Methodological corrections and replication questions are welcome: bhagyashree@suroliamarketing.com. This collection uses public data only; no patient or confidential client information is included.
