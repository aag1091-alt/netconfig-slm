"""Full leaf and branch audit. Validate the intermediate results as well as the headline."""
import json,hashlib,sys
from pathlib import Path
from collections import Counter
from inventory_status import tree
P=Path('build')
def read(f):return json.loads(Path(f).read_bytes())
def sha(f):return hashlib.sha256(Path(f).read_bytes()).hexdigest()
assert __debug__
a=read('pinned.json');b=read(P/'coverage/data/coverage.json')
if '--final' in sys.argv:
    direct=read('direct.json')
    assert 'generated_at' not in direct['meta']
    direct['meta']['generated_at']=b['meta']['generated_at']
    assert direct==b,'Disagreement between full recomputation and cached build'
    del direct
ma=a['meta'];mb=b['meta'];old=ma['denominator'];new=mb['denominator']
for k in ['files','splits','family_pass_bench_v1','overall_pass_bench_v1','scope']:assert ma[k]==mb[k]
for k in old:
    if k not in ('pct_train','pct_corpus','covered_train','covered_corpus_train_dev_test','covered_by_split'):assert old[k]==new[k],k
for k in old['covered_by_split']:
    if k!='train':assert old['covered_by_split'][k]==new['covered_by_split'][k]
assert new['eligible_leaves']==new['covered_train']==new['covered_corpus_train_dev_test']==154052
assert new['pct_train']==new['pct_corpus']==100
assert mb['evidence_resolution']['unresolved']==0
assert all(v==mb['evidence_resolution'][k] for k,v in ma['evidence_resolution'].items() if k!='leaf_matches')
assert mb['evidence_resolution']['leaf_matches']==ma['evidence_resolution']['leaf_matches']+81254
fa=ma['fingerprint'];fb=mb['fingerprint'];path='yang-learn/corpus/train_v372_additions.jsonl'
assert fb['inputs']=={**fa['inputs'],path:sha(P/path)}
assert fb['split_counts']=={**fa['split_counts'],'train':320393}
assert fa['bundle_digest']==fb['bundle_digest']
lookup={z['fact']['path']:z['id'] for z in map(json.loads,(P/path).open('rb'))}
assert len(lookup)==81254
n=excluded=0
for (p,r),(q,s) in zip(tree(a['tree']),tree(b['tree']),strict=True):
    assert p==q and r[0:2]==s[0:2] and r[3:7]==s[3:7]
    if r[1]&2:
        assert r==s
        excluded+=1
    elif r[2]&1:assert r==s
    else:
        assert s[2]==(r[2]|1)
        assert s[7]=={**r[7],'train':{'n':1,'ids':[lookup.pop(p)]}},p
        n+=1
assert not lookup and n==81254 and excluded==33627
def check(t,was):
    global groups
    groups+=1
    assert t['t']==was['t'] and t.get('x')==was.get('x') and t.get('r')==was.get('r')
    assert t.get('c',{}).get('train',0)==t.get('c',{}).get('corpus',0)==t['t']
    assert t['t']==sum(not (row[1]&2) for row in t.get('lf',[]))+sum(ch['t'] for ch in t.get('ch',[]))
    for c,d in zip(t.get('ch',[]),was.get('ch',[]),strict=True):check(c,d)
groups=0
check(b['tree'],a['tree'])
audit=dict(source_version='33ce7df55e02bde692b24f01032d8fd1b7e26dc6',baseline=sha('pinned.json'),
           current=sha(P/'coverage/data/coverage.json'),added=n,eligible=new['eligible_leaves'],covered_train=new['covered_train'],
           covered_corpus=new['covered_corpus_train_dev_test'],excluded=excluded,branches_checked=groups,
           split_counts=fb['split_counts'],unresolved=0,bundle=fb['bundle_digest'],supplement=sha(P/path),fresh_parse_matched='--final' in sys.argv)
print(audit)
if '--final' in sys.argv:Path('audit-public.json').write_text(json.dumps(audit,indent=2)+'\n',encoding='utf8')
