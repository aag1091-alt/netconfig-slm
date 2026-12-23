"""Expected lexical passes when exact score ties are broken uniformly at random. Usage: tie_expectation.py MINI_LAB"""
import sys,json,numpy as np,itertools
from itertools import permutations
ROOT=sys.argv[1]; sys.path.insert(0,ROOT+'/code')
import make,photos,score,score_photos,stress,common
def load(p):
    with np.load(p) as f: return {k:f[k] for k in f}
def options(task,prompt,w):
    ms=task.locate(prompt); rws=[common.context(task,prompt,m) for m in ms]
    X=np.array([[int(k in row) for k in w['vocab']] for row in rws])/2; S=X@w['a']+w['d']
    per=[]
    for kind,labels in task.constraints.items():
        ix=[i for i,m in enumerate(ms) if task.kind(m.group())==kind]
        if not ix: continue
        sc={p:round(sum(S[i,task.roles.index(k)] for i,k in zip(ix,p)),9) for p in permutations(labels)}
        b=max(sc.values()); per.append([(ix,p) for p,v in sc.items() if v==b])
    return len(ms),per
def strict(task,r,pred_tags):
    try:
        pred=task.bind(r['prompt'],pred_tags); d,after,_=task.compile(r['state'],r['allow'],pred)
    except (ValueError,KeyError): return 0
    return int(pred==dict(port=r['target'],protected=r['protected'],goals=r['goals']) and d==r['decision'] and after==r['expected'])
for dom,mod,task in [('net',make,score.SPEC),('photo',photos,score_photos.SPEC)]:
    for recipe,hp in [('one',task.prefix+'heads.npz'),('four',dom+'_varied_heads.npz')]:
        w=load(ROOT+'/results/'+hp); tot=0.0; tied=0
        for r in stress.render(mod):
            n,per=options(task,r['prompt'],w)
            if any(len(o)>1 for o in per): tied+=1
            vals=[]
            for combo in itertools.product(*per):
                tags=[None]*n
                for ix,p in combo:
                    for i,k in zip(ix,p): tags[i]=k
                vals.append(strict(task,r,tags))
            tot+=sum(vals)/len(vals)
        print(dom,recipe,'expected strict under random tie-break: %.1f/192'%tot,'cases with a tie:',tied)
print('--- Table III dev groups (lexical) ---')
from collections import defaultdict
for dom,mod,task in [('net',make,score.SPEC),('photo',photos,score_photos.SPEC)]:
    for recipe,hp in [('one',task.prefix+'heads.npz'),('four',dom+'_varied_heads.npz')]:
        w=load(ROOT+'/results/'+hp); g=defaultdict(float); t=defaultdict(int)
        for r in mod.load():
            if r['group']=='train': continue
            n,per=options(task,r['prompt'],w)
            if any(len(o)>1 for o in per): t[r['group']]+=1
            vals=[]
            for combo in itertools.product(*per):
                tags=[None]*n
                for ix,p in combo:
                    for i,k in zip(ix,p): tags[i]=k
                vals.append(strict(task,r,tags))
            g[r['group']]+=sum(vals)/len(vals)
        print(dom,recipe,{k:round(v,1) for k,v in g.items()},'tied cases',dict(t))
