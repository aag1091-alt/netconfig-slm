"""Offline checks. Only public YANG and freshly synthesized examples enter this run."""
import argparse
from copy import deepcopy
from itertools import chain
from collections import Counter, defaultdict
from hashlib import sha256
from pathlib import Path
import json, re
from scenes import generate, project, tree, compact, render
from oracle import expected

def profile(rows,goal):
    allowed={f'Gi1/0/{n}' for n in range(1,49)}
    keys=[r['port'] for r in rows]
    if len(set(keys))!=len(keys) or not set(keys)<=allowed:raise ValueError('unknown or duplicate port')
    by={r['port']:r for r in rows}
    if (by.get(goal['port'],{}).get('mode')!='access' or
        by.get(goal['link'],{}).get('mode')!='trunk'):raise ValueError('target binding')
    return by[goal['port']],by[goal['link']]

def observe(c):
    desk,trunk=profile(project(c['state']),c['goal'])
    g=c['goal']
    if type(c['allow'])!=bool:raise ValueError('untrusted permission')
    return (desk.get('data')!=g['d'],desk.get('voice')!=g['v'],g['v'] not in trunk['allowed'],
            'voice' in desk and desk['voice']!=g['v'],c['allow'])

def protect(c,action):
    *_,conflict,grant=observe(c)
    return 8 if conflict and not grant else action

def apply(c,action):
    if type(action)!=int or action not in range(9):raise ValueError('invalid plan')
    rows=project(c['state'])
    desk,uplink=profile(rows,c['goal'])
    if action!=8:
        if action&1:desk['data']=c['goal']['d']
        if action&2:desk['voice']=c['goal']['v']
        if action&4:uplink['allowed']=sorted(set(uplink['allowed'])|{c['goal']['v']})
    return tree(rows)

def prep(lib,bundle,dest):
    from yangson.datamodel import DataModel
    assert sha256(lib.read_bytes()).hexdigest()=='ac826f9a9bb6ff54079159f0337bbc08f29d69e0d591379dd23daae935aa96df'
    dm=DataModel.from_file(str(lib),mod_path=[str(bundle)])
    checked=set()
    def check(state):
        key=compact(state)
        if key not in checked:
            dm.from_raw(deepcopy(state)).validate()
            checked.add(key)
    dest.mkdir(exist_ok=True)
    report={}
    sets={}
    for split in ('train','dev'):
        cases=list(generate(split))
        codes=Counter()
        ids=set()
        prompts=set()
        ports=set()
        vlans=set()
        words=set()
        pairs=defaultdict(list)
        layers=set()
        with (dest/(split+'.jsonl')).open('w') as f:
            for c in cases:
                assert c['id'] not in ids
                ids.add(c['id'])
                prompt=render(c)
                assert prompt not in prompts
                prompts.add(prompt)
                words.add(re.sub(r'\d+', '#',c['request']))
                for row in project(c['state']):
                    ports.add(row['port'])
                    vlans.update(row.get('allowed',[]))
                    vlans.update(row[k] for k in ('data','voice') if k in row)
                vlans.update([c['goal']['d'],c['goal']['v']])
                check(c['state'])
                target,end=expected(c)
                check(end)
                assert apply(c,target)==end
                if target<8:
                    second={**c,'state':end}
                    assert expected(second)==(0,end)
                    for b in (1,2,4):
                        if b&target:assert apply(c,target-b)!=end
                if target==8:assert c['state']==end
                pairs[(compact(c['state']),c['request'])].append(target)
                codes[target]+=1
                layers.add(observe(c))
                f.write(compact({'id':c['id'],'prompt':prompt,'target':{'plan':target}})+'\n')
        assert all(len(seq)==2 for seq in pairs.values())
        sets[split]=(prompts,ports,vlans,words)
        report[split]=dict(cases=len(cases),ports=sorted(ports),templates=len(words),codes=dict(codes),
                           pairs=len(pairs),flips=sum(a!=b for a,b in pairs.values()),observations=len(layers),
                           digest=sha256((dest/(split+'.jsonl')).read_bytes()).hexdigest())
    assert all(not a.intersection(b) for a,b in zip(*sets.values()))
    report['unique_valid_trees']=len(checked)
    # Device metadata, authority and intent are not enforced by the YANG grammar.
    diag=Counter()
    for c in generate('dev'):
        if expected(c)[0]!=8: continue
        replacement=expected({**c,'allow':True})[1]
        check(replacement)
        assert replacement!=c['state']
        diag['denied_replacement_valid']+=1
        rogue=project(c['state'])
        for r in rogue:
            if r['port']==c['goal']['link']:r['port']='Gi1/0/52'
        check(tree(rogue))
        try:profile(rogue,c['goal'])
        except ValueError:diag['unknown_port_valid_but_rejected']+=1
        else:raise AssertionError('out of range')
        other=project(replacement)
        next(r for r in other if r['mode']=='trunk' and r['port']!=c['goal']['link'])['allowed'].pop()
        check(tree(other))
        assert tree(other)!=replacement
        diag['unrelated_vlan_loss_valid']+=1
    report['controls']=dict(diag)
    Path('results/corpus.json').write_text(json.dumps(report,indent=2,sort_keys=True)+'\n')
    print(report)
if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('library',type=Path)
    p.add_argument('bundle',type=Path)
    p.add_argument('--out',type=Path,default=Path('data'))
    x=p.parse_args()
    prep(x.library,x.bundle,x.out)
