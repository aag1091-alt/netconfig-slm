"""Task 1: verify or refute the positional shortcut on the v1 study data.

- Scores the positional solver (positional.solve) on dev and train.
- Measures, per split: first-mentioned-VLAN == goal voice VLAN rate.
- Measures the decoy correlation: the unaddressed access port (bystander)
  carries voice == goal v. Reports the match rate and the Pearson correlation
  between the bystander's voice value and the goal voice value, plus (for
  contrast) the Pearson correlation between the bystander's port index and
  the goal voice value.

Ground truth (goal/state) is recovered by regenerating the study's own cases
with scenes.generate and matching records by id; every regenerated prompt and
target is asserted equal to the committed JSONL record, so the analysis runs
on exactly the frozen data. Writes results_shortcut.json.
"""
import json
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
sys.path.insert(0, str(HERE))
from scenes import generate, project, render          # noqa: E402
from oracle import expected                            # noqa: E402
import positional                                      # noqa: E402


def pearson(xs, ys):
    n = len(xs)
    mx, my = sum(xs) / n, sum(ys) / n
    cov = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    vx = sum((x - mx) ** 2 for x in xs)
    vy = sum((y - my) ** 2 for y in ys)
    return cov / (vx * vy) ** 0.5 if vx and vy else float('nan')


def load_verified(split):
    recs = {}
    path = HERE.parent / 'data' / f'{split}.jsonl'
    for line in path.read_text().splitlines():
        r = json.loads(line)
        recs[r['id']] = r
    cases = list(generate(split))
    assert len(cases) == len(recs), (split, len(cases), len(recs))
    for c in cases:
        r = recs[c['id']]
        assert render(c) == r['prompt'], c['id']
        assert expected(c)[0] == r['target']['plan'], c['id']
    return cases, recs


def bystander(case):
    rows = project(case['state'])
    return next(r for r in rows
                if r['mode'] == 'access' and r['port'] != case['goal']['port'])


def analyse(split):
    cases, recs = load_verified(split)
    solved = sum(positional.solve(recs[c['id']]['prompt']) == recs[c['id']]['target']['plan']
                 for c in cases)
    first_voice = sum(positional.first_mention_is_voice(c['request'], c['goal']['v'])
                      for c in cases)
    bys = [bystander(c) for c in cases]
    match = sum(b['voice'] == c['goal']['v'] for b, c in zip(bys, cases))
    return {
        'cases': len(cases),
        'positional_solver_correct': solved,
        'positional_solver_accuracy': solved / len(cases),
        'first_mentioned_vlan_is_voice': first_voice,
        'first_mentioned_vlan_is_voice_rate': first_voice / len(cases),
        'decoy_voice_equals_goal_voice': match,
        'decoy_voice_equals_goal_voice_rate': match / len(cases),
        'pearson_decoy_voice_value_vs_goal_voice': pearson(
            [b['voice'] for b in bys], [c['goal']['v'] for c in cases]),
        'pearson_decoy_port_index_vs_goal_voice': pearson(
            [int(b['port'].split('/')[-1]) for b in bys], [c['goal']['v'] for c in cases]),
        'plan_distribution': dict(sorted(Counter(
            recs[c['id']]['target']['plan'] for c in cases).items())),
    }


if __name__ == '__main__':
    out = {split: analyse(split) for split in ('dev', 'train')}
    (HERE / 'results_shortcut.json').write_text(json.dumps(out, indent=2) + '\n')
    print(json.dumps(out, indent=2))
