# Healthcare appointment search: a ten-market web retrieval concentration snapshot

**Author:** Bhagyashree Surolia, Surolia Marketing. **Collected:** 29 December 2026 (India time). **Study type:** original descriptive web retrieval snapshot.

## What was observed

Across ten distinct US specialty and city appointment queries, the first five returned links per query represented an average of **3.2 distinct root domains**. Two queries returned five links from one root domain. In five of ten queries, one root domain accounted for at least three of the five returned links. Across all ten queries, the most frequent domain in each query accounted for 28 of 50 returned slots (56%).

These are descriptive properties of a small web retrieval sample, not Google rankings, AI answer citations, recommendations, patient choice or conversion rates. Domains are not necessarily independent organizations.

## Methods

Ten English-language non-branded appointment or consultation queries were submitted independently to the ChatGPT web search retrieval service on 29 December. Up to five web results per query were requested; the first five displayed source entries were recorded as returned, including repeated URLs or domain variants. One preliminary market query was replaced to avoid potential consulting overlap before the analysis. The final ten prompts were convenience-selected and not a random sample. Geography and personalization of the underlying retrieval system were not controlled or visible; geography was explicitly stated in the text. Root domains were grouped by the final two hostname labels; all observed domains in this sample use single-label public suffixes. Two institution-owned domains may represent the same organization, so organization concentration could differ.

| Query | Exact wording | Returned slots | Distinct root domains | Largest domain count |
|---|---|---:|---:|---:|
| 1 | cardiology specialists appointment Chicago Illinois | 5 | 1 | 5 |
| 2 | orthopedic spine specialist appointment Dallas Texas | 5 | 5 | 1 |
| 3 | ophthalmology clinic appointment Minneapolis Minnesota | 5 | 4 | 2 |
| 4 | gynecology menopause clinic appointment Philadelphia Pennsylvania | 5 | 3 | 3 |
| 5 | dermatology clinic appointment Atlanta Georgia | 5 | 4 | 2 |
| 6 | gastroenterology specialist appointment Phoenix Arizona | 5 | 1 | 5 |
| 7 | neurology specialist appointment Denver Colorado | 5 | 3 | 3 |
| 8 | fertility clinic consultation Boston Massachusetts | 5 | 5 | 1 |
| 9 | urology clinic appointment Seattle Washington | 5 | 2 | 4 |
| 10 | endocrinology specialist appointment Tampa Florida | 5 | 4 | 2 |

## Interpretation

A result list can appear broad while presenting several different pages from the same domain. Counting result slots alone is therefore insufficient to assess diversity of discovery sources. Separately track page-level retrieval, domain diversity, organization diversity, actual answer citations and observed conversion outcomes. A source returned by a web search tool is not necessarily cited by an answer engine.

## Reproduction

The exact prompt, returned position, source URL and host-derived root domain are preserved in [the CSV](appointment-web-retrieval-2026-12-29.csv). Run [the analysis script](analyze_appointment_retrieval.py) with Python 3.9+ to reproduce the counts. A repeat collection may differ due to retrieval changes, location or personalization. No private client or patient data was used; no contact forms were submitted. This is search methodology research, not healthcare advice, and no provider quality is assessed.

## Limits

Small nonrandom, single-time, single-retrieval-surface sample. No direct Google SERP observation, no AI answers tested, no click data, no clinical or commercial outcomes, no causal inference. The study is not a visibility index or population estimate.