"""Rebuild a separate supplemental corpus. Never modify the pinned checkout."""
from pathlib import Path
import json,hashlib,os,shutil
P=Path('source')
Q=Path('build')
def read(p):return json.loads(p.read_bytes())
def hashfile(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def main():
    assert __debug__
    old=read(Path('pinned.json'))['meta']['fingerprint']
    a=read(Path('verified-trace.json'))
    m=Path('trace-batches/manifest.json')
    assert a['manifest']==hashfile(m) and a['unique_new_paths']==81254
    assert a['matched_old_prompts']==a['matched_old_groups']==a['matched_old_ids']==0
    assert a['inputs']==old['split_counts'] and read(m)['generator']==hashfile(Path('trace_batches.py'))
    for name,h in old['inputs'].items():
        src=P/name;dest=Q/name
        assert hashfile(src)==h
        dest.parent.mkdir(parents=True,exist_ok=True)
        if not dest.exists():shutil.copyfile(src,dest)
        assert hashfile(dest)==h
    src=P/'coverage/generate_coverage.py'
    assert hashfile(src)==old['generator_sha256']
    s=src.read_text(encoding='utf8')
    for label,new in [('through v371','through v371 + v372 structural supplement'),
                      ('v2-v371 additions','v2-v371 additions and v372 source-trace exercises')]:
        assert label in s
        s=s.replace(label,new)
    # Only change descriptive literals. The scoring rules and file selection stay identical.
    (Q/'coverage/generate_coverage.py').write_bytes(s.encode('utf8'))
    shutil.copyfile(P/'coverage/check_freshness.py',Q/'coverage/check_freshness.py')
    target=Q/'yang-learn/corpus/train_v372_additions.jsonl'
    t=target.with_suffix('.partial')
    with t.open('wb') as out:
        for f,z in sorted(read(m)['batches'].items()):
            p=m.parent/f
            assert hashfile(p)==z['sha256']
            out.write(p.read_bytes())
    os.replace(t,target)
    print('Supplement',hashfile(target),target.stat().st_size)
if __name__=='__main__':main()
