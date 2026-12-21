"""Extract the effective, augmented paths before generating data."""
from pathlib import Path
import sys,json
from schema_tools import load_context,ROOT_MODULE,iter_leaves,schema_path,leaf_facts
ctx,err=load_context(Path(sys.argv[1]))
if err:raise RuntimeError('Unresolved imports')
prefix='/native/interface/GigabitEthernet/'
out=[]
for leaf in iter_leaves(ctx.get_module(ROOT_MODULE)):
    p=schema_path(leaf)
    if p.startswith(prefix):
        key=p[len(prefix):]
        if key in {'description','shutdown','name'} or ('switchport' in key and key.endswith(('access/vlan/vlan','voice/vlan/vlan'))):
            out.append(leaf_facts(leaf))
print([(r['path'],r['type']) for r in out])
Path('data/paths.json').write_text(json.dumps(out,indent=2)+'\n')
