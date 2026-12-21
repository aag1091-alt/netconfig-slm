"""Offline, optional schema pass over every saved prediction (including rejections)."""
from copy import deepcopy
from pathlib import Path
import sys,json
from make import ROOT,canonical
from project import native,project
def validate(domain,validator):
    seen=set();n=0
    for p in sorted((ROOT/'results').glob('*predictions.jsonl')):
        if p.name.startswith('photo')!=(domain=='photo'):continue
        for line in p.read_text().splitlines():
            v=json.loads(line)['after']
            s=canonical(v);n+=1
            if s in seen:continue
            if domain=='net':
                tree=native(v)
                assert project(tree)==v
                validator(tree)
            else:validator(v)
            seen.add(s)
    expected=1728 if domain=='photo' else 2304
    # 2 recipes x 3 decoding methods x (initial diagnostic + 192 follow-up).
    assert n==expected,(n,expected)
    out=dict(checked=n,distinct_trees=len(seen))
    (ROOT/'results'/(domain+'_checked_previews.json')).write_text(json.dumps(out,indent=2)+'\n')
    print(out)
if __name__=='__main__':
    if len(sys.argv)==2:
        from yangson.datamodel import DataModel
        dm=DataModel.from_file(str(ROOT/'data/scoped-library.json'),mod_path=[sys.argv[1]])
        validate('net',lambda v:dm.from_raw(deepcopy(v)).validate())
    else:
        from jsonschema import Draft202012Validator
        from photos import schema
        validate('photo',Draft202012Validator(schema()).validate)
