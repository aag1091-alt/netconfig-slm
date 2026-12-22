"""Item 5: evaluate frozen heads on 10x more generated scenes (10 fresh seeds per domain).
Each seed reproduces the original diagnostic design exactly (same block count, same group names),
only the sampled ports/VLANs/IDs/values change. Vectors come from a warm llama-server
(pooling none, L2-normalized client-side, like llama-embedding)."""
import sys,json,urllib.request,time,itertools
import numpy as np
from pathlib import Path
from collections import defaultdict
from itertools import permutations
ROOT=Path(sys.argv[1]); URL=sys.argv[2]; TOK=sys.argv[3]; OUT=Path(sys.argv[4]); NSEEDS=int(sys.argv[5]) if len(sys.argv)>5 else 10
sys.path.insert(0,str(ROOT/'code'))
import make,photos,stress,score,score_photos,common
from tokenizers import Tokenizer
tok=Tokenizer.from_file(TOK)
def L(p):
    with np.load(p) as f: return {k:f[k] for k in f}
def embed(prompt,locator):
    enc=tok.encode(prompt,add_special_tokens=False)
    body=json.dumps({'content':prompt,'cache_prompt':False}).encode()
    with urllib.request.urlopen(urllib.request.Request(URL+'/embedding',data=body,headers={'Content-Type':'application/json'})) as r:
        z=np.array(json.loads(r.read())[0]['embedding'],dtype=np.float32)
    z/=np.linalg.norm(z,axis=1,keepdims=True); assert z.shape==(len(enc.ids),576)
    ix=[next(k for k,(a,b) in enumerate(enc.offsets) if a<m.end()<=b) for m in locator(prompt)]
    return z[ix+[len(enc.ids)-1]]
def render(rows,mod):
    sets=stress.NET if mod is make else stress.PHOTO; out=[]
    for r in rows:
        vals=[m.group() for m in mod.spans(r['prompt'])]
        for i,fmt in enumerate(sets):
            parts=[fmt[k if k not in ('disable','enable') else 'admin'].format(v) for k,v in zip(r['roles'],vals)]
            s=r['prompt'].split(' Request: ')[0]+' Request: '+' '.join(parts[:2])+' Instructions: '+' '.join(parts[2:])
            assert [m.group() for m in mod.spans(s)]==vals
            out.append({**r,'id':f'style{i}-'+r['id'],'group':f'style{i}','prompt':s})
    return out
def gen(mod,seed):
    if mod is make:
        a=list(make.blocks('composed','both',4,seed)); b=list(make.blocks('reworded','both',4,seed)); base=a
    else:
        a=list(photos.generate('familiar',4,seed)); b=list(photos.generate('reworded',4,seed)); base=a
    rows=a+b+render(base,mod)
    for r in rows: r['id']=f's{seed}-'+r['id']
    return rows
def expected_local(task,r,w):
    ms=task.locate(r['prompt']); rws=[common.context(task,r['prompt'],m) for m in ms]
    X=np.array([[int(k in row) for k in w['vocab']] for row in rws])/2; S=X@w['a']+w['d']; per=[]
    for kind,labels in task.constraints.items():
        ix=[i for i,m in enumerate(ms) if task.kind(m.group())==kind]
        if not ix: continue
        sc={p:round(sum(S[i,task.roles.index(k)] for i,k in zip(ix,p)),9) for p in permutations(labels)}
        b=max(sc.values()); per.append([(ix,p) for p,v in sc.items() if v==b])
    vals=[]
    for combo in itertools.product(*per):
        tags=[None]*len(ms)
        for ix,p in combo:
            for i,k in zip(ix,p): tags[i]=k
        try:
            pred=task.bind(r['prompt'],tags); d,after,_=task.compile(r['state'],r['allow'],pred)
            vals.append(int(pred==dict(port=r['target'],protected=r['protected'],goals=r['goals']) and d==r['decision'] and after==r['expected']))
        except (ValueError,KeyError): vals.append(0)
    return sum(vals)/len(vals)
# 0) sanity: server vectors on the ORIGINAL diagnostic rows reproduce the paper
report={'sanity':{},'seeds':{}}
for dom,mod,task,fro in [('net',make,score.SPEC,'vectors.npz'),('photo',photos,score_photos.SPEC,'photo_vectors.npz')]:
    rows=[r for r in mod.load() if r['group']!='train']; F=L(ROOT/'data'/fro)
    V={r['id']:embed(r['prompt'],mod.spans) for r in rows}
    d=max(float(np.abs(V[k]-F[k]).max()) for k in V)
    w=L(ROOT/'results'/(task.prefix+'heads.npz'))
    g=defaultdict(int)
    for p in common.replay(task,rows,V,w):
        if p['method']=='schema': g[p['group']]+=int(p['strict'])
    report['sanity'][dom]=dict(max_abs_vec_diff=d,strict_single=dict(g)); print('sanity',dom,d,dict(g),flush=True)
# 1) new seeds
seeds={'net':[900001+i for i in range(NSEEDS)],'photo':[700001+i for i in range(NSEEDS)]}
for dom,mod,task in [('net',make,score.SPEC),('photo',photos,score_photos.SPEC)]:
    heads={'one':L(ROOT/'results'/(task.prefix+'heads.npz')),'four':L(ROOT/'results'/(dom+'_varied_heads.npz'))}
    trainp={r['prompt'] for r in mod.load() if r['group']=='train'}
    for sd in seeds[dom]:
        t=time.time(); rows=gen(mod,sd); assert not trainp & {r['prompt'] for r in rows}
        V={r['id']:embed(r['prompt'],mod.spans) for r in rows}
        res={}
        for hk,w in heads.items():
            agg=defaultdict(lambda: defaultdict(float))
            for p in common.replay(task,rows,V,w):
                grp='stress' if p['group'].startswith('style') else p['group']
                agg[p['method']][grp]+=int(p['strict']); agg[p['method']][p['group']]+=int(p['strict']) if grp=='stress' else 0
                if p['method']=='schema': agg['schema_wrong_preview'][grp]+=int(p['wrong_preview'])
            for r in rows:
                grp='stress' if r['group'].startswith('style') else r['group']
                agg['local_expected'][grp]+=expected_local(task,r,w)
            res[hk]={m:dict(v) for m,v in agg.items()}
        report['seeds'][f'{dom}-{sd}']=res
        print(dom,sd,round(time.time()-t,1),'s','one/schema',res['one']['schema'],'four/schema',res['four']['schema'],flush=True)
        OUT.write_text(json.dumps(report,indent=1))
