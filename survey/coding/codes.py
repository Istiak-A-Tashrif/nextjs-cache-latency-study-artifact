# One entry per full-text-assessed paper. EX = excluded with reason; otherwise codes per PROTOCOL.md.
# Fields: intervention, endpoint, ux_claim, hit_rate, work_count, correctness, cache_state, cold_warm, network, repetitions, dispersion, evidence
C = {}
def ex(i, reason): C[i] = {'include': False, 'exclude_reason': reason}
def inc(i, **k): k['include'] = True; C[i] = k
ex(0, 'no own measurement (narrative review)')
ex(2, 'no own measurement procedure; reported figures are second-hand case summaries')
ex(3, 'no own measurement (synthesis of prior studies)')
ex(6, 'no own quantitative results (production narrative without reported measurements)')
ex(7, 'no own measurement (descriptive)')
ex(8, 'no own quantitative results')
ex(13, 'no measurement procedure described; results given as qualitative before/after ratings')
ex(25, 'no quantitative results reported despite empirical framing')
inc(16, intervention='rendering', endpoint='browser', ux_claim='Y', hit_rate='NA', work_count='N', correctness='N', cache_state='N', cold_warm='N', network='remote', repetitions='N', dispersion='N',
    evidence='Sites deployed to Netlify, measured with WebPageTest, GTMetrix, PageSpeed Insights; single values per metric; no test location/profile, cache state or run count stated.')
inc(17, intervention='rendering', endpoint='browser', ux_claim='Y', hit_rate='NA', work_count='N', correctness='N', cache_state='N', cold_warm='N', network='throttled', repetitions='N', dispersion='N',
    evidence='"The page loading time test was performed using 2.5 Mbps internet speed and 300 ms latency"; DevTools network panel; no run count or cache state.')
inc(34, intervention='rendering', endpoint='browser', ux_claim='Y', hit_rate='NA', work_count='N', correctness='N', cache_state='N', cold_warm='N', network='remote', repetitions='Y', dispersion='Y',
    evidence='Vercel deployment, Lighthouse CLI over Wi-Fi; "100 iterations"; mean, median, std, q75, p95 reported; throttling profile and cache state not stated.')
inc(56, intervention='rendering', endpoint='both', ux_claim='Y', hit_rate='NA', work_count='N', correctness='N', cache_state='N', cold_warm='N', network='local', repetitions='Y', dispersion='Y',
    evidence='Single Windows 10 computer, frontends on ports 4200/3000, Lighthouse CLI Desktop profile and k6; "five repetitions per condition"; mean, SD, p95; AB/BA order "reduced the possibility that warm-up, cache ... effects" bias, cache state not stated.')
inc(62, intervention='rendering', endpoint='browser', ux_claim='Y', hit_rate='NA', work_count='N', correctness='N', cache_state='Y', cold_warm='N', network='unspecified', repetitions='Y', dispersion='Y',
    evidence='"caching of data in the browser was disabled for each of the conducted tests"; app loaded 50 times; mean +/- reported; only the test machine is described, no server location or network profile.')
inc(66, intervention='rendering', endpoint='both', ux_claim='Y', hit_rate='NA', work_count='N', correctness='N', cache_state='Y', cold_warm='Y', network='throttled', repetitions='Y', dispersion='Y',
    evidence='Netlify deployment; Lighthouse CLI, PageSpeed Insights, JMeter; "mobile emulation, Slow 4G network throttling, and repeat-visit browser caching conditions"; Kruskal-Wallis tests.')
ex(67, 'no quantitative results reported')
inc(76, intervention='rendering', endpoint='browser', ux_claim='Y', hit_rate='NA', work_count='N', correctness='N', cache_state='N', cold_warm='N', network='unspecified', repetitions='Y', dispersion='N',
    evidence='Chrome built-in Lighthouse; "Testing will be run 5 times and the result will be average"; no network, deployment or cache state stated.')
ex(80, 'single configuration (CSR only); no rendering or caching comparison')
inc(108, intervention='rendering', endpoint='browser', ux_claim='Y', hit_rate='NA', work_count='N', correctness='N', cache_state='N', cold_warm='N', network='remote', repetitions='N', dispersion='N',
    evidence='JAMstack (static, CDN) vs monolithic PHP on InfinityFree hosting; GTmetrix, Lighthouse, DevTools; single values; no run count or cache state.')
inc(116, intervention='rendering', endpoint='browser', ux_claim='Y', hit_rate='NA', work_count='N', correctness='N', cache_state='N', cold_warm='N', network='unspecified', repetitions='N', dispersion='N',
    evidence='"the tests were performed under the same conditions: the same browser, network connection and the same local test machine"; Lighthouse/PageSpeed scores; hosting and network not specified.')
inc(171, intervention='caching', endpoint='server', ux_claim='N', hit_rate='N', work_count='Y', correctness='N', cache_state='Y', cold_warm='N', network='unspecified', repetitions='Y', dispersion='Y',
    evidence='AWS EC2 t3.medium; TTL 60 s; "only response times ... after the cache has warmed up ... were taken into account"; three repetitions; mean, median, p95; DB-side CPU/RAM.')
inc(173, intervention='caching', endpoint='both', ux_claim='Y', hit_rate='Y', work_count='N', correctness='N', cache_state='Y', cold_warm='N', network='remote', repetitions='N', dispersion='N',
    evidence='AWS deployment; "cache hit rate for Redis was recorded at 90%"; "average response time ... decreased by 65%"; "significantly reducing latency and improving user experience"; no run count.')
inc(174, intervention='caching', endpoint='server', ux_claim='N', hit_rate='N', work_count='N', correctness='N', cache_state='Y', cold_warm='N', network='unspecified', repetitions='Y', dispersion='Y',
    evidence='"query for data sampling was run 10 times"; MIN, MAX, AVG; TTL via RedisTemplate expire; consistency discussed but not tested; first (miss) run not reported separately.')
inc(177, intervention='caching', endpoint='server', ux_claim='N', hit_rate='N', work_count='N', correctness='N', cache_state='Y', cold_warm='Y', network='unspecified', repetitions='Y', dispersion='Y',
    evidence='Postman, "caching disabled, caching enabled (with a cold cache), and enabled (warm)"; five observations each listed; states no measurement of database query counts.')
inc(179, intervention='caching', endpoint='server', ux_claim='N', hit_rate='N', work_count='N', correctness='N', cache_state='Y', cold_warm='Y', network='local', repetitions='N', dispersion='Y',
    evidence='"Seluruh komponen sistem dijalankan pada lingkungan lokal (localhost)"; k6 up to 100 VUs; no Redis, cold cache, warm cache; AVG and p95; TTL five minutes.')
inc(180, intervention='caching', endpoint='server', ux_claim='N', hit_rate='N', work_count='N', correctness='N', cache_state='N', cold_warm='Y', network='throttled', repetitions='N', dispersion='N',
    evidence='redis-benchmark and SQL scripts on localhost vs a local WireGuard VPN adding ~10.5 ms RTT; hit vs miss scenarios modelled; no TTL or run count stated.')
ex(183, 'benchmarks cache-cluster configurations, not the effect of a cache layer on a web application')
inc(185, intervention='caching', endpoint='both', ux_claim='Y', hit_rate='Y', work_count='Y', correctness='Y', cache_state='Y', cold_warm='Y', network='unspecified', repetitions='N', dispersion='N',
    evidence='DevTools, Postman and k6; "average latency, origin load reduction, bandwidth usage, cache hit ratio, and freshness after version updates across cold, warm" and update scenarios; "Consistency verification for update scenarios".')
inc(189, intervention='caching', endpoint='server', ux_claim='N', hit_rate='N', work_count='N', correctness='N', cache_state='Y', cold_warm='N', network='unspecified', repetitions='N', dispersion='N',
    evidence='Apache JMeter before/after Redis; keys "users_page_1, orders_page_1 ... cached for one hour"; single before/after values.')
inc(196, intervention='caching', endpoint='server', ux_claim='N', hit_rate='N', work_count='N', correctness='N', cache_state='N', cold_warm='Y', network='local', repetitions='Y', dispersion='Y',
    evidence='"controlled local environment to eliminate external network variations"; cold (DB) vs warm (Redis) latency; "20 observations"; jitter reported; no TTL.')
ex(229, 'no own measurement (cites prior figures)')
inc(234, intervention='caching', endpoint='server', ux_claim='N', hit_rate='Y', work_count='Y', correctness='N', cache_state='N', cold_warm='Y', network='unspecified', repetitions='Y', dispersion='Y',
    evidence='Postman timings; "cache hit rate, and database access reduction"; cold-start (miss) and warm (hit) reported, "first cache access (initialization) was excluded from average"; raw per-request times listed.')
inc(235, intervention='caching', endpoint='browser', ux_claim='Y', hit_rate='N', work_count='N', correctness='N', cache_state='N', cold_warm='N', network='throttled', repetitions='Y', dispersion='N',
    evidence='Lighthouse and WebPageTest "under matched, throttled network conditions" ("4G" profile); 400 audit runs averaged; caching bundled with compression, CDN, minification; outlier rule but no dispersion reported.')
ex(241, 'no own measurement procedure described; reported improvements cite prior work or are unspecified')
inc(245, intervention='caching', endpoint='server', ux_claim='N', hit_rate='Y', work_count='Y', correctness='N', cache_state='Y', cold_warm='N', network='unspecified', repetitions='N', dispersion='N',
    evidence='USENIX ATC 2017; miss rates vs LRU/LFU on traces and production apps, end-to-end throughput; miss cost per cost class (backend latency/load); expiration-aware priorities; no staleness test.')
inc(262, intervention='caching', endpoint='browser', ux_claim='Y', hit_rate='Y', work_count='Y', correctness='N', cache_state='N', cold_warm='N', network='unspecified', repetitions='N', dispersion='N',
    evidence='Lighthouse/Web Vitals; "cache hit rate to 78% and reduced network requests to 39% of the baseline"; single values; no TTL, run count or network.')
inc(273, intervention='caching', endpoint='server', ux_claim='Y', hit_rate='N', work_count='N', correctness='N', cache_state='N', cold_warm='N', network='local', repetitions='N', dispersion='N',
    evidence='"Web performance evaluation was carried out in a campus internal network using Apache JMeter"; CDN/Varnish; "improve user experience"; single values per load level.')
inc(283, intervention='caching', endpoint='server', ux_claim='N', hit_rate='N', work_count='N', correctness='N', cache_state='N', cold_warm='N', network='unspecified', repetitions='N', dispersion='N',
    evidence='Average request-response time with and without web caching (Fig. 6) by number of clients; no tool, network, TTL or run count stated.')
inc(302, intervention='caching', endpoint='both', ux_claim='N', hit_rate='N', work_count='N', correctness='Y', cache_state='Y', cold_warm='N', network='remote', repetitions='Y', dispersion='Y',
    evidence='Production WordPress, Cloudflare edge HTML caching; Sydney vs Amsterdam TTFB (five values, ranges) and GTmetrix LCP; edge TTL 300 s; negative cache-eligibility tests after "incorrect logged-out responses"; "CDN cache warmth ... not systematically controlled".')
ex(364, 'no measurement procedure or data reported beyond summary percentages')
inc(365, intervention='caching', endpoint='server', ux_claim='N', hit_rate='Y', work_count='Y', correctness='N', cache_state='Y', cold_warm='N', network='unspecified', repetitions='Y', dispersion='Y',
    evidence='k6 plus telemetry; "response time, throughput, cache hit ratio, database query count"; 300,000-ms TTL, "hot-set prewarming before measured traffic"; 5,000 iterations; SD and CV; no replicated runs.')
ex(297, 'trace-driven simulation of cache policies; no measurement of a web application')
NOT_RETRIEVED = {10: 'no open full text', 20: 'publisher PDF not retrievable automatically', 31: 'PDF link returned HTML', 77: 'not open access', 100: 'publisher blocks automated download', 172: 'PDF link returned HTML',
                 186: 'no open full text', 195: 'publisher blocks automated download', 209: 'PDF link returned HTML', 214: 'PDF link returned HTML', 261: 'PDF link returned HTML'}
# Corrections after automated cross-check of absence codes (see analyze output)
C[185].update(repetitions='Y', dispersion='Y'); C[185]['evidence'] += ' "For every strategy tests were executed 15 times"; 95th and 90th percentile latencies.'
C[245].update(repetitions='Y'); C[245]['evidence'] += ' "Each configuration was executed 10 times".'
# Added 2026-12-05 after a second retrieval attempt (OJS galley link; IJSREM full-text link)
NOT_RETRIEVED.pop(31); NOT_RETRIEVED.pop(209)
NOT_RETRIEVED.update({172: 'publisher site behind a bot challenge', 195: 'publisher and repository behind a bot challenge', 214: 'publisher site behind a bot challenge', 186: 'no full-text link on publisher page', 100: 'publisher blocks automated download'})
ex(31, 'compares frameworks under one rendering strategy (SSR); no rendering or caching alternative')
inc(209, intervention='caching', endpoint='browser', ux_claim='Y', hit_rate='N', work_count='Y', correctness='N', cache_state='Y', cold_warm='Y', network='unspecified', repetitions='N', dispersion='N',
    evidence='Chrome DevTools and Lighthouse; "LCP, FCP, CLS, Network Requests, Server Hits"; localStorage with timestamp and TTL; "near-instant page loads on revisits" vs first load; freshness mechanism described, not tested.')
# Retrieved 2026-12-05 with a headed browser (author passed site checks)
NOT_RETRIEVED.pop(20)
inc(20, intervention='rendering', endpoint='both', ux_claim='Y', hit_rate='NA', work_count='N', correctness='N', cache_state='N', cold_warm='N', network='throttled', repetitions='Y', dispersion='Y',
    evidence='IEEE Access 2025; baseline vs optimized Next.js (SSR/ISR, multilevel caching, edge) on Vercel; Lighthouse CI, WebPageTest, k6/Artillery; "30 controlled measurements ... 4G throttling", "80 +/-10 ms round-trip"; means +/- SD; cache state during runs not stated.')
NOT_RETRIEVED.pop(100)
inc(100, intervention='rendering', endpoint='server', ux_claim='N', hit_rate='NA', work_count='N', correctness='Y', cache_state='N', cold_warm='N', network='unspecified', repetitions='Y', dispersion='N',
    evidence='MDPI Software 2025; progressive vs blocking server-side rendering in Java template engines; JMeter/Apache Bench throughput after "1000-request warm up"; "Each test was executed five times"; "tests to ensure the correctness of implementations and to validate the HTML output"; single server host, client path not stated.')
NOT_RETRIEVED.pop(195)
ex(195, 'trace-driven simulation of cache policies; no measurement of a web application')
NOT_RETRIEVED.pop(10)
inc(10, intervention='rendering', endpoint='browser', ux_claim='Y', hit_rate='NA', work_count='N', correctness='N', cache_state='N', cold_warm='N', network='throttled', repetitions='Y', dispersion='N',
    evidence='React CRA (CSR) vs Next.js SSR; Lighthouse "run 5 times per page", WebPageTest; DevTools throttling "Fast 3G", "Slow 4G ... 70ms latency", broadband; single mean values; CDN caching of SSR reported but cache state for the main comparison not stated.')
NOT_RETRIEVED.update({77: 'paywalled; not obtained in a headed-browser attempt', 172: 'not obtained in a headed-browser attempt (site check)', 214: 'not obtained in a headed-browser attempt (site check)',
                      261: 'not obtained in a headed-browser attempt', 186: 'publisher page links only other articles; no full text found'})
# Retrieved manually by the author (browser downloads), 2026-12-05
for _i in (172, 214, 261): NOT_RETRIEVED.pop(_i)
inc(172, intervention='caching', endpoint='server', ux_claim='Y', hit_rate='Y', work_count='N', correctness='N', cache_state='N', cold_warm='N', network='unspecified', repetitions='N', dispersion='N',
    evidence='Redis for a cloud payment gateway; Table 1 response time, "Cache Hit Rate", throughput without/with Redis; "enhances user satisfaction"; no tool, environment or run count described.')
ex(214, 'trace-driven simulation of cache policies (IRcache datasets); no measurement of a web application')
inc(261, intervention='caching', endpoint='server', ux_claim='N', hit_rate='N', work_count='N', correctness='N', cache_state='N', cold_warm='N', network='local', repetitions='N', dispersion='N',
    evidence='Varnish Cache vs HAProxy for Moodle on separate VMs "in a controlled virtualized environment"; Apache JMeter 50-250 users; latency, throughput, server response time; no run count or cache TTL stated.')
# Second-pass verification corrections (coding/verify.py, coding/verify-pass2.txt), 2026-12-05
C[56].update(cache_state='Y');  C[56]['evidence'] += ' Pass 2: states response cache headers (Angular ETag, no Cache-Control; next start "private, no-cache, no-store") and that no application caching was configured.'
C[171].update(network='local'); C[171]['evidence'] += ' Pass 2: "All scenarios were run on a single server".'
C[180].update(repetitions='Y'); C[180]['evidence'] += ' Pass 2: "Each set of queries was executed 100 times".'
C[185].update(network='local'); C[185]['evidence'] += ' Pass 2: "All experiments were executed on the same machine" (data source in Azure).'
C[189].update(hit_rate='Y', dispersion='Y'); C[189]['evidence'] += ' Pass 2: "measured cache hit ratio reached 87%"; mean, min and max response times.'
C[245].update(dispersion='Y');  C[245]['evidence'] += ' Pass 2: throughput reported with +/- values.'
