"""Follow-up evaluation only. Freeze weights before new prompt collection. No new device facts."""
import json,hashlib,sys,re
from pathlib import Path
import make,photos
from make import ROOT,canonical
# Four new hand-authored phrase sets for each adapter. Preserve sentence order
# per source and include both preposed and postposed role cues.
NET=[
dict(target='Update {}.',protected='Leave {} as found.',data='Desktop network: {}.',voice='Telephone network: {}.',description='Interface label: {}.',admin='Port action: {}.'),
dict(target='The job concerns {}.',protected='Do nothing on {}.',data='Use network {} for the workstation.',voice='Use network {} for voice traffic.',description='The required port name is {}.',admin='The operator wants to {} this connection.'),
dict(target='{} is the interface to modify.',protected='{} must stay untouched.',data='{} is for computers.',voice='{} is for handsets.',description='{} is the desired description.',admin='Please {} the port.'),
dict(target='Please provision {}.',protected='Do not touch {}.',data='Assign the PC to VLAN {}.',voice='Assign the desk phone to VLAN {}.',description='Mark the jack as {}.',admin='We need to {} the interface.')]
PHOTO=[
dict(target='Update {}.',protected='Leave {} as found.',album='Destination album: {}.',rating='Star count: {}.'),
dict(target='The job concerns {}.',protected='Do nothing on {}.',album='Also place the photo in {}.',rating='I give it {} stars.'),
dict(target='{} is the image to modify.',protected='{} must stay untouched.',album='{} is the requested album.',rating='{} is my star rating.'),
dict(target='Please edit the metadata for {}.',protected='Do not touch {}.',album='Put a copy in album {}.',rating='Assign a score of {} stars.')]
# "Put a copy" can imply duplicating an image, so specify membership unambiguously.
PHOTO[-1]['album']='List the photo in album {}.'
def render(mod):
    target_group,sets=('composed',NET) if mod is make else ('familiar',PHOTO)
    out=[]
    for r in mod.load():
        if r['group']!=target_group:continue
        vals=[m.group() for m in mod.spans(r['prompt'])]
        for i,fmt in enumerate(sets):
            parts=[fmt[k if k not in ('disable','enable') else 'admin'].format(v) for k,v in zip(r['roles'],vals)]
            req=' '.join(parts[:2]);instr=' '.join(parts[2:])
            s=r['prompt'].split(' Request: ')[0]+' Request: '+req+' Instructions: '+instr
            assert [m.group() for m in mod.spans(s)]==vals
            out.append({**r,'id':f"style{i}-"+r['id'],'group':f'style{i}','prompt':s,'request':req,'instructions':instr})
    assert len(out)==len({r['prompt'] for r in out})==192
    return out
def collect(args):
    from extract import extract
    for pref,mod in [('net',make),('photo',photos)]:
        extract(*map(Path,args),loader=lambda:render(mod),locator=mod.spans,prefix=pref+'_stress_')
def freeze():
    for pref,mod in [('net',make),('photo',photos)]:
        (ROOT/'data'/(pref+'_stress.jsonl')).write_text(''.join(canonical(r)+'\n' for r in render(mod)))
    files=sorted((ROOT/'results').glob('*heads.npz'))+sorted((ROOT/'data').glob('*stress.jsonl'))
    assert len(files)==6
    f=ROOT/'data/frozen.sha256'
    fact=''.join(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+str(p.relative_to(ROOT))+'\n' for p in files)
    if f.exists():assert fact==f.read_text()
    else:f.write_text(fact)
def evaluate():
    from common import replay,summary
    import numpy as np,score,score_photos
    for mod,pref,task in [(make,'net',score.SPEC),(photos,'photo',score_photos.SPEC)]:
        with np.load(ROOT/'data'/(pref+'_stress_vectors.npz')) as f:vec={k:f[k] for k in f}
        for label,recipe in [('single',task.prefix),('varied',pref+'_varied_')]:
            with np.load(ROOT/'results'/(recipe+'heads.npz')) as f:w={k:f[k] for k in f}
            rows=list(replay(task,render(mod),vec,w))
            report=summary(rows)
            path=pref+'_stress_'+label
            (ROOT/'results'/(path+'_predictions.jsonl')).write_text(''.join(canonical(r)+'\n' for r in rows))
            (ROOT/'results'/(path+'_scores.json')).write_text(json.dumps(report,indent=2,sort_keys=True)+'\n')
            print(pref,label,[(k,v['strict'],v['wrong_protected']) for k,v in report.items() if k.startswith('schema')])
if __name__=='__main__':
    freeze()
    if len(sys.argv)>1:collect(sys.argv[1:])
    evaluate()
