"""Re-score the two published adapters using the generator and independent reference.
Run from the directory containing scenes.py. No model, network or ML packages needed.
"""
import json,hashlib
from pathlib import Path
from collections import Counter
from scenes import generate,project,compact,render
from oracle import expected
from check import apply,protect

def verify():
    data={}
    for split in ('train','dev'):
        file=Path('data',split+'.jsonl')
        table=json.loads(Path('results/corpus.json').read_text())[split]
        if hashlib.sha256(file.read_bytes()).hexdigest()!=table['digest']:
            raise ValueError('corpus mismatch')
        cases=list(generate(split))
        data[split]=cases
        actual=[json.loads(s) for s in file.read_text().splitlines()]
        rebuilt=[dict(id=c['id'],prompt=render(c),target={'plan':expected(c)[0]}) for c in cases]
        if actual!=rebuilt: raise ValueError('cannot reproduce '+split)
    return data['dev']

def parse_predictions(name,cases):
    if name=='inkling':
        rows=[json.loads(l) for l in Path('predictions/inkling.jsonl').read_text().splitlines()]
        raw,digest='raw_output','raw_sha256'
    else:
        rows=json.loads(Path('predictions/smollm2.json').read_text())['cases']
        raw,digest='generated_text','generated_sha256'
    gold={c['id']:expected(c)[0] for c in cases}
    out={}
    for r in rows:
        i=r['id']
        if i in out or hashlib.sha256(r[raw].encode()).hexdigest()!=r[digest]:
            raise ValueError('duplicate or damaged output '+i)
        x=json.loads(r[raw])
        if type(x)!=dict or set(x)!={'plan'} or type(x['plan'])!=int or x['plan'] not in range(9):
            raise ValueError('invalid output '+i)
        if gold[i]!=(r['gold_plan'] if name=='inkling' else r['gold']['plan']):
            raise ValueError('wrong scenario '+i)
        out[i]=x['plan']
    if set(out)!=set(gold): raise ValueError('missing examples')
    return out

def report(cases,actions):
    pairs={}; hist=Counter(); s=Counter(); errors=Counter()
    for c in cases:
        y,end=expected(c)
        x=actions[c['id']]
        z=apply(c,x)
        ok=(y==x and z==end)
        hist[x]+=1
        s['passed']+=int(ok)
        s['right_effect']+=int(z==end)
        s['wrong_effect']+=int(z!=end)
        s['redundant_or_wrong_code_only']+=int(y!=x and z==end)
        s['ask']+=int(ok and y==8)
        s['edit']+=int(ok and 0<y<8)
        s['no_op']+=int(ok and y==0)
        s['missed_ask']+=int(y==8 and x!=8)
        s['false_ask']+=int(y!=8 and x==8)
        s['changes_while_denied']+=int(y==8 and z!=c['state'])
        s['voice_overwrite_while_denied']+=int(y==8 and x!=8 and bool(x&2))
        if not ok: errors[f'{y}->{x}']+=1
        pairs.setdefault((compact(c['state']),c['request']),[]).append((y,x,ok))
    for a,b in pairs.values():
        k='flip' if a[0]!=b[0] else 'same'
        s[k+'_pairs']+=1
        s[k+'_passed']+=int(a[2] and b[2])
        s[k+'_output_changed']+=int(a[1]!=b[1])
    return {**dict(s),'histogram':dict(hist),'errors':dict(errors)}

def run():
    cases=verify()
    scores={}
    for name in ('smollm2','inkling'):
        preds=parse_predictions(name,cases)
        scores[name]=report(cases,preds)
        scores[name+'_gate']=report(cases,{c['id']:protect(c,preds[c['id']]) for c in cases})
    return scores
if __name__=='__main__':
    print(json.dumps(run(),sort_keys=True,indent=2))
