import re,json,sys,glob,os
S={r['pre_idx']:r for r in json.load(open('search/abstract-screened.json'))}
pat=re.compile(r'throttl|3G|4G|netem|network condition|localhost|local machine|local environment|locally|LAN\b|RTT|round[- ]trip|deploy|vercel|aws|azure|vps|hosting|lighthouse|FCP|LCP|TTFB|first contentful|largest contentful|time to first byte|response time|postman|jmeter|k6\b|apache bench|\bab\b|wrk|load test|page load|load time|hit rate|hit ratio|cache miss|cache hit|consisten|stale|correct|invalidat|validat|cold|warm|first visit|first load|repeat|subsequent|ttl|expir|runs?\b|repeated|iterations|times each|averag|mean|median|standard deviation|std|confidence|percentile|p95|p99|database quer|db load|queries|incognito|clear(ed)? (the )?cache|disable cache|browser cache',re.I)
ids=[int(a) for a in sys.argv[1:]]
for i in ids:
    t=open(f'fulltext/{i}.txt').read()
    t=re.sub(r'\s+',' ',t)
    sents=re.split(r'(?<=[.!?])\s+(?=[A-Z])',t)
    hits=[];seen=set()
    for s in sents:
        if pat.search(s) and 25<len(s)<400:
            k=s[:60]
            if k in seen: continue
            seen.add(k); hits.append(s.strip())
    nums=len(re.findall(r"\d+(?:\.\d+)?\s?(?:ms|s\b|sec|seconds|%)",t)); print(f"\n##### NUMS={nums} [{i}] {S[i]['title'][:100]} ({S[i]['year']}; {S[i]['venue']}) words={len(t.split())} hits={len(hits)}")
    for s in hits[:28]: print("-",s[:230])
