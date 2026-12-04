import json,csv,sys
sys.path.insert(0,'coding'); from codes import C, NOT_RETRIEVED
S={r['pre_idx']:r for r in json.load(open('search/abstract-screened.json'))}
fields=['pre_idx','title','year','venue','doi','include','exclude_reason','intervention','endpoint','ux_claim','hit_rate','work_count','correctness','cache_state','cold_warm','network','repetitions','dispersion','evidence']
rows=[]
for i,r in S.items():
    base={'pre_idx':i,'title':r['title'],'year':r['year'],'venue':r['venue'],'doi':r['doi']}
    if i in C: base.update(C[i])
    elif i in NOT_RETRIEVED: base.update(include=False, exclude_reason='full text not retrieved: '+NOT_RETRIEVED[i])
    else: base.update(include=False, exclude_reason='UNCODED')
    rows.append(base)
with open('coding/coding.csv','w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=fields); w.writeheader(); [w.writerow({k:r.get(k,'') for k in fields}) for r in sorted(rows,key=lambda r:r['pre_idx'])]
inc=[r for r in rows if r['include']]
print('abstract-screened',len(rows),'| not retrieved',sum('not retrieved' in str(r.get('exclude_reason')) for r in rows),
      '| full text assessed',sum(r['pre_idx'] in C for r in rows),'| excluded at full text',sum((r['pre_idx'] in C) and not r['include'] for r in rows),'| included',len(inc),
      '| uncoded',sum(r.get('exclude_reason')=='UNCODED' for r in rows))
def share(sub,cond,label):
    n=len(sub); k=sum(cond(r) for r in sub); print(f'  {label}: {k}/{n} ({100*k/n:.0f}%)' if n else f'  {label}: 0/0'); return k,n
res={}
for name,sub in [('all',inc),('rendering',[r for r in inc if r['intervention']=='rendering']),('caching',[r for r in inc if r['intervention']=='caching'])]:
    print(name,len(sub))
    res[name]={
     'P1_no_correctness':share(sub,lambda r:r['correctness']=='N','P1 no correctness/freshness check'),
     'P2_server_only':share(sub,lambda r:r['endpoint']=='server','P2a server-side endpoint only'),
     'P2_server_only_uxclaim':share(sub,lambda r:r['endpoint']=='server' and r['ux_claim']=='Y','P2b server-only AND user-experience claim'),
     'P4_cache_state_unstated':share(sub,lambda r:r['cache_state']=='N','P4 cache state/location not stated'),
     'P5_no_cold_warm':share(sub,lambda r:r['cold_warm']=='N','P5 no first/repeat separation'),
     'P6_local_or_unspecified':share(sub,lambda r:r['network'] in ('local','unspecified'),'P6 local or unspecified network'),
     'P6_local':share(sub,lambda r:r['network']=='local','   local'),
     'P6_unspecified':share(sub,lambda r:r['network']=='unspecified','   unspecified'),
     'P6_throttled':share(sub,lambda r:r['network']=='throttled','   throttled'),
     'P6_remote':share(sub,lambda r:r['network']=='remote','   remote'),
     'no_repetitions':share(sub,lambda r:r['repetitions']=='N','no repetitions reported'),
     'no_dispersion':share(sub,lambda r:r['dispersion']=='N','no dispersion reported'),
     'none_of_P1_P4_P5_P6_avoided':share(sub,lambda r:r['correctness']=='N' and r['cold_warm']=='N' and r['network'] in ('local','unspecified','remote'),'no correctness check, no cold/warm split, no controlled delay'),
    }
cach=[r for r in inc if r['intervention']=='caching']
print('caching-only P3')
res['caching']['P3_hit_rate']=share(cach,lambda r:r['hit_rate']=='Y','hit rate reported')
res['caching']['P3_hit_no_work']=share(cach,lambda r:r['hit_rate']=='Y' and r['work_count']=='N','hit rate reported without work counts')
res['caching']['P3_no_work']=share(cach,lambda r:r['work_count']=='N','no back-end work counts')
json.dump(res,open('coding/summary.json','w'),indent=1)
