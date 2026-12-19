"""Post-hoc paired stress test. No changes to the primary model or development set."""
import json
from pathlib import Path
from collections import Counter
import re
import numpy as np
from scenes import generate, project, compact
from check import apply, observe
from oracle import expected

def parse(request):
    ports=re.findall(r'Gi1/0/\d+',request)
    tokens=re.findall(r'[a-z]+|\d+',re.sub(r'Gi1/0/\d+', 'PORT', request).lower())
    values=Counter(int(w) for w in tokens if w.isdigit())
    if len(set(ports))!=2 or len(values)!=2:
        raise ValueError('outside scope')
    return ports,values,tokens

def features(words,val):
    # Only the two tokens preceding the first occurrence of each number.
    j=words.index(str(val))
    return {f'{k}:{words[j-k]}' for k in [1,2] if j>=k}

def train():
    examples=[]
    table={}
    seen=set()
    for c in list(generate('train'))[:192]:
        x=observe(c)
        y=expected(c)[0]
        if x in table:assert table[x]==y
        table[x]=y
        if c['group'] in seen:continue
        seen.add(c['group'])
        _,vals,words=parse(c['request'])
        for val in vals:
            examples.append((features(words,val),1 if val==c['goal']['v'] else -1))
    vocab=sorted(set().union(*(keys for keys,_ in examples)))
    X=np.array([[float(k in keys) for k in vocab] for keys,_ in examples])
    target=np.array([y for _,y in examples])
    w=np.linalg.solve(X.T@X+np.eye(X.shape[1]),X.T@target)
    return table,dict(zip(vocab,w.tolist()))

def bind(request,state,weights,method):
    ports,counts,words=parse(request)
    by_port={p['port']:p['mode'] for p in project(state)}
    desk,=[p for p in ports if by_port[p]=='access']
    trunk,=[p for p in ports if by_port[p]=='trunk']
    if method=='frequency':
        score=counts
    else:
        score={v:sum(weights.get(t,0) for t in sorted(features(words,v))) for v in counts}
    if len(set(score.values()))<2:return None
    data,voice=sorted(counts,key=score.get)
    return dict(port=desk,link=trunk,d=data,v=voice)

def run():
    table,w=train()
    dev=list(generate('dev'))
    stats={}
    for method in ('frequency','local_words'):
        for mode in ('original','voice_reminder','data_reminder'):
            s=Counter()
            for c in dev:
                req=c['request']
                if mode!='original':
                    voice=mode=='voice_reminder'
                    val=c['goal']['v' if voice else 'd']
                    label='voice' if voice else 'data'
                    req+=f' Check {label} VLAN {val}. Keep {label} VLAN {val}.'
                g=bind(req,c['state'],w,method)
                gold,desired=expected(c)
                s['total']+=1
                if g is None:
                    s['unresolved']+=1
                    continue
                pred={**c,'goal':g}
                y=table[observe(pred)]
                s['bound']+=int(g==c['goal'])
                s['decision_and_effect']+=int(y==gold and apply(pred,y)==desired)
                s['wrong_nonempty']+=int(0<y<8 and apply(pred,y)!=desired)
            stats[method+'_'+mode]=dict(s)
    Path('results/shortcuts.json').write_text(json.dumps(stats,indent=2,sort_keys=True)+'\n')
    print(stats)
if __name__=='__main__':run()
