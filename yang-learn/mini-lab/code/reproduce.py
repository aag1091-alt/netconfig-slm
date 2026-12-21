"""Recompute results from frozen features without any models, network or accelerator."""
import json,sys,hashlib
from pathlib import Path
from collections import Counter
import numpy as np
from make import ROOT,canonical
import photos,make,score,score_photos,stress,variety
from verify import check,transfer
from common import fit,replay,summary
def saved(subdir,name):
    with np.load(ROOT/subdir/name,allow_pickle=False) as f:return {k:f[k] for k in f}
def report():
    out={}
    for mod,code,task in [(make,'net',score.SPEC),(photos,'photo',score_photos.SPEC)]:
        rows=mod.load()
        assert rows==list(mod.dataset())
        assert check(task,rows)==json.loads((ROOT/'results/audit.json').read_text())[mod.__name__]
        base=saved('data',task.prefix+'vectors.npz')
        later=saved('data',code+'_stress_vectors.npz')
        extra=stress.render(mod)
        assert extra==list(map(json.loads,(ROOT/'data'/(code+'_stress.jsonl')).read_text().splitlines()))
        dev=[r for r in rows if r['group']!='train']
        for recipe in ('single','varied'):
            key=task.prefix if recipe=='single' else code+'_varied_'
            train=[r for r in rows if r['group']=='train'] if recipe=='single' else variety.varied(mod)
            if recipe=='varied':
                assert train==list(map(json.loads,(ROOT/'data'/(key.rstrip('_')+'.jsonl')).read_text().splitlines()))
            assert {r['prompt'] for r in train}.isdisjoint(r['prompt'] for r in dev+extra)
            w=fit(task,train,base if recipe=='single' else saved('data',key+'vectors.npz'))
            frozen=saved('results',key+'heads.npz')
            for k,v in w.items():
                if k=='vocab':assert list(v)==list(frozen[k])
                else:np.testing.assert_allclose(v,frozen[k],atol=1e-8,rtol=1e-8)
            for subset,vec,pref in ((dev,base,key),(extra,later,code+'_stress_'+recipe+'_')):
                preds=list(replay(task,subset,vec,w))
                old=json.loads((ROOT/'results'/(pref+'scores.json')).read_text())
                assert summary(preds)==old,pref
                tab={}
                for method in ('schema','local','raw'):
                    pp=[p for p in preds if p['method']==method]
                    tab[method]={k:sum(p[k] for p in pp) for k in ('strict','decision_state','wrong_protected','wrong_preview','forbidden_effect')}
                    tab[method]['n']=len(pp)
                    tab[method]['per_group']={g:sum(int(p['strict']) for p in pp if p['group']==g) for g in sorted({p['group'] for p in pp})}
                out[pref+'scores']=tab
                z=tab['schema']
                print(pref or 'net_single',z['strict'],z['n'],z['wrong_preview'],z['wrong_protected'],z['forbidden_effect'],tab['local']['strict'],tab['raw']['strict'],list(z['per_group'].values()))
    assert transfer()==json.loads((ROOT/'results/audit.json').read_text())['transfer']
    return out
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Do not use -O. Assertions are part of the checks.')
    v=report()
    ref=ROOT/'results/aggregate.json'
    if ref.exists():assert v==json.loads(ref.read_text())
    else:ref.write_text(json.dumps(v,indent=2,sort_keys=True)+'\n')
