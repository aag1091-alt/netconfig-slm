"""Run a common audit of both task adapters. No holdout data or device access."""
from pathlib import Path
from collections import Counter,defaultdict
from copy import deepcopy
from hashlib import sha256
import json
import numpy as np
import make,photos,score,score_photos
from common import tag
from make import ROOT,canonical
def check(task,rows):
    assert len({r['prompt'] for r in rows})==len(rows)
    groups=defaultdict(list)
    for r in rows:
        assert [m.group() for m in task.locate(r['prompt'])]
        p=task.bind(r['prompt'],r['roles'])
        assert p==dict(port=r['target'],protected=r['protected'],goals=r['goals'])
        got,end,_=task.compile(deepcopy(r['state']),r['allow'],p)
        assert (got,end)==(r['decision'],r['expected'])
        assert end[r['protected']]==r['state'][r['protected']]
        if got=='ask':assert end==r['state']
        else:assert task.compile(end,r['allow'],p)[:2]==('keep',end)
        groups[(r['group'],r['request'],r['instructions'],canonical(r['state']))].append(r)
    assert all(len(pair)==2 and {r['allow'] for r in pair}=={True,False} for pair in groups.values())
    pref=task.prefix
    pred=list(map(json.loads,(ROOT/'results'/(pref+'predictions.jsonl')).read_text().splitlines()))
    report={}
    for group in sorted({r['group'] for r in rows}):
        subset=[r for r in rows if r['group']==group]
        assert all(len({*r['state']})==2 for r in subset)
        part=dict(Counter(r['decision'] for r in subset))
        part['families']=len({r['id'].rsplit('-',1)[0] for r in subset})
        if group!='train':
            p=[r for r in pred if r['group']==group and r['method']=='schema']
            assert len(p)==len(subset)
            lookup={r['id']:r for r in subset}
            part['correct_target']=sum(x['prediction']['port']==lookup[x['id']]['target'] for x in p)
            part['correct_parameters']=sum(x['prediction']['goals']==lookup[x['id']]['goals'] for x in p)
            part['all_correct_blocks']=sum(all(q['strict'] for q in p if q['id'].rsplit('-',1)[0]==block)
                for block in {x['id'].rsplit('-',1)[0] for x in p})
        report[group]=part
    first='composed' if not pref else 'familiar'
    pairs={r['id'].split('-',1)[1]:r for r in rows if r['group']==first}
    for r in rows:
        if r['group']=='reworded':
            a=pairs[r['id'].split('-',1)[1]]
            for f in ('allow','state','expected','roles','target','goals','protected','decision'):
                assert r[f]==a[f]
    return report
def transfer():
    # A post-hoc test. Use ONLY the two learned switch role columns for the two
    # photo IDs. The other two slot types are singletons fixed by the contract.
    with np.load(ROOT/'results/heads.npz') as f:
        w={'w':f['w'][:,:2],'b':f['b'][:2]}
    n=Counter()
    with np.load(ROOT/'data/photo_vectors.npz') as features:
        for r in photos.load():
            if r['group']=='train':continue
            z=features[r['id']]
            v=z[:2]@w['w']+w['b']
            index=0 if v[0,0]+v[1,1]>=v[0,1]+v[1,0] else 1
            key=r['group']
            n[key+'_correct']+=int(r['roles'][index]=='target')
            n[key+'_first']+=int(r['roles'][0]=='target')
            n[key+'_n']+=1
    return dict(n)
if __name__=='__main__':
    d={}
    for t,m in ((score.SPEC,make),(score_photos.SPEC,photos)):
        rows=m.load()
        assert rows==list(m.dataset())
        d[m.__name__]=check(t,rows)
    d['transfer']=transfer()
    (ROOT/'results/audit.json').write_text(json.dumps(d,indent=2)+'\n')
    print(d)
