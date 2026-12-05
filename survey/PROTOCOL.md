# Literature prevalence study: protocol

Goal: estimate how often published empirical evaluations of web rendering strategies or web caching layers show the measurement practices behind pitfalls P1–P6 of the e-Informatica manuscript.

## Search (run 2026-12-04, `search/search.py`)

OpenAlex works API, publication dates 2015-01-01 to 2026-11-30, type `article`, language `en`, ten queries (in `search/search.py`), first 100 results per query by relevance. 751 unique records (`search/records.json`).

## Screening

1. Keyword pre-filter (`search/prefiltered.json`, 376 records): topic term (render, cache, Redis, SPA, framework names) AND web term AND performance term, NOT network-level or unrelated caching (ICN, wireless, coded caching, GPU/LLM KV cache, 3D rendering).
2. Title screening (69 records, `search/title-screened.json`). Inclusion: the work evaluates a rendering strategy (CSR, SSR, SSG, ISR, streaming) or a cache layer (browser, HTTP, CDN, server/application, Redis/Memcached) of a web application or web API.
3. Abstract screening (52 records, `search/abstract-screened.json`). Exclude: no own measurement apparent, duplicate record, full text not in English.
4. Full-text eligibility (`coding/coding.csv`). Include if full text is retrievable without payment and the paper reports its own quantitative measurement of a rendering or caching intervention (with and without, or between alternatives). Exclude otherwise, with reason.

## Coding (one row per included paper, evidence quote for each code)

| Code | Question | Values |
|---|---|---|
| `endpoint` | Where is the outcome measured? | `server` (API/server response time only: Postman, JMeter, k6, ab, server timers), `browser` (page or user-visible: Lighthouse, Web Vitals, browser load/render events), `both` |
| `ux_claim` | Does the paper claim a user-experience or page-load benefit? | Y / N |
| `hit_rate` | Is a cache hit rate/ratio reported? (caching papers) | Y / N / NA |
| `work_count` | Are back-end work counts reported (database queries, origin requests, DB load)? | Y / N |
| `correctness` | Is any check reported that the intervention returns correct or fresh data (result validation, staleness/consistency test)? | Y / N |
| `cache_state` | For rendering comparisons: is the cache state during measurement stated (browser/HTTP/CDN/framework data cache on/off, cleared)? For caching papers: is the cache's location and lifetime (TTL/invalidation) stated? | Y / N |
| `cold_warm` | Are results reported separately for first (cold/miss) and repeat (warm/hit) requests or visits? | Y / N |
| `network` | Network condition of the measurement | `local` (same machine/LAN), `throttled` (emulated delay/bandwidth, e.g. Lighthouse/DevTools profiles, netem), `remote` (deployed server over a real network), `unspecified` |
| `repetitions` | Are repetitions reported (number of runs/requests per condition)? | Y / N |
| `dispersion` | Is variability reported (SD, CI, percentiles, min/max)? | Y / N |

Mapping to pitfalls: P1 → `correctness`=N; P2 → `endpoint`=server and `ux_claim`=Y; P3 → `hit_rate`=Y and `work_count`=N; P4 → `cache_state`=N; P5 → `cold_warm`=N; P6 → `network` in {local, unspecified}.

## Coding procedure and limitations

Screening and coding were carried out by an AI assistant (Anthropic Claude) working from extracted sentences and the full texts, with a supporting quotation stored for every code in `coding/coding.csv`. Absence codes (N) mean "not reported in the full text". A keyword cross-check of absence codes corrected three codes. A second verification pass (`coding/verify.py`, output in `coding/verify-pass2.txt`) searched every included full text, excluding its reference list, for evidence contradicting each code; every match was reviewed in context and 8 of the 320 codes were changed (studies 56, 171, 180, 185, 189, 245). No independent human coder was used, so inter-rater agreement is not available. Full texts are not redistributed; they can be obtained from the DOIs in `coding/coding.csv`.

## Retrieval of full texts (second attempt, 2026-12-05)

For the 11 candidates first marked not retrievable, free copies were sought through Unpaywall, Semantic Scholar, arXiv title search and the publisher's own full-text (galley) links (`search/missing-candidates.json`, `search/fetch.sh`). Two were retrieved (31, 209). The remaining nine are behind a payment wall (77), a bot challenge (172, 195, 214), a publisher block on automated download (20, 100, 261), or have no full-text link (10, 186); bot challenges and access controls were not circumvented.

## Retrieval of full texts (third attempt, 2026-12-05)

A headed Chrome session, in which the author passed site checks, retrieved 10, 20, 100 and 195 (`search/fetch.mjs`; downloads were matched to papers by title before use). The author downloaded 172, 214 and 261 manually. A misdirected download saved under 186 was a different article and was discarded. Still not retrieved: 77 (paywalled) and 186 (no full-text link). Final counts: 50 of 52 full texts assessed, 32 included, 18 excluded.

## Author audit (2026-12-05)

After the second verification pass, the author checked every code in `coding/coding.csv` against its supporting quotation. No second independent coder was used, so inter-rater agreement is not available.
