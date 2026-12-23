"""Confirm the complete state pair for every case against a pinned library."""
from pathlib import Path
from hashlib import sha256
from copy import deepcopy
from collections import Counter
import sys,json
from yangson.datamodel import DataModel
from project import native,project
from make import ROOT,canonical,load
def run(lib,bundle):
    assert sha256(lib.read_bytes()).hexdigest()=='ac826f9a9bb6ff54079159f0337bbc08f29d69e0d591379dd23daae935aa96df'
    for line in (ROOT/'data/yang-files.sha256').read_text().splitlines():
        h,n=line.split()
        assert sha256((bundle/n).read_bytes()).hexdigest()==h
    dm=DataModel.from_file(str(lib),mod_path=[str(bundle)])
    seen=set(); counts=Counter()
    for row in load():
        counts[row['group']+'_'+row['decision']]+=1
        for key in ('state','expected'):
            obj=native(row[key])
            assert project(obj)==row[key]
            s=canonical(obj)
            if s not in seen:
                dm.from_raw(deepcopy(obj)).validate()
                seen.add(s)
        assert row['expected'][row['protected']]==row['state'][row['protected']]
    out={'unique_valid_native_fragments':len(seen),'rows':sum(counts.values()),'by_decision':dict(counts)}
    preds=[json.loads(l) for l in (ROOT/'results/predictions.jsonl').read_text().splitlines()]
    for pred in preds:
        obj=native(pred['after'])
        assert project(obj)==pred['after']
        s=canonical(obj)
        if s not in seen:
            dm.from_raw(deepcopy(obj)).validate()
            seen.add(s)
    out['previews_checked']=len(preds)
    out['unique_fragments_including_previews']=len(seen)
    (ROOT/'results/validation.json').write_text(json.dumps(out,indent=2)+'\n')
    print(out)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
