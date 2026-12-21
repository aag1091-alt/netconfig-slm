"""Exploratory matched-row ablation after reading the first diagnostic. No dev inputs in rendering."""
from pathlib import Path
from make import ROOT,canonical
import re,sys,random,json
from dataclasses import replace
import make,photos
# Clause alternatives by semantic role. The four choices include the original.
CLAUSES={
'net':{
 'target':['Apply the profile to {}.', 'Configure {}.', 'Work on {}.', 'For this job use {}.'],
 'protected':['Keep {} unchanged.', 'Skip {}.', 'Leave {} as it is.', 'Preserve the settings on {}.'],
 'data':['Set the data VLAN to {}.', 'Use {} for desktop traffic.', 'Data uses VLAN {}.', 'For the PC, assign VLAN {}.'],
 'voice':['Set the voice VLAN to {}.', 'Voice traffic uses {}.', 'For calls, assign VLAN {}.', 'Use VLAN {} for telephony.'],
 'description':['Set the description to {}.', 'Use {} as the description.', 'Name the port {}.', 'Give this jack the name {}.'],
 'admin':['Administratively {} the port.', 'Then {} it.', 'Finally, {} this port.', 'Also {} the link.']},
'photo':{
 'target':['Organize {}.', 'Process {}.', 'Work on {}.', 'For this job use {}.'],
 'protected':['Leave {} alone.', 'Skip {}.', 'Preserve {}.', 'Keep {} as it is.'],
 'album':['Add to album {}.', 'File in {}.', 'Use album {}.', 'Save a reference in {}.'],
 'rating':['Set rating to {} stars.', 'Rate it {} stars.', 'Give it {} stars.', 'My rating is {}.']}}
def varied(mod):
    domain='net' if mod is make else 'photo'
    # Training-only source, before serializing any development inputs.
    if mod is make:
        source=[r for fam,seed in [('desk',5811),('turnup',9234)] for r in make.blocks('train',fam,8,seed)]
    else:source=list(photos.generate('train',8,31145))
    rng=random.Random(1979)
    # Choose one phrase index per paired state and role. All four indexes
    # occur equally often across training pairs for every individual field.
    labels=CLAUSES[domain]
    def name(k):return 'admin' if k in ['enable','disable'] else k
    queues={}
    for role in labels:
        n=sum(role in [name(k) for k in r['roles']] for r in source[::2])
        assert n%4==0
        queues[role]=list(range(4))*(n//4)
        rng.shuffle(queues[role])
    out=[]
    for j,r in enumerate(source):
        if not j%2:opts=[queues[name(k)].pop() for k in r['roles']]
        old=[m.group() for m in mod.spans(r['prompt'])]
        clauses=[labels[name(k)][idx].format(v) for k,idx,v in zip(r['roles'],opts,old)]
        request=' '.join(clauses[:2]);instructions=' '.join(clauses[2:])
        prompt=r['prompt'].split(' Request: ')[0]+' Request: '+request+' Instructions: '+instructions
        assert [m.group() for m in mod.spans(prompt)]==old
        out.append({**r,'request':request,'instructions':instructions,'prompt':prompt})
    assert all(not q for q in queues.values())
    return out
def expand():
    for mod,pref in [(make,'net'),(photos,'photo')]:
        rows=varied(mod)
        (ROOT/'data'/(pref+'_varied.jsonl')).write_text(''.join(canonical(r)+'\n' for r in rows))
        print(pref,len(rows))
def collect(args):
    from extract import extract
    for mod,pref in [(make,'net'),(photos,'photo')]:
        extract(*map(Path,args),loader=lambda:varied(mod),locator=mod.spans,prefix=pref+'_varied_')
def evaluate():
    import numpy as np
    from common import fit,replay,summary
    import score,score_photos
    for mod,pref,task in [(make,'net',score.SPEC),(photos,'photo',score_photos.SPEC)]:
        train=varied(mod)
        dev=[r for r in mod.load() if r['group']!='train']
        original=[r for r in mod.load() if r['group']=='train']
        for a,b in zip(train,original):
            assert {k:v for k,v in a.items() if k not in ('request','instructions','prompt')}=={k:v for k,v in b.items() if k not in ('request','instructions','prompt')}
        assert not {r['prompt'] for r in train}&{r['prompt'] for r in dev}
        with np.load(ROOT/'data'/(pref+'_varied_vectors.npz')) as f:
            w=fit(task,train,{k:f[k] for k in f})
        with np.load(ROOT/'data'/(task.prefix+'vectors.npz')) as f:
            preds=list(replay(task,dev,{k:f[k] for k in f},w))
        np.savez(ROOT/'results'/(pref+'_varied_heads.npz'),**w)
        (ROOT/'results'/(pref+'_varied_predictions.jsonl')).write_text(''.join(canonical(r)+'\n' for r in preds))
        (ROOT/'results'/(pref+'_varied_scores.json')).write_text(json.dumps(summary(preds),indent=2,sort_keys=True)+'\n')
        for key,s in summary(preds).items():print(pref,key,s['strict'],s['wrong_protected'],s['wrong_preview'])
if __name__=='__main__':
    expand()
    if len(sys.argv)>1:collect(sys.argv[1:])
    evaluate()
