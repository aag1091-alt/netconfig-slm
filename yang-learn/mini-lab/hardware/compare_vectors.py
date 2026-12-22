"""Compare re-extracted vectors with the frozen ones, then replay saved heads and refit on them."""
import sys,json,numpy as np
from pathlib import Path
ROOT=Path(sys.argv[1]); sys.path.insert(0,str(ROOT/'code'))
import make,photos,variety,stress,score,score_photos,common
def L(p):
    with np.load(p) as f: return {k:f[k] for k in f}
pairs=[('vectors.npz','jet_vectors.npz'),('photo_vectors.npz','jet_photo_vectors.npz'),('net_varied_vectors.npz','jet_net_varied_vectors.npz'),
       ('photo_varied_vectors.npz','jet_photo_varied_vectors.npz'),('net_stress_vectors.npz','jet_net_stress_vectors.npz'),('photo_stress_vectors.npz','jet_photo_stress_vectors.npz')]
out={'vectors':{}}
for a,b in pairs:
    A,B=L(ROOT/'data'/a),L(ROOT/'data'/b); assert set(A)==set(B)
    d=max(float(np.abs(A[k]-B[k]).max()) for k in A); cos=min(float((A[k]*B[k]).sum(1).min()) for k in A)
    out['vectors'][a]=dict(max_abs_diff=d,min_cosine=cos); print(a,'max|diff|=%.2e min cos=%.6f'%(d,cos))
res={}
for dom,mod,task,base,jb in [('net',make,score.SPEC,'vectors.npz','jet_vectors.npz'),('photo',photos,score_photos.SPEC,'photo_vectors.npz','jet_photo_vectors.npz')]:
    rows=mod.load(); dev=[r for r in rows if r['group']!='train']; extra=stress.render(mod)
    for recipe in ('single','varied'):
        key=task.prefix if recipe=='single' else dom+'_varied_'
        train=[r for r in rows if r['group']=='train'] if recipe=='single' else variety.varied(mod)
        trainvec=L(ROOT/'data'/('jet_'+(base if recipe=='single' else key+'vectors.npz')))
        for mode in ('saved_heads','refit'):
            w=L(ROOT/'results'/(key+'heads.npz')) if mode=='saved_heads' else common.fit(task,train,trainvec)
            for subset,vec,tag in ((dev,L(ROOT/'data'/jb),'dev'),(extra,L(ROOT/'data'/('jet_'+dom+'_stress_vectors.npz')),'stress')):
                pp=[p for p in common.replay(task,subset,vec,w) if p['method']=='schema']
                g={}
                for p in pp: g[p['group']]=g.get(p['group'],0)+int(p['strict'])
                res[f'{dom}_{recipe}_{mode}_{tag}']=dict(strict=sum(g.values()),n=len(pp),per_group=g)
                print(dom,recipe,mode,tag,sum(g.values()),'/',len(pp),g)
out['scores']=res
(ROOT/'results'/'jetson_replication.json').write_text(json.dumps(out,indent=2)+'\n')
