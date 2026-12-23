"""Rebuild v12 source from the verified public Mini runner. Copies no weights."""
import hashlib
import json
from pathlib import Path
import sys

def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def swap(text, old, new):
    assert text.count(old)==1, old
    return text.replace(old, new)


def prepare(src,out):
    idx=src/'mini-index.json'
    assert sha(idx)=='e2ffd6f0aab3581f897e0fe3b1d757cec31676d31e1c824a58d8833d7a6265aa'
    recipe=json.loads(idx.read_bytes())
    out.mkdir(exist_ok=True)
    for name,checksum in recipe['runtime'].items():
        assert sha(src/name)==checksum
        (out/name).write_bytes((src/name).read_bytes())
    (out/'preprocess.py').write_bytes(Path(__file__).with_name('preprocess.py').read_bytes())
    p=out/'language.py'
    s=swap(p.read_text('utf8'),'assert len(set(VOC))','from preprocess import SYMBOLS, symbols\nVOC.extend(SYMBOLS)\nassert len(set(VOC))')
    s=s[:s.index('def switch_ids(')]+'''def switch_ids(s,target):
 return symbols(s,target,PORT,short_name,SW,encode)
'''
    p.write_bytes(s.encode())
    p=out/'skills_c.py'
    s=swap(p.read_text('utf8'),'def extract(s):','from preprocess import alternatives, stop_scope\nforms=alternatives(PAT,V)\ndef extract(s):')
    s=swap(s,' return hits[0] if len(hits)==1 else None',''' for rx,order in forms:
  for m in rx.finditer(s):
   target,kind,new=(m.groups()[i] for i in order)
   hits.append((short_name(target),'voice' if kind.lower()=='voice' else 'access',None,new))
 return hits[0] if len(hits)==1 else None''')
    before=next(line for line in s.splitlines() if line.endswith("):return 'cancel'"))
    s=swap(s,before," stop=stop_scope(text,target,PORT,short_name)\n if stop:return stop")
    p.write_bytes(s.encode())
    p=out/'revision_c.py'
    s=swap(p.read_text('utf8'),"primary[0]+' '+s","primary[0]+(' directiveboundary '+s if s else '')")
    p.write_bytes(s.encode())
    p=out/'engine.py'
    s=swap(p.read_text('utf8'),"Mini(1024,*cfg['shape'],512)","Mini(cfg.get('vocab',1024),*cfg['shape'],cfg.get('ctx',512))")
    s=swap(s,'if base_response is None:',"if self.cfg.get('vocab',1024)!=1024:return self._json('unsupported',None)\n        if base_response is None:")
    s=swap(s,'build="07-1M"','build="5M"')
    s=swap(s,"else '1M').draft","else '5M').draft")
    p.write_bytes(s.encode())
    print('Rebuilt input runtime. Base, model code, decision labels and compiler unchanged.')

if __name__=='__main__':
    prepare(Path(sys.argv[1]),Path(sys.argv[2]))
