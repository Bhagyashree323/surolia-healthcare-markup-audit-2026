# Healthcare AI Search Observatory | Field guide 01

## Separate search, training, and direct user fetch permissions

29 December 2026. Research lead: Bhagyashree Surolia. Desk review of official provider documentation, not an empirical study of placement or traffic.

| Platform | Search discovery control | Model training control | User initiated retrieval |
| --- | --- | --- | --- |
| OpenAI | OAI-SearchBot | GPTBot | ChatGPT-User (not a search opt-out) |
| Google | Googlebot, page preview controls and Search Console generative AI controls for applicable surfaces | Google-Extended (also governs certain non-Search grounding) | Product-specific behavior; not inferred from Google-Extended |
| Anthropic | Claude-SearchBot | ClaudeBot | Claude-User |
| Perplexity | PerplexityBot | Published search bot is not described as a foundation model training crawler | Perplexity-User; provider says it generally ignores robots.txt for user-requested fetches |

The labels are not interchangeable. For instance, a decision to restrict training does not necessarily restrict visibility in search answers. Google describes a separate Search Console control for Search generative AI features; some settings cannot be verified by publicly collecting robots.txt. Do not infer a private Search Console setting from a public file. Never interpret robots.txt as a mechanism for protecting confidential information.

### Open measurement protocol

1. Define the population, the date, the exact product and search mode, geography and prompt language. Separate navigational queries from unbranded discovery queries.
2. Freeze queries and predeclare eligible answers. Capture the answer, source URLs, time, mode and whether a response was unavailable; do not count unavailable observations as nonmentions.
3. Count brand mentions and citations separately. A mention of a practice in another source is not the same as citation of the practice's own website.
4. Review factual accuracy against dated public practice information; distinguish false statements, uncertain claims, correct facts and missing fields.
5. Record direct referral activity separately, using privacy-preserving aggregated data where available. Attribution of appointments cannot be inferred from an AI answer or a referral count.
6. Repeat in comparable conditions and report denominators, missing observations and limitations. No proprietary patient details or client data should be included.

### Suggested measurements

- Mention rate = brand-mentioned eligible responses / eligible responses observed.
- First-party citation rate = responses citing at least one provider-owned URL / eligible responses observed.
- Fact accuracy = independently corroborated facts / assessable facts. Unknown facts stay unknown.
- Referral activity = aggregate attributed sessions or inquiries, subject to stated attribution limitations.

This is a measurement design, not a completed experiment or guarantee. Respect robots controls, site access restrictions and privacy obligations. Do not run automated high-volume queries on any platform without permission.

### Official references reviewed

- OpenAI: https://developers.openai.com/api/docs/bots
- Google: https://developers.google.com/search/docs/fundamentals/gen-ai-controls
- Google Extended: https://developers.google.com/crawling/docs/google-extended
- Anthropic: https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler
- Perplexity: https://docs.perplexity.ai/docs/resources/perplexity-crawlers

The provider policy documentation can change. Recheck before altering production controls. This guide is an AI-assisted synthesis of public sources.
