"""Collect statement facts from the pinned resolved Cat9k module set. No prompts or corpus files are read."""
import json,sys,os,hashlib,collections
from pathlib import Path
from inventory_status import tree
from generate_coverage import load_schema,iter_data,transparent_path,full_path,defining_file,bundle_digest,ROOT_MODULE
B=Path('bundle')
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
assert sha('pinned.json')=='4cde4db42d1bca0cc138c2ab738ca0e1099965bcaa977ccc962efca3fb708499'
base=json.loads(Path('pinned.json').read_bytes())
F=base['meta']['fingerprint']
assert sha('generate_coverage.py')==F['generator_sha256'] and bundle_digest(B)==F['bundle_digest']
wanted={p for p,r in tree(base['tree']) if not (r[1]&2 or r[2]&1)}
assert len(wanted)==81254
del base
print('Resolving bundle',flush=True)
ctx,info,errs=load_schema(B)
print('Resolved',len(info['loaded']),errs,flush=True)
def field(node,s,default=''):
    obj=node.search_one(s)
    return obj.arg if obj is not None else default
def extract(node):
    ty=node.search_one('type')
    ancestors=[]
    p=node
    while p is not None:
        p=getattr(p,'i_parent',None) or p.parent
        if not p or p.keyword in ('module','submodule'):break
        if p.keyword=='list':
            ancestors.append([p.arg,field(p,'key').split()])
    spec=getattr(ty,'i_type_spec',None)
    return dict(schema_path=full_path(node),file=defining_file(node),line=node.pos.line,kind=node.keyword,
                status=field(node,'status','current'),declared_type=ty.arg,base_type=getattr(spec,'name','') or '',
                list_keys=list(reversed(ancestors)))
seen=set()
n=0
with open('facts.tmp','w',encoding='utf8',newline='\n') as f:
    for top in ctx.get_module(ROOT_MODULE).i_children:
        for st in iter_data(top):
            if st.keyword not in ('leaf','leaf-list'):continue
            p=transparent_path(st)
            if p not in wanted or not getattr(st,'i_config',True) or field(st,'status','current')=='obsolete':continue
            row=extract(st)
            assert row['line']>0 and row['kind'] and row['file'].endswith('.yang') and row['declared_type']
            f.write(json.dumps([p,row],sort_keys=True,separators=(',',':'))+'\n')
            seen.add(p);n+=1
            if n%20000==0:print(n,'definitions',flush=True)
print('Collected',n,'definitions for',len(seen),'paths',flush=True)
assert wanted==seen
os.replace('facts.tmp','facts.jsonl')
