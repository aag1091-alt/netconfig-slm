"""Write only the unmodified generator's official intermediate schema inventory."""
import json,os
from pathlib import Path
import generate_coverage as g
fp=json.loads(Path('pinned.json').read_bytes())['meta']['fingerprint']
assert g.bundle_digest(Path('bundle'))==fp['bundle_digest']
assert g.sha256_file(Path('generate_coverage.py'))==fp['generator_sha256']
ctx,info,errors=g.load_schema(Path('bundle'))
assert not errors
info['pyang_error_tags']=errors
leaves,index,other,collisions=g.build_inventory(ctx)
n=sum(x['config'] and x['status']!='obsolete' for x in leaves.values())
assert n==154052 and len(leaves)==187679
print('Inventory',n,len(leaves),collisions,flush=True)
with open('inventory.tmp','w',encoding='utf8') as f:json.dump(dict(leaves=leaves,stmt_index=index,other_roots=other,collisions=collisions,load_info=info),f)
os.replace('inventory.tmp','inventory.json')
