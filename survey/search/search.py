"""Reproducible OpenAlex search for empirical web caching / rendering performance evaluations."""
import json, urllib.request, urllib.parse, time, sys
QUERIES = [
 '"server-side rendering" performance',
 '"client-side rendering" performance',
 '"server side rendering" "client side rendering"',
 'Next.js performance evaluation',
 'Redis cache web application response time',
 'web application caching performance evaluation',
 'browser cache web performance measurement',
 'React rendering performance comparison',
 'single page application performance evaluation',
 'database query caching web API latency',
]
FILTER = 'from_publication_date:2015-01-01,to_publication_date:2026-11-30,type:article,language:en'
out = {}
for q in QUERIES:
    for page in (1, 2):
        url = 'https://api.openalex.org/works?' + urllib.parse.urlencode({
            'search': q, 'filter': FILTER, 'per-page': 50, 'page': page,
            'select': 'id,doi,title,publication_year,type,primary_location,open_access,best_oa_location,abstract_inverted_index,cited_by_count',
            })
        with urllib.request.urlopen(url, timeout=60) as r:
            data = json.load(r)
        for w in data['results']:
            w.setdefault('queries', [])
            if w['id'] in out: out[w['id']]['queries'].append(q)
            else: w['queries'] = [q]; out[w['id']] = w
        time.sleep(0.3)
    print(q, len(out), file=sys.stderr)
def abstract(inv):
    if not inv: return ''
    pos = {p: w for w, ps in inv.items() for p in ps}
    return ' '.join(pos[i] for i in sorted(pos))
rows = []
for w in out.values():
    loc = w.get('primary_location') or {}
    src = (loc.get('source') or {}).get('display_name')
    oa = w.get('best_oa_location') or {}
    rows.append({'id': w['id'], 'doi': w.get('doi'), 'title': w.get('title'), 'year': w.get('publication_year'),
                 'type': w.get('type'), 'venue': src, 'is_oa': (w.get('open_access') or {}).get('is_oa'),
                 'pdf': oa.get('pdf_url'), 'landing': oa.get('landing_page_url'), 'cited_by': w.get('cited_by_count'),
                 'queries': w['queries'], 'abstract': abstract(w.get('abstract_inverted_index'))})
json.dump(rows, open('search/records.json', 'w'), indent=1)
print('records', len(rows), file=sys.stderr)
