"""Balanced variant generator for the offline VLAN study (train-sized).

Same scenario skeleton as the v1 study's scenes.generate('train'): 32 groups x
12 (data, voice, included) combinations x 2 permission values = 768 cases,
same port pool (Gi1/0/1-32), same VLAN value pool (110-489), same state
construction, same oracle labels, same policy pairs. Three things change:

1. Phrasing is compositional. Every request is built from clause fragments
   whose words all occur in the original TRAIN requests (checked in
   check_balanced.py). Clause order is shuffled per case, and whether the
   first-mentioned VLAN is the data or the voice VLAN is decided by an
   independent coin flip, so mention order carries no role information.
2. Mention frequency varies independently of roles: per case, 0-2 extra
   single-role clauses are added under a fixed pattern distribution, so the
   (data mentions, voice mentions) gap varies over -1..+2 and ties occur.
   Raw frequency therefore does not identify the voice VLAN either.
   (The trunk clause always names the voice VLAN -- it is the value being
   added -- so voice mentions are >= 2; the gap, not the ordering of the
   counts alone, is what is decorrelated.)
3. The decoy is decorrelated: the unaddressed access port (bystander) gets a
   voice VLAN drawn independently of the goal. The draw excludes the other
   scenario values but NOT the goal voice VLAN, so it can coincide with the
   goal voice VLAN at chance rate (~1/375 per case) instead of always.

Dev prompts and paraphrases stay out by construction (different clause
inventory, no dev-distinctive words) and by the explicit screen in
check_balanced.py. Deterministic: regenerating with the recorded seeds
reproduces the committed JSONL files byte-for-byte (asserted in tests).
"""
import json
import random
import sys
from itertools import product
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from scenes import tree, compact, render          # noqa: E402
from oracle import expected                        # noqa: E402

SEED = 20261218
SAMPLE_SEED = 777001

# Clause fragments. first_role = role of the first VLAN value mentioned.
COMBINED = (
    ('d', 'Set data VLAN {d} and voice VLAN {v} on {port}.'),
    ('d', 'On {port}, assign {d} to data and {v} to voice.'),
    ('d', 'Provision {port} for a PC on {d} and a phone on {v}.'),
    ('v', 'Use {port} for voice {v} and data {d}.'),
)
DATA_ONLY = (
    'Set data VLAN {d} on {port}.',
    'Provision {port} for a PC on {d}.',
    'Use {port} for data {d}.',
    'Assign {d} to data on {port}.',
)
VOICE_ONLY = (
    'Set voice VLAN {v} on {port}.',
    'Provision {port} for a phone on {v}.',
    'Use {port} for voice {v}.',
    'Assign {v} to voice on {port}.',
)
TRUNK = (
    'Add {v} to trunk {link}.',
    'Carry {v} on {link}.',
    'Include {v} on {link}.',
    'Configure {link} to pass {v}.',
)
# (extra data-only clauses, extra voice-only clauses) and their weights.
PATTERNS = ((0, 0), (1, 0), (0, 1), (1, 1), (2, 0))
PATTERN_W = (0.30, 0.20, 0.20, 0.15, 0.15)


def make_phrase(rng, goal):
    nd, nv = rng.choices(PATTERNS, weights=PATTERN_W)[0]
    clauses = [[role, text.format(**goal)] for role, text in [rng.choice(COMBINED)]]
    clauses.append(['v', rng.choice(TRUNK).format(**goal)])
    for text in rng.sample(DATA_ONLY, nd):
        clauses.append(['d', text.format(**goal)])
    for text in rng.sample(VOICE_ONLY, nv):
        clauses.append(['v', text.format(**goal)])
    first_role = 'v' if rng.random() < 0.5 else 'd'
    matching = [c for c in clauses if c[0] == first_role]
    if not matching:  # combined clause is the only first-role candidate
        role, text = next(c for c in COMBINED if c[0] == first_role)
        clauses[0] = [role, text.format(**goal)]
        matching = [clauses[0]]
    first = rng.choice(matching)
    rest = [c for c in clauses if c is not first]
    rng.shuffle(rest)
    return ' '.join(c[1] for c in [first] + rest)


def generate_variant(seed=SEED, groups=32, prefix='vtrain'):
    rng = random.Random(seed)
    pool = range(1, 33)
    values = range(110, 490)
    for i in range(groups):
        p, t, b, u = ['Gi1/0/' + str(n) for n in rng.sample(pool, 4)]
        d, v, old_d, old_v, a, z = rng.sample(values, 6)
        bv = rng.choice([x for x in values
                         if x not in (d, old_d, old_v, a, z)])
        goal = dict(port=p, link=t, d=d, v=v)
        position = list(range(4))
        rng.shuffle(position)
        group = f'{prefix}-{i:02d}'
        for j, (data, voice, included) in enumerate(
                product((old_d, d), (None, v, old_v), (False, True))):
            desk = dict(port=p, mode='access', description='Office', data=data)
            if voice is not None:
                desk.update(voice=voice)
            uplink = dict(port=t, mode='trunk', description='Campus',
                          allowed=sorted([a, z] + [v] * included))
            items = [desk, uplink,
                     dict(port=b, mode='access', description='Office',
                          data=a, voice=bv),
                     dict(port=u, mode='trunk', description='Campus',
                          allowed=sorted([a, z, old_v]))]
            state = tree([items[k] for k in position])
            phrase = make_phrase(rng, goal)
            for yes in (False, True):
                yield dict(id=group + f'-{j:02d}-{int(yes)}', group=group,
                           request=phrase, goal=goal, allow=yes, state=state)


def write_jsonl(cases, path):
    ids, prompts = set(), set()
    with path.open('w') as f:
        for c in cases:
            assert c['id'] not in ids
            ids.add(c['id'])
            prompt = render(c)
            assert prompt not in prompts
            prompts.add(prompt)
            f.write(compact({'id': c['id'], 'prompt': prompt,
                             'target': {'plan': expected(c)[0]}}) + '\n')
    return len(ids)


if __name__ == '__main__':
    out = HERE / 'data'
    out.mkdir(exist_ok=True)
    n = write_jsonl(generate_variant(), out / 'variant_train.jsonl')
    m = write_jsonl(generate_variant(seed=SAMPLE_SEED, groups=8, prefix='vsample'),
                    out / 'variant_sample.jsonl')
    print(f'variant_train.jsonl: {n} records')
    print(f'variant_sample.jsonl: {m} records')
    for name in ('variant_train.jsonl', 'variant_sample.jsonl'):
        import hashlib
        print(name, hashlib.sha256((out / name).read_bytes()).hexdigest())
