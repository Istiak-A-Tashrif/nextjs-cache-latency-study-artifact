"""Second-pass verification: for every included study and every code, search the full text for
evidence that would contradict the code, and print the context for manual review."""
import csv,re
P={
 'correctness_N': r'stale|fresh(ness)?\b|consisten\w*|validat\w*|verif\w*|correct(ness|ly)?\b|identical (output|result|data)|integrity',
 'cold_warm_N':   r'\bcold\b|\bwarm|first (visit|load|request|view|access)|repeat(ed)? (visit|view|request|load)|subsequent (visit|load|request)|cache miss|initial load',
 'cache_state_N': r'disabl\w* (the )?cache|clear\w* (the )?cache|incognito|cache[- ]control|\bTTL\b|time[- ]to[- ]live|max-age|expir\w*|revalidat\w*|no-store|hard reload|empty cache|cache (was|is) (enabled|disabled|cleared|flushed)',
 'network_unspecified': r'localhost|local (machine|network|environment|server)|same (machine|host|computer)|LAN\b|throttl\w*|3G|4G|5G|latency of \d+|RTT|netem|deployed (on|to)|vercel|netlify|aws|azure|heroku|vps|cloud server|region',
 'hit_rate_N':    r'hit (rate|ratio)|cache hits?\b|miss (rate|ratio)',
 'work_count_N':  r'(number of|count of) (database )?(queries|requests)|database (queries|load|calls|access)|db (queries|load)|origin (load|requests)|server hits|network requests',
 'repetitions_N': r'\b(\d+|three|five|ten|twenty|fifty|hundred)\s+(times|runs|iterations|repetitions|trials|samples|observations)\b|repeated',
 'dispersion_N':  r'standard deviation|\bSD\b|\bstd\b|percentile|\bp9[059]\b|confidence interval|\bmin(imum)?\b.{0,20}\bmax(imum)?\b|±|variance|coefficient of variation',
}
R=[r for r in csv.DictReader(open('coding/coding.csv')) if r['include']=='True']
for r in R:
    t=re.sub(r'\s+',' ',open(f"fulltext/{r['pre_idx']}.txt").read())
    t=re.split(r'\bREFERENCES\b|\bReferences\b|\bBibliography\b',t)[0]  # ignore reference list
    for key,pat in P.items():
        field,val=key.rsplit('_',1)
        if field=='network': field='network'
        if r[field].lower()!=val.lower(): continue
        hits=[t[max(0,m.start()-90):m.end()+70] for m in re.finditer(pat,t,re.I)][:4]
        if hits:
            print(f"\n[{r['pre_idx']}] {field}={r[field]}")
            for h in hits: print('   …',h)
