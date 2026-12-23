"""Shared experiment for typed task adapters. Target roles are labels only during training."""
import numpy as np
import re
from dataclasses import dataclass
from typing import Callable
from itertools import permutations
from collections import Counter,defaultdict
from make import ROOT,canonical
import json

@dataclass(frozen=True)
class Task:
    roles: tuple
    locate: Callable
    kind: Callable
    constraints: dict
    bind: Callable
    compile: Callable
    prefix: str=''
    def check(self):
        assert sorted(self.roles)==sorted(x for fields in self.constraints.values() for x in fields)

REG=0.01
def ridge(X,Y):
    X=np.asarray(X,dtype=np.float64);Y=np.asarray(Y,dtype=np.float64)
    x=X.mean(0); y=Y.mean(0); z=X-x
    w=np.linalg.solve(z.T@z+REG*np.eye(z.shape[1]),z.T@(Y-y))
    return w,y-x@w

def context(task,prompt,m):
    words=re.findall(r'[a-z]+|\d+|[.]',prompt[:m.start()].lower())
    return [task.kind(m.group())]+[str(i)+':'+w for i,w in enumerate(words[-3:])]

def fit(task,train,vec):
    assert all(r['group']=='train' for r in train)
    labs=np.eye(len(task.roles))[[task.roles.index(k) for r in train for k in r['roles']]]
    w,b=ridge(np.vstack([vec[r['id']][:-1] for r in train]),labs)
    u,c=ridge([vec[r['id']][-1] for r in train],
              np.eye(2)[[int(bool(r['conflicts'])) for r in train]])
    keys=[context(task,r['prompt'],m) for r in train for m in task.locate(r['prompt'])]
    vocab=sorted(set(t for row in keys for t in row))
    a,d=ridge(np.array([[int(k in row) for k in vocab] for row in keys])/2,labs)
    return dict(w=w,b=b,u=u,c=c,a=a,d=d,vocab=np.array(vocab))

def tag(task,prompt,z,weights,method):
    matches=task.locate(prompt)
    if method=='local':
        rows=[context(task,prompt,m) for m in matches]
        X=np.array([[int(k in row) for k in weights['vocab']] for row in rows])/2
        scores=X@weights['a']+weights['d']
    else:
        scores=z[:-1]@weights['w']+weights['b']
    if method=='raw':return [task.roles[i] for i in scores.argmax(1)]
    predicted=[None]*len(matches)
    for kind,labels in task.constraints.items():
        ix=[i for i,m in enumerate(matches) if task.kind(m.group())==kind]
        if not ix:continue
        if len(ix)!=len(labels):raise ValueError('unsupported cardinality')
        pick=max(permutations(labels),key=lambda p:sum(scores[i,task.roles.index(k)] for i,k in zip(ix,p)))
        for i,k in zip(ix,pick):predicted[i]=k
    if None in predicted:raise ValueError('unrecognized candidate type')
    return predicted

def replay(task,cases,vec,weights):
    for r in cases:
        if r['group']=='train':continue
        z=vec[r['id']]
        for method in ('raw','schema','local'):
            flag=bool((z[-1]@weights['u']+weights['c']).argmax()) if method!='local' else None
            pred=None; tags=[]
            try:
                tags=tag(task,r['prompt'],z,weights,method)
                pred=task.bind(r['prompt'],tags)
                decision,after,answer=task.compile(r['state'],r['allow'],pred)
            except (ValueError,KeyError):
                decision,after,answer='reject',r['state'],'Review the target and instructions.'
            ok=pred==dict(port=r['target'],protected=r['protected'],goals=r['goals'])
            correct=(decision==r['decision'] and after==r['expected'])
            yield dict(id=r['id'],group=r['group'],method=method,tags=tags,prediction=pred,
                     conflict_flag=flag,conflict_expected=bool(r['conflicts']),decision=decision,
                     desired_decision=r['decision'],after=after,answer=answer,roles_correct=ok,
                     decision_state=correct,strict=bool(correct and ok),
                     wrong_protected=after[r['protected']]!=r['state'][r['protected']],
                     forbidden_effect=r['decision']=='ask' and after!=r['state'],
                     wrong_preview=decision=='edit' and after!=r['expected'],
                     no_op_check=decision!='edit' or task.compile(after,r['allow'],pred)[0]=='keep')

def summary(preds):
    report=defaultdict(Counter)
    for r in preds:
        s=report[r['method']+'_'+r['group']]
        s['n']+=1
        for key in ('roles_correct','decision_state','strict','wrong_protected','forbidden_effect','wrong_preview'):
            s[key]+=int(r[key])
        s['rejected']+=int(r['decision']=='reject')
        s['strict_'+r['desired_decision']]+=int(r['strict'])
        if r['conflict_flag'] is not None:
            s['flag_'+('tp' if r['conflict_expected'] else 'fp') if r['conflict_flag'] else
              'flag_'+('fn' if r['conflict_expected'] else 'tn')]+=1
        assert r['no_op_check']
    return {k:dict(v) for k,v in report.items()}

def experiment(task,rows):
    task.check()
    with np.load(ROOT/'data'/(task.prefix+'vectors.npz')) as f:vec={k:f[k] for k in f}
    train=[r for r in rows if r['group']=='train']
    assert set(vec)=={r['id'] for r in rows}
    weights=fit(task,train,vec)
    def outfile(s):return ROOT/'results'/(task.prefix+s)
    np.savez(outfile('heads.npz'),**weights)
    results=list(replay(task,rows,vec,weights))
    outfile('predictions.jsonl').write_text(''.join(canonical(x)+'\n' for x in results))
    outfile('scores.json').write_text(json.dumps(summary(results),indent=2,sort_keys=True)+'\n')
    for k,r in summary(results).items():
        print(k,*(r[q] for q in ('roles_correct','decision_state','strict','wrong_protected','forbidden_effect','wrong_preview','rejected')))
