"""Print mean, range and SD over seeds. Usage: scale_summary.py results/scale_eval.json"""
import json,sys,statistics as st
d=json.load(open(sys.argv[1]))
print('sanity',d['sanity'])
for dom in ('net','photo'):
    ks=[k for k in d['seeds'] if k.startswith(dom)]
    print(f'== {dom}: {len(ks)} seeds')
    for hk in ('one','four'):
        for m,grp in [('schema','stress'),('schema','reworded'),('local','stress'),('local_expected','stress'),('schema_wrong_preview','stress')]:
            v=[d['seeds'][k][hk].get(m,{}).get(grp,0) for k in ks]
            print(f'{hk:4} {m:21} {grp:8} mean {st.mean(v):6.1f}  min {min(v):5.1f}  max {max(v):5.1f}  sd {st.pstdev(v):5.1f}')
    one=[d['seeds'][k]['one']['schema']['stress'] for k in ks]; four=[d['seeds'][k]['four']['schema']['stress'] for k in ks]
    print('four>one on',sum(f>o for o,f in zip(one,four)),'of',len(ks),'seeds; ties',sum(f==o for o,f in zip(one,four)))
    for s in range(4):
        for hk in ('one','four'):
            v=[d['seeds'][k][hk]['schema'].get(f'style{s}',0) for k in ks]; print(f'  style{s} {hk}: mean {st.mean(v):.1f} range {min(v)}-{max(v)}')
