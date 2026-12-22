from pathlib import Path
import json,collections,hashlib
def tree(t,path=''):
    p=path+'/'+t['n'] if t['n'] else path
    for row in t.get('lf',[]):yield p+'/'+row[0],row
    for c in t.get('ch',[]):yield from tree(c,p)
if __name__=='__main__':
    j=json.loads(Path('pinned.json').read_bytes())
    x={p:r for p,r in tree(j['tree']) if not r[1]&2}
    assert len(x)==154052
    missing={p:r for p,r in x.items() if not r[2]&1}
    assert len(missing)==81254
    print('train missing',len(missing),'corpus missing',sum(not r[2]&7 for r in missing.values()),'new paths no evidence',sum(not r[2] for r in missing.values()))
    print('gaps by area',collections.Counter(p.split('/')[2] for p in missing).most_common(8))
    print('flags and priority',collections.Counter(r[1] for r in missing.values()),collections.Counter(r[4] for r in missing.values()))
    print('first gaps',list(missing)[:3])
    print('pin',hashlib.sha256(Path('pinned.json').read_bytes()).hexdigest(),'meta',j['meta']['provenance']['tool'])
    with open('gaps.txt','w',encoding='utf-8',newline='\n') as f:f.writelines(p+'\n' for p in sorted(missing))
