"""Build numbered, independently reproducible path-meaning training batches.
The only content sources are the pinned public schema and the training gap list.
"""
from pathlib import Path
from collections import defaultdict,Counter
import json,hashlib,re,os
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def dump(obj):return json.dumps(obj,sort_keys=True,ensure_ascii=True,separators=(',',':'))
def write(path,b):
    if path.exists():
        if path.read_bytes()!=b:raise ValueError(f'Conflict with existing batch {path}')
        return
    tmp=path.with_suffix(path.suffix+'.partial')
    tmp.write_bytes(b)
    os.replace(tmp,path)
def task(p,n):
    variants=[
        'Trace this canonical path to its declarations in the IOS XE 26.2.1 Cat9k native schema.',
        'Which writable YANG nodes under the IOS XE 26.2.1 Cat9k native root match this path?',
        'Resolve this data path against the Cat9k native YANG set for IOS XE 26.2.1.',
        'Map this address to its defining statements in the IOS XE 26.2.1 Cat9k native schema.'
    ]
    return variants[n%4]+'\n'+p+'\nReturn every matching non-obsolete definition in JSON. Include file and line, full schema path, kind, status and enclosing lists with their keys from root to leaf.'
def main():
    assert __debug__ and sha('pinned.json')=='4cde4db42d1bca0cc138c2ab738ca0e1099965bcaa977ccc962efca3fb708499'
    d=defaultdict(list)
    rev={};files={}
    for p,x in map(json.loads,open('facts.jsonl',encoding='utf8')):
        f=x['file']
        assert f.endswith('.yang') and Path(f).name==f
        if f not in rev:
            s=(Path('bundle')/f).read_text(encoding='utf8')
            rev[f]=re.search(r'(?m)^\s*revision\s+"?(\d{4}-\d{2}-\d{2})',s)[1]
            files[f]=s.splitlines()
        line=files[f][x['line']-1]
        assert re.search(r'\b'+x['kind']+r'\s+"?'+re.escape(p.split('/')[-1])+r'\b',line)
        assert x['declared_type'] and x['base_type'] and x['status'] in ('current','deprecated')
        assert x not in d[p]
        # Withhold value and type semantics from the structural task.
        d[p].append({k:v for k,v in x.items() if k not in ('base_type','declared_type')})
    assert len(d)==81254 and sum(map(len,d.values()))==81376 and set(d)==set(Path('gaps.txt').read_text().splitlines())
    out=Path('trace-batches')
    out.mkdir(exist_ok=True)
    order=sorted(d,key=lambda p:(not p.startswith('/native/interface/'),p))
    files.clear()
    manifest={'input':sha('pinned.json'),'sha256_facts':sha('facts.jsonl'),'generator':sha(__file__),'batches':{}}
    for start in range(0,len(order),4096):
        seq=start//4096+1
        jobs=[]
        for i,p in enumerate(order[start:start+4096],start+1):
            defns=sorted(d[p],key=lambda x:(x['file'],x['line'],x['schema_path']))
            origin=[dict(module=x['file'][:-5],revision=rev[x['file']],paths=[x['schema_path']]) for x in defns]
            row=dict(id=f'V372-PM-{i:06d}',family='path_meaning',origin='schema_trace_v372',
                scenario_group='v372-trace-'+hashlib.sha256(p.encode()).hexdigest()[:20],
                prompt=task(p,i),completion=dump(dict(definitions=defns)),
                fact=dict(path=p,kind=defns[0]['kind'],task='declaration_trace'),
                source=dict(modules=origin),validation=dict(tool='pyang',version='2.7.1',note='Effective native schema and exact declaration location. No device validation.'),split='train')
            jobs.append(dump(row))
        file=out/f'{seq:03d}.jsonl'
        write(file,('\n'.join(jobs)+'\n').encode())
        manifest['batches'][file.name]=dict(records=len(jobs),sha256=sha(file))
        print(seq,len(jobs),sha(file)[:12],flush=True)
    write(out/'manifest.json',(json.dumps(manifest,indent=2)+'\n').encode())
if __name__=='__main__':main()
