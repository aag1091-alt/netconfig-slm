"""Evaluate the frozen heads on ten new scene seeds per domain.
Each seed repeats the original diagnostic design (same block count, same group names);
only the sampled ports, VLANs, IDs and values change. Vectors come from resident
llama-servers (pooling none, L2-normalized here, like llama-embedding).

Usage: scale_eval.py MINI_LAB SERVER_URL[,SERVER_URL...] TOKENIZER_JSON OUT.json [--sanity-only]
Several servers split the seeds between them. Writes OUT.json (totals per seed) and
OUT_cases.csv.gz (one row per case, training condition and method). audit_seeds.py checks both.
"""
import csv,gzip,io,sys,json,urllib.request,time,itertools
import numpy as np
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from collections import defaultdict
from itertools import permutations
ROOT=Path(sys.argv[1])
sys.path.insert(0,str(ROOT/'code'))
import make,photos,stress,score,score_photos,common
SEEDS={'net':range(900001,900011),'photo':range(700001,700011)}
DOMAINS={'net':(make,score.SPEC,'vectors.npz'),'photo':(photos,score_photos.SPEC,'photo_vectors.npz')}
FIELDS=('domain','seed','case','phrases','training','method','prediction','decision','strict','wrong_preview','tie_expectation')
def L(p):
    with np.load(p) as f: return {k:f[k] for k in f}
def embed(tok,url,prompt,locator):
    enc=tok.encode(prompt,add_special_tokens=False)
    body=json.dumps({'content':prompt,'cache_prompt':False}).encode()
    with urllib.request.urlopen(urllib.request.Request(url+'/embedding',data=body,headers={'Content-Type':'application/json'})) as r:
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
def heads(dom):
    prefix=DOMAINS[dom][1].prefix
    return {'one':L(ROOT/'results'/(prefix+'heads.npz')),'four':L(ROOT/'results'/(dom+'_varied_heads.npz'))}
def totals(records):
    """Per-seed totals in the layout of scale_eval.json. 'stress' sums the four new phrase sets."""
    out={}
    for r in records:
        res=out.setdefault(f"{r['domain']}-{r['seed']}",{}).setdefault(r['training'],{})
        style=r['phrases'].startswith('style')
        add={r['method']:r['strict']}
        if r['method']=='local':add['local_expected']=r['tie_expectation']
        if r['method']=='schema':add['schema_wrong_preview']=r['wrong_preview']
        for name,v in add.items():
            g=res.setdefault(name,defaultdict(float)); g['stress' if style else r['phrases']]+=v
            if style and name==r['method']:g[r['phrases']]+=v
    return out
def evaluate(dom,seed,tok,url):
    mod,task,_=DOMAINS[dom]; t=time.time(); rows=gen(mod,seed)
    assert not {r['prompt'] for r in mod.load() if r['group']=='train'} & {r['prompt'] for r in rows}
    V={r['id']:embed(tok,url,r['prompt'],mod.spans) for r in rows}; out=[]
    for training,w in heads(dom).items():
        ties={r['id']:expected_local(task,r,w) for r in rows}
        for p in common.replay(task,rows,V,w):
            out.append(dict(domain=dom,seed=seed,case=p['id'],phrases=p['group'],training=training,method=p['method'],
                prediction=p['prediction'],decision=p['decision'],strict=int(p['strict']),wrong_preview=int(p['wrong_preview']),
                tie_expectation=ties[p['id']] if p['method']=='local' else None))
    print(dom,seed,round(time.time()-t,1),'s',flush=True)
    return out
def write_cases(path,records):
    text=io.StringIO(); w=csv.DictWriter(text,FIELDS,lineterminator='\n'); w.writeheader()
    for r in records:w.writerow({**r,'prediction':make.canonical(r['prediction']),'tie_expectation':'' if r['tie_expectation'] is None else repr(r['tie_expectation'])})
    path.write_bytes(gzip.compress(text.getvalue().encode(),9,mtime=0))
def read_cases(path):
    with gzip.open(path,'rt',newline='') as f:
        for r in csv.DictReader(f):
            yield {**r,'seed':int(r['seed']),'prediction':json.loads(r['prediction']),'strict':int(r['strict']),
                   'wrong_preview':int(r['wrong_preview']),'tie_expectation':float(r['tie_expectation']) if r['tie_expectation'] else None}
def sanity(dom,tok,urls):
    """Server vectors on the original diagnostic rows must reproduce the paper."""
    mod,task,frozen=DOMAINS[dom]; F=L(ROOT/'data'/frozen); rows=[r for r in mod.load() if r['group']!='train']
    with ThreadPoolExecutor(len(urls)) as pool:
        parts=pool.map(lambda k:[(r['id'],embed(tok,urls[k],r['prompt'],mod.spans)) for r in rows[k::len(urls)]],range(len(urls)))
        V=dict(x for part in parts for x in part)
    g=defaultdict(int)
    for p in common.replay(task,rows,V,heads(dom)['one']):
        if p['method']=='schema':g[p['group']]+=int(p['strict'])
    return dict(max_abs_vec_diff=max(float(np.abs(V[k]-F[k]).max()) for k in V),strict_single=dict(g))
def main():
    from tokenizers import Tokenizer
    urls=sys.argv[2].split(','); tok=Tokenizer.from_file(sys.argv[3]); out=Path(sys.argv[4])
    report={'sanity':{dom:sanity(dom,tok,urls) for dom in DOMAINS},'seeds':{}}; print(report['sanity'],flush=True)
    if '--sanity-only' in sys.argv:return
    jobs=[(dom,seed) for dom in DOMAINS for seed in SEEDS[dom]]
    def worker(k):return [evaluate(*job,tok,urls[k]) for job in jobs[k::len(urls)]]
    with ThreadPoolExecutor(len(urls)) as pool:done=[x for part in pool.map(worker,range(len(urls))) for x in part]
    records=sorted((r for part in done for r in part),key=lambda r:(r['domain'],r['seed'],r['case'],r['training'],r['method']))
    report['seeds']=totals(records)
    out.write_text(json.dumps(report,indent=1)+'\n'); write_cases(out.with_name(out.stem+'_cases.csv.gz'),records)
if __name__=='__main__':main()
