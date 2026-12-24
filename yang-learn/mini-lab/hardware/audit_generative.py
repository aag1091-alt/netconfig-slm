"""Check the saved prompted-generation results and the edit timings. No model needed.
Usage: audit_generative.py MINI_LAB [RESULT.json ...]

With no result files, audits every hardware/results/generative_*.json and power_sweep_edits.json.
For each generation file and its RESULT_cases.csv.gz it regenerates every case, then fails if a case
is missing, repeated or unexpected for any set, example condition and decoder present in the file,
if rescoring a saved reply gives a different plan, decision or flag, if a `matched` reply is not one
of the legal plans for its request, or if a total differs. It then prints the per-seed counts,
protected-object changes and time medians quoted in the paper. For the timing file it recomputes
every median from the individual requests and the agreement count.
"""
import csv, gzip, json, statistics as st, sys
from collections import Counter, defaultdict
from pathlib import Path

LAB = Path(sys.argv[1])
sys.argv[1:] = [str(LAB)] + sys.argv[2:]  # scale_eval reads the folder from argv[1]
sys.path[:0] = [str(LAB / 'code'), str(LAB / 'hardware')]
import generative_baseline as gb
import make, photos, score as score_net, score_photos, stress, scale_eval

DOMAINS = {'net': (make, score_net.SPEC), 'photo': (photos, score_photos.SPEC)}
FLAGS = ('strict', 'roles_correct', 'wrong_preview', 'changed_protected')


def cases(dom, name):
    mod = DOMAINS[dom][0]
    if name == 'base':
        return {(0, r['id']): r for r in mod.load() if r['group'] != 'train'}
    if name == 'followup':
        return {(0, r['id']): r for r in stress.render(mod)}
    return {(seed, r['id']): r for seed in scale_eval.SEEDS[dom] for r in scale_eval.gen(mod, seed)}


def audit(path):
    published = json.loads(path.read_text())['totals']
    with gzip.open(path.with_name(path.stem + '_cases.csv.gz'), 'rt', newline='') as f:
        records = list(csv.DictReader(f))
    want, seen = {}, Counter()
    for dom, name, kind, decoder in {(q['domain'], q['set'], q['shots'], q['decoder']) for q in records}:
        for key, r in cases(dom, name).items():
            want[(dom, name, kind, decoder) + key] = r
    totals = defaultdict(lambda: defaultdict(int))
    for q in records:
        key = (q['domain'], q['set'], q['shots'], q['decoder'], int(q['seed']), q['case'])
        assert key in want, f'unexpected record {key}'
        seen[key] += 1
        r, (mod, task) = want[key], DOMAINS[q['domain']]
        assert q['phrases'] == r['group'], key
        s = gb.score(task, r, q['reply'])
        assert gb.dumps(s['plan']) == q['plan'] and s['decision'] == q['decision'], key
        for name in FLAGS:
            assert s[name] == int(q[name]), (key, name)
        if q['decoder'] == 'matched':
            assert q['reply'] in gb.legal_plans(q['domain'], mod, r), key
        group = 'followup' if q['phrases'].startswith('style') else q['phrases']
        t = totals['/'.join((q['domain'], q['set'], q['seed'], q['shots'], q['decoder'], group))]
        for name in FLAGS:
            t[name] += s[name]
        t['rejected'] += s['decision'] == 'reject'
        t['n'] += 1
    repeated = [k for k, n in seen.items() if n > 1]
    assert not repeated, f'{len(repeated)} repeated records, for example {repeated[0]}'
    missing = want.keys() - seen.keys()
    assert not missing, f'{len(missing)} records missing, for example {min(missing)}'
    assert {k: dict(v) for k, v in totals.items()} == published, 'totals differ from the saved JSON'
    print(f'PASS {path.name}: {len(records)} records')
    by = defaultdict(list)
    for key, t in sorted(totals.items()):
        dom, name, seed, kind, decoder, group = key.split('/')
        by[dom, name, kind, decoder, group].append(t)
    for (dom, name, kind, decoder, group), ts in sorted(by.items()):
        strict = [t['strict'] for t in ts]
        line = f'  {dom} {name} {kind} {decoder} {group}: strict '
        if len(ts) == 1:
            line += f"{strict[0]}/{ts[0]['n']}, protected changed {ts[0]['changed_protected']}, wrong previews {ts[0]['wrong_preview']}"
        else:
            line += (f"mean {st.mean(strict):.1f}/{ts[0]['n']} (range {min(strict)} to {max(strict)}) over {len(ts)} seeds, "
                     f"protected changed {st.mean(t['changed_protected'] for t in ts):.1f}, wrong previews {st.mean(t['wrong_preview'] for t in ts):.1f}")
        print(line)
    time = defaultdict(list)
    for q in records:
        time[q['domain'], q['decoder']].append(float(q['seconds']))
    for (dom, decoder), v in sorted(time.items()):
        print(f'  seconds per plan, {dom} {decoder}: median {st.median(v):.3f} over {len(v)} requests')
    if any(k[1] == 'seeds' and k[3] == 'copy' for k in want):
        reuse = Counter()
        for q in records:
            if q['domain'] == 'net' and q['decoder'] == 'copy' and q['phrases'].startswith('style'):
                p = json.loads(q['plan'])
                a = p['port'] == p['protected']
                b = 'data' in p['goals'] and p['goals'].get('data') == p['goals'].get('voice')
                reuse.update(n=1, port=a, vlan=b, either=a or b)
        print(f"  switch follow-up, copy decoder: {reuse['port']} plans reuse a port, {reuse['vlan']} reuse a VLAN, {reuse['either']} either, of {reuse['n']}")


def audit_sweep(path):
    blocks = json.loads(path.read_text())
    pooled, n, agree = defaultdict(list), 0, 0
    for b in blocks:
        for sample, v in b['samples'].items():
            sec = [q['seconds'] for q in v['requests']]
            assert len(sec) == v['n'] and abs(st.median(sec) - v['median_s']) < 1e-9, (b['mode'], b['config'], sample)
            assert all(q['changed'] == (sample == 'edit') for q in v['requests'])
            pooled[b['config'], b['mode'], sample] += sec
            n += len(sec)
            agree += sum(q['agrees_with_batch'] for q in v['requests'])
            assert sum(q['matches_reference'] for q in v['requests']) == v['strict']
    print(f'PASS {path.name}: {n} requests, {agree} agree with the saved batch')
    for config, mode in sorted({k[:2] for k in pooled}):
        e, u = st.median(pooled[config, mode, 'edit']), st.median(pooled[config, mode, 'unchanged'])
        print(f"  {config} {mode}: edit median {e:.4f} s, unchanged {u:.4f} s, edit {'lower' if e < u else 'not lower'}")
        if config.endswith('warm'):
            assert e < u, 'the paper says edits have the lower median in every resident configuration'


def main():
    results = LAB / 'hardware' / 'results'
    paths = [Path(p) for p in sys.argv[2:]] or sorted(results.glob('generative_*.json')) + [results / 'power_sweep_edits.json']
    for path in paths:
        (audit_sweep if path.name.startswith('power_sweep') else audit)(path)


if __name__ == '__main__':
    main()
