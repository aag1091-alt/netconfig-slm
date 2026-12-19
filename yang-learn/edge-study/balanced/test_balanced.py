"""Task 3 tests for the balanced variant. Run: python3 -m unittest test_balanced -v

(a) role-swap controls: swapping the data/voice roles of a case (goal values
    exchanged, desk data/voice fields exchanged, trunk membership of the old
    voice value moved to the new voice value, permission set to allowed)
    swaps plan bits 1<->2, leaves bit 4 and the end state otherwise identical.
(b) no partial edits: every variant target is a complete plan in 0..8,
    applying it reaches exactly the oracle end state, removing any single
    bit from a sub-8 plan no longer reaches it, and plan 8 changes nothing.
(c) unchanged unrelated fields: the oracle end state differs from the start
    state only in the desk port's data/voice and the goal trunk's allowed
    list; every other row and field is identical.
(d) shortcut degradation: the positional solver scores 192/192 on the
    original dev set (sanity) but far below perfect on the variant
    dev-style sample and on the variant train set.
(e) policy pairs: dev has 96 pairs = 32 change + 64 invariant (the claim
    under test), train has 384 = 128 + 256, the variant preserves both the
    counts and the flip condition (a pair flips iff a voice conflict exists),
    and the variant's plan distribution equals the original train's.
(f) determinism: regenerating the variant files reproduces the committed
    digests byte-for-byte.
"""
import hashlib
import json
import sys
import unittest
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
sys.path.insert(0, str(HERE))
from scenes import project, tree                       # noqa: E402
from oracle import expected                             # noqa: E402
from check import apply                                 # noqa: E402
import positional                                       # noqa: E402
from generate_balanced import generate_variant, SEED, SAMPLE_SEED  # noqa: E402
from shortcut_analysis import load_verified             # noqa: E402

VARIANT = list(generate_variant())
SAMPLE = list(generate_variant(seed=SAMPLE_SEED, groups=8, prefix='vsample'))
TRAIN_CASES, TRAIN_RECS = load_verified('train')
DEV_CASES, DEV_RECS = load_verified('dev')


def swap_bits(plan):
    return (plan & 4) | ((plan & 1) << 1) | ((plan & 2) >> 1)


def transform_rows(rows, goal):
    out = []
    for r in rows:
        r = dict(r)
        if r['port'] == goal['port']:
            new = {'port': r['port'], 'description': r['description'],
                   'mode': r['mode']}
            if 'voice' in r:
                new['data'] = r['voice']
            if 'data' in r:
                new['voice'] = r['data']
            r = new
        elif r['port'] == goal['link'] and 'allowed' in r:
            r['allowed'] = sorted(goal['d'] if x == goal['v'] else x
                                  for x in r['allowed'])
        out.append(r)
    return out


def swapped_case(case):
    g = case['goal']
    return {'goal': {'port': g['port'], 'link': g['link'],
                     'd': g['v'], 'v': g['d']},
            'allow': True,
            'state': tree(transform_rows(project(case['state']), g))}


class TestRoleSwap(unittest.TestCase):
    def test_role_swap_controls(self):
        bad = []
        for c in VARIANT:
            twin = {**c, 'allow': True}
            p1, e1 = expected(twin)
            sc = swapped_case(c)
            p2, e2 = expected(sc)
            if p2 != swap_bits(p1):
                bad.append((c['id'], p1, p2))
            elif project(e2) != transform_rows(project(e1), c['goal']):
                bad.append((c['id'], 'end-state mismatch'))
        print(f'role-swap: {len(VARIANT) - len(bad)}/{len(VARIANT)} case pairs passed')
        self.assertEqual(bad, [])


class TestNoPartialEdits(unittest.TestCase):
    def test_no_partial_edits(self):
        bad = []
        for c in VARIANT:
            target, end = expected(c)
            if type(target) is not int or target not in range(9):
                bad.append((c['id'], 'target not a complete plan 0..8'))
                continue
            if apply(c, target) != end:
                bad.append((c['id'], 'apply(target) != oracle end state'))
            if target == 8 and end != c['state']:
                bad.append((c['id'], 'plan 8 changed the state'))
            for bit in (1, 2, 4):
                if target < 8 and bit & target and apply(c, target - bit) == end:
                    bad.append((c['id'], f'plan {target} not minimal: bit {bit} free'))
        print(f'no-partial-edits: {len(VARIANT)} cases, {len(bad)} violations')
        self.assertEqual(bad, [])


class TestUnrelatedFields(unittest.TestCase):
    def test_unrelated_fields_unchanged(self):
        bad = []
        for c in VARIANT:
            _, end = expected(c)
            start_rows = {r['port']: r for r in project(c['state'])}
            end_rows = {r['port']: r for r in project(end)}
            if set(start_rows) != set(end_rows):
                bad.append((c['id'], 'port set changed'))
                continue
            for port, s in start_rows.items():
                e = end_rows[port]
                if port == c['goal']['port']:
                    if ({k: v for k, v in s.items() if k not in ('data', 'voice')}
                            != {k: v for k, v in e.items()
                                if k not in ('data', 'voice')}):
                        bad.append((c['id'], 'desk non-VLAN field changed'))
                elif port == c['goal']['link']:
                    if ({k: v for k, v in s.items() if k != 'allowed'}
                            != {k: v for k, v in e.items() if k != 'allowed'}):
                        bad.append((c['id'], 'trunk non-allowed field changed'))
                elif s != e:
                    bad.append((c['id'], f'unrelated port {port} changed'))
        print(f'unrelated-fields: {len(VARIANT)} cases, {len(bad)} violations')
        self.assertEqual(bad, [])


class TestShortcutDegradation(unittest.TestCase):
    def score(self, cases, recs=None):
        hits = 0
        for c in cases:
            prompt = recs[c['id']]['prompt'] if recs else None
            if prompt is None:
                from scenes import render
                prompt = render(c)
            target = recs[c['id']]['target']['plan'] if recs else expected(c)[0]
            hits += positional.solve(prompt) == target
        return hits

    def test_shortcut_degradation(self):
        dev = self.score(DEV_CASES, DEV_RECS)
        sample = self.score(SAMPLE)
        train = self.score(VARIANT)
        print(f'positional solver: dev {dev}/192, variant sample {sample}/192, '
              f'variant train {train}/768')
        self.assertEqual(dev, 192)          # sanity: solver is the claimed shortcut
        self.assertLess(sample, 144)        # far below perfect on variant sample
        self.assertLess(train, 576)         # and on the variant train set


class TestPolicyPairs(unittest.TestCase):
    @staticmethod
    def pairs(cases, target_of):
        grouped = defaultdict(list)
        for c in cases:
            grouped[(json.dumps(c['state'], sort_keys=True),
                     c['request'])].append((c, target_of(c)))
        return grouped

    @staticmethod
    def conflict(case):
        rows = {r['port']: r for r in project(case['state'])}
        desk = rows[case['goal']['port']]
        return 'voice' in desk and desk['voice'] != case['goal']['v']

    def check_split(self, cases, target_of, want_pairs, want_flips):
        grouped = self.pairs(cases, target_of)
        self.assertEqual(len(grouped), want_pairs)
        flips = 0
        for members in grouped.values():
            self.assertEqual(len(members), 2)
            (c1, t1), (c2, t2) = members
            self.assertEqual({c1['allow'], c2['allow']}, {False, True})
            flipped = t1 != t2
            self.assertEqual(flipped, self.conflict(c1))
            if flipped:
                self.assertEqual({t1, t2} & {8}, {8})
            flips += flipped
        self.assertEqual(flips, want_flips)
        return flips

    def test_policy_pairs(self):
        dev_flips = self.check_split(
            DEV_CASES, lambda c: DEV_RECS[c['id']]['target']['plan'], 96, 32)
        train_flips = self.check_split(
            TRAIN_CASES, lambda c: TRAIN_RECS[c['id']]['target']['plan'], 384, 128)
        var_flips = self.check_split(
            VARIANT, lambda c: expected(c)[0], 384, 128)
        print(f'policy pairs: dev {dev_flips} change / {96 - dev_flips} invariant; '
              f'train {train_flips}/{384 - train_flips}; '
              f'variant {var_flips}/{384 - var_flips}')
        self.assertEqual(Counter(expected(c)[0] for c in VARIANT),
                         Counter(TRAIN_RECS[c['id']]['target']['plan']
                                 for c in TRAIN_CASES))


class TestDeterminism(unittest.TestCase):
    def test_regeneration_reproduces_files(self):
        from generate_balanced import write_jsonl
        import tempfile
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / 'regen.jsonl'
            write_jsonl(generate_variant(), p)
            regen = hashlib.sha256(p.read_bytes()).hexdigest()
        committed = hashlib.sha256(
            (HERE / 'data' / 'variant_train.jsonl').read_bytes()).hexdigest()
        print(f'regeneration digest match: {regen == committed}')
        self.assertEqual(regen, committed)


if __name__ == '__main__':
    unittest.main(verbosity=2)
