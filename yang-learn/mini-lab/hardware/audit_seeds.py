"""Rebuild the ten-seed totals from the per-case records. No model needed.
Usage: audit_seeds.py MINI_LAB SCALE_EVAL.json SCALE_EVAL_cases.csv.gz

Regenerates every scene from its seed, then fails if a case is missing, repeated or unexpected,
if a decision or flag does not follow from the recorded prediction, or if a total differs.
"""
import json, math, statistics as st, sys
import scale_eval as se


def check(records, published):
    want = {}
    for dom, (mod, task, _) in se.DOMAINS.items():
        w = se.heads(dom)
        for seed in se.SEEDS[dom]:
            for r in se.gen(mod, seed):
                for training in ('one', 'four'):
                    for method in ('raw', 'schema', 'local'):
                        want[dom, seed, r['id'], training, method] = (r, task, w[training])
    seen = set()
    for q in records:
        key = tuple(q[k] for k in ('domain', 'seed', 'case', 'training', 'method'))
        assert key in want, f'unexpected record {key}'
        assert key not in seen, f'repeated record {key}'
        seen.add(key)
        r, task, w = want[key]
        assert q['phrases'] == r['group'], key
        try:
            decision, after, _ = task.compile(r['state'], r['allow'], q['prediction']) if q['prediction'] else ('reject', r['state'], '')
        except (ValueError, KeyError):
            decision, after = 'reject', r['state']
        strict = q['prediction'] == dict(port=r['target'], protected=r['protected'], goals=r['goals']) \
            and decision == r['decision'] and after == r['expected']
        assert q['decision'] == decision, key
        assert q['strict'] == int(strict), key
        assert q['wrong_preview'] == int(decision == 'edit' and after != r['expected']), key
        if q['method'] == 'local':
            assert math.isclose(q['tie_expectation'], se.expected_local(task, r, w), abs_tol=1e-9), key
        else:
            assert q['tie_expectation'] is None, key
    missing = want.keys() - seen
    assert not missing, f'{len(missing)} records missing, for example {min(missing)}'
    rebuilt = se.totals(records)
    assert rebuilt.keys() == published.keys(), 'different seeds'
    for seed, by_training in published.items():
        for training, by_method in by_training.items():
            for method, groups in by_method.items():
                for group, value in groups.items():
                    got = rebuilt[seed][training][method].get(group, 0)
                    assert math.isclose(got, value, abs_tol=1e-6), (seed, training, method, group, got, value)
    return len(seen)


def paired(published, dom, baseline):
    """Model minus lexical control on the four new phrase sets, four-wording training."""
    d = [published[f'{dom}-{s}']['four']['schema']['stress'] - published[f'{dom}-{s}']['four'][baseline]['stress'] for s in se.SEEDS[dom]]
    half = 2.262157 * st.stdev(d) / math.sqrt(len(d))  # Student t, 9 degrees of freedom, 97.5th percentile
    return f'{dom} model - {baseline}: mean {st.mean(d):+.1f}/192, 95% interval {st.mean(d) - half:+.1f} to {st.mean(d) + half:+.1f}, model ahead on {sum(x > 0 for x in d)}/10'


if __name__ == '__main__':
    published = json.load(open(sys.argv[2]))['seeds']
    records = list(se.read_cases(sys.argv[3]))
    print('PASS', check(records, published), 'records')
    for dom in se.DOMAINS:
        for baseline in ('local_expected', 'local'):
            print(paired(published, dom, baseline))
    for broken, why in [(records[1:], 'missing'), (records + records[:1], 'repeated')]:
        try:
            check(broken, published)
        except AssertionError as e:
            assert why in str(e)
        else:
            raise SystemExit(f'the audit accepted {why} records')
