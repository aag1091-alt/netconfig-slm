"""Independent source verification, with an immutable record and prompt collision gate."""
import json,re,sys,os,hashlib,collections,gc
from pathlib import Path
from inventory_status import tree
import generate_coverage as g
P=Path('source')
B=Path('bundle')
D=Path('trace-batches')
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):return json.loads(p.read_bytes())
def normalize(s):return hashlib.sha256(re.sub(r'[^a-z0-9]+',' ',s.lower()).strip().encode()).digest()
def check_inputs():
    baseline=read(Path('pinned.json'))
    fp=baseline['meta']['fingerprint']
    assert h(Path('pinned.json'))=='4cde4db42d1bca0cc138c2ab738ca0e1099965bcaa977ccc962efca3fb708499'
    assert h(Path('generate_coverage.py'))==fp['generator_sha256']
    assert h(P/'coverage/generate_coverage.py')==fp['generator_sha256']
    assert g.bundle_digest(B)==fp['bundle_digest']
    assert all(h(P/k)==v for k,v in fp['inputs'].items())
    print('Baseline verified',len(fp['inputs']),'sources and pinned bundle')
    return {p for p,r in tree(baseline['tree']) if not r[1]&2 and not r[2]&1}
def independent(wanted):
    from pyang import repository,context
    load=read(Path('pinned.json'))['meta']['provenance']
    excluded=set(load['skipped_unadvertised_deviation_files'])
    ctx=context.Context(repository.FileRepository(str(B)))
    n=0
    for file in sorted(B.glob('Cisco-IOS-XE-*.yang')):
        if file.name in excluded or g.EXCLUDED_FILE_RE.search(file.name):continue
        ctx.add_module(file.name,file.read_text(encoding='utf8'));n+=1
    assert n==load['loaded_module_files']==277
    ctx.validate()
    assert not ctx.errors,collections.Counter(str(x[1]) for x in ctx.errors)
    print('Second parse passed',n)
    result=collections.defaultdict(list)
    def walk(s,canonical,full,keys):
        if s.keyword not in {'leaf','leaf-list','case','choice','container','list'}:return
        full+='/'+s.arg
        if s.keyword not in {'case','choice'}:canonical+='/'+s.arg
        if s.keyword=='list':
            keys=keys+[[s.arg,[x.arg for x in getattr(s,'i_key',[])]]]
        if s.keyword in {'leaf','leaf-list'}:
            if canonical not in wanted or not s.i_config:return
            status=s.search_one('status')
            status=status.arg if status else 'current'
            if status=='obsolete':return
            f=Path(s.pos.ref).name
            result[canonical].append({'file':f,'kind':s.keyword,'status':status,'schema_path':full,'line':s.pos.line,'list_keys':keys})
            return
        for c in s.i_children:walk(c,canonical,full,keys)
    for top in ctx.get_module('Cisco-IOS-XE-native').i_children:
        if top.arg=='native':walk(top,'','',[])
    assert set(result)==wanted and sum(map(len,result.values()))==81376
    return result
def trace(wanted,expected):
    batch=read(D/'manifest.json')
    assert batch['generator']==h(Path('trace_batches.py')) and len(batch['batches'])==20
    ids=set();prompts=set();groups=set();seen=set();files={};rev={}
    def key(x):return (x['file'],x['line'],x['schema_path'])
    for name,details in sorted(batch['batches'].items()):
        f=D/name
        assert h(f)==details['sha256']
        rows=list(map(json.loads,f.read_bytes().splitlines()))
        assert len(rows)==details['records']
        for z in rows:
            p=z['fact']['path']
            assert z['split']=='train' and z['family']=='path_meaning' and z['prompt'].splitlines()[1]==p
            assert z['id']==f'V372-PM-{len(ids)+1:06d}'
            assert z['fact']['task']=='declaration_trace' and g.extract_record_paths(z)==({p},set())
            assert p not in seen and p in wanted
            target=json.loads(z['completion'])
            assert list(target)==['definitions'] and target['definitions']==sorted(expected[p],key=key),z['id']
            assert len(z['source']['modules'])==len(target['definitions'])
            for d,s in zip(target['definitions'],z['source']['modules'],strict=True):
                a=d['file']
                if a not in files:
                    raw=(B/a).read_text(encoding='utf8')
                    files[a]=raw.splitlines()
                    rev[a]=re.findall(r'(?m)^\s*revision\s+"?([0-9-]{10})',raw)[0]
                line=files[a][d['line']-1].strip().split()
                assert line[0]==d['kind'] and line[1].strip('"{;')==p.rsplit('/',1)[1],z['id']
                assert s==dict(module=a[:-5],revision=rev[a],paths=[d['schema_path']])
            ids.add(z['id']);prompts.add(normalize(z['prompt']));groups.add(z['scenario_group']);seen.add(p)
        print('Checked',name,len(seen))
    assert len(ids)==len(prompts)==len(groups)==len(seen)==81254 and seen==wanted
    return ids,prompts,groups
def collision(keys):
    counts={}
    for split in g.SPLITS:
        count=0
        for f in g.split_files_for(P,split):
            if f.name=='train_v372_additions.jsonl':continue
            for line in f.open(encoding='utf8'):
                if not line.strip():continue
                r=json.loads(line);count+=1
                assert r.get('id') not in keys[0] and r.get('scenario_group') not in keys[2]
                assert normalize(str(r.get('prompt',''))) not in keys[1]
        counts[split]=count
    assert counts==read(Path('pinned.json'))['meta']['fingerprint']['split_counts']
    return counts
if __name__=='__main__':
    assert __debug__
    wanted=check_inputs()
    expected=independent(wanted)
    gc.collect()
    keys=trace(wanted,expected)
    del expected
    gc.collect()
    counts=collision(keys)
    audit=dict(inputs=counts,batches=20,definitions=81376,unique_new_paths=len(wanted),matched_old_prompts=0,matched_old_ids=0,matched_old_groups=0,manifest=h(D/'manifest.json'))
    print(audit)
    Path('verified-trace.json').write_text(json.dumps(audit,indent=2)+'\n',encoding='utf8')
