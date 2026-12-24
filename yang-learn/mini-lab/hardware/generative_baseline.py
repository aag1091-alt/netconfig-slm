"""Prompted-generation baseline: the same SmolLM2-135M model writes the plan itself.

The model sees the same prompt as the role heads (state, permission, request, instructions),
after K solved examples drawn from the same synthetic training rows. Its JSON plan goes through
the same compiler and strict scorer. Three decoders:
  free    no constraint; the first JSON object in the reply is parsed
  schema  JSON constrained to the plan's types (llama.cpp grammar from a JSON Schema)
  copy    as schema, and every value must be a literal found in the request by the same
          candidate expression the role heads use
  matched the reply must be one of the plans the typed decoder of the role heads could output:
          each literal is used once within its type (two ports, two VLAN numbers), a quoted label
          and an explicit enable or disable have their only legal role. Built from the request
          spans alone, never from the reference.
Shots come from the one-clause training rows ("one") or the four-clause rows ("four").
No weights are trained. Greedy decoding.

Usage: generative_baseline.py MINI_LAB SERVER_URL[,SERVER_URL...] OUT.json [--sets base,followup,seeds]
           [--decoders free,schema,copy,matched] [--shots one,four] [--limit N]
Each server is a llama-server started without --embeddings, for example
    llama-server -m SmolLM2-135M-Instruct-Q4_K_M.gguf -c 4096 -t 4 -np 1 --port 8201
Writes OUT.json (totals) and OUT_cases.csv.gz (one row per generated plan).
"""
import argparse, csv, gzip, io, json, random, sys, time, urllib.request
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

SYSTEM = {
    'net': 'You turn a switch port request into a JSON plan. Reply with JSON only. "port" is the interface to change, '
           '"protected" is the interface that must stay unchanged, and "goals" holds each requested setting: '
           'data and voice VLAN numbers, description, and enabled (true or false).',
    'photo': 'You turn a photo catalog request into a JSON plan. Reply with JSON only. "port" is the image to change, '
             '"protected" is the image that must stay unchanged, and "goals" holds the album to add and the star rating.'}
ORDER = {'net': ('data', 'voice', 'description', 'enabled'), 'photo': ('album', 'rating')}
SHOTS = {'net': 6, 'photo': 4}
FIELDS = ('domain', 'set', 'seed', 'case', 'phrases', 'shots', 'decoder', 'reply', 'plan', 'decision', 'roles_correct',
          'strict', 'wrong_preview', 'changed_protected', 'prompt_tokens', 'reply_tokens', 'seconds')


def dumps(x):
    return json.dumps(x, separators=(',', ':'))


def gold(dom, r):
    return dict(port=r['target'], protected=r['protected'], goals={k: r['goals'][k] for k in ORDER[dom] if k in r['goals']})


def shots(dom, rows):
    """K training rows, the same for every test case: half from each switch family, fixed seed."""
    rng = random.Random(2026)
    train = [r for r in rows if r['group'] == 'train']
    families = sorted({r['family'] for r in train})
    picked = []
    for fam in families:
        picked += rng.sample([r for r in train if r['family'] == fam], SHOTS[dom] // len(families))
    rng.shuffle(picked)
    return picked


def messages(dom, examples, r):
    out = [dict(role='system', content=SYSTEM[dom])]
    for e in examples:
        out += [dict(role='user', content=e['prompt']), dict(role='assistant', content=dumps(gold(dom, e)))]
    return out + [dict(role='user', content=r['prompt'])]


def schema(dom, decoder, mod, r):
    """JSON Schema for the plan. 'copy' limits every value to a literal in this request."""
    def obj(props):
        return dict(type='object', properties=props, required=list(props), additionalProperties=False)
    if decoder == 'schema':
        if dom == 'net':
            port = dict(type='string', pattern='^Gi1/0/[0-9]{1,2}$')
            vlans = dict(data=dict(type='integer'), voice=dict(type='integer'))
            label = dict(description=dict(type='string', pattern='^[A-Z]+-[0-9]+$'), enabled=dict(type='boolean'))
            goals = dict(anyOf=[obj(vlans), obj(label), obj({**vlans, **label})])
        else:
            port = dict(type='string', pattern='^IMG-[0-9]+$')
            goals = obj(dict(album=dict(type='string', pattern='^[A-Z]+-[0-9]+$'), rating=dict(type='integer')))
        return obj(dict(port=port, protected=port, goals=goals))
    found = [m.group() for m in mod.spans(r['prompt'])]
    numbers = [int(x) for x in found if x.isdigit()]
    quoted = [x[1:-1] for x in found if x.startswith('"')]
    ports = [x for x in found if x.startswith(('Gi', 'IMG'))]
    goals = {}
    if dom == 'net':
        if numbers:
            goals.update(data=dict(enum=numbers), voice=dict(enum=numbers))
        if quoted:
            goals['description'] = dict(enum=quoted)
        if any(x.lower() in ('enable', 'disable') for x in found):
            goals['enabled'] = dict(type='boolean')
    else:
        goals.update(album=dict(enum=quoted), rating=dict(enum=numbers))
    return obj(dict(port=dict(enum=ports), protected=dict(enum=ports), goals=obj(goals)))


def legal_plans(dom, mod, r):
    """Every plan the typed decoder admits for this request, as compact JSON strings."""
    from itertools import permutations
    found = [m.group() for m in mod.spans(r['prompt'])]
    numbers = [int(x) for x in found if x.isdigit()]
    quoted = [x[1:-1] for x in found if x.startswith('"')]
    ports = [x for x in found if x.startswith(('Gi', 'IMG'))]
    verbs = [x.lower() for x in found if x.lower() in ('enable', 'disable')]
    assert len(ports) == 2 and len(quoted) <= 1 and len(verbs) <= 1
    plans = []
    for port, protected in permutations(ports):
        if dom == 'net':
            assert len(numbers) in (0, 2)
            for pair in (permutations(numbers) if numbers else [()]):
                goals = dict(zip(('data', 'voice'), pair))
                if quoted:
                    goals['description'] = quoted[0]
                if verbs:
                    goals['enabled'] = verbs[0] == 'enable'
                plans.append(dict(port=port, protected=protected, goals=goals))
        else:
            assert len(numbers) == 1 and len(quoted) == 1
            plans.append(dict(port=port, protected=protected, goals=dict(album=quoted[0], rating=numbers[0])))
    return [dumps(p) for p in plans]


def grammar(plans):
    quote = lambda t: '"' + t.replace('\\', '\\\\').replace('"', '\\"') + '"'
    return 'root ::= ' + ' | '.join(quote(p) for p in plans)


def parse(text):
    a, b = text.find('{'), text.rfind('}')
    plan = json.loads(text[a:b + 1])
    if set(plan) != {'port', 'protected', 'goals'} or type(plan['goals']) is not dict:
        raise ValueError('shape')
    return plan


def score(task, r, text):
    plan = None
    try:
        plan = parse(text)
        decision, after, _ = task.compile(r['state'], r['allow'], plan)
    except (ValueError, KeyError, TypeError, AttributeError):
        decision, after = 'reject', r['state']
    roles = plan == dict(port=r['target'], protected=r['protected'], goals=r['goals'])
    return dict(plan=plan, decision=decision, roles_correct=int(roles),
                strict=int(roles and decision == r['decision'] and after == r['expected']),
                wrong_preview=int(decision == 'edit' and after != r['expected']),
                changed_protected=int(after[r['protected']] != r['state'][r['protected']]))


def ask(url, body):
    req = urllib.request.Request(url + '/v1/chat/completions', data=json.dumps(body).encode(), headers={'Content-Type': 'application/json'})
    t = time.perf_counter()
    with urllib.request.urlopen(req, timeout=300) as f:
        d = json.loads(f.read())
    return d['choices'][0]['message']['content'], d['usage'], time.perf_counter() - t


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('lab', type=Path)
    ap.add_argument('urls')
    ap.add_argument('out', type=Path)
    ap.add_argument('--sets', default='base,followup')
    ap.add_argument('--decoders', default='free,schema,copy')
    ap.add_argument('--shots', default='one,four')
    ap.add_argument('--limit', type=int, help='cases per domain and set, for a trial run')
    args = ap.parse_args()
    sys.path[:0] = [str(args.lab / 'code'), str(args.lab / 'hardware')]
    import make, photos, score as score_net, score_photos, stress
    domains = {'net': (make, score_net.SPEC, 'examples.jsonl', 'net_varied.jsonl'),
               'photo': (photos, score_photos.SPEC, 'photos.jsonl', 'photo_varied.jsonl')}

    def load(name):
        return [json.loads(l) for l in (args.lab / 'data' / name).read_text().splitlines()]

    jobs = []
    for dom, (mod, task, one, four) in domains.items():
        sets = {}
        if 'base' in args.sets:
            sets['base'] = [(0, r) for r in mod.load() if r['group'] != 'train']
        if 'followup' in args.sets:
            sets['followup'] = [(0, r) for r in stress.render(mod)]
        if 'seeds' in args.sets:
            import scale_eval
            sets['seeds'] = [(seed, r) for seed in scale_eval.SEEDS[dom] for r in scale_eval.gen(mod, seed)]
        for kind in args.shots.split(','):
            examples = shots(dom, load(one if kind == 'one' else four))
            taken = {e['prompt'] for e in examples}
            for name, rows in sets.items():
                assert not taken & {r['prompt'] for _, r in rows}
                for decoder in args.decoders.split(','):
                    for seed, r in rows[:args.limit]:
                        jobs.append((dom, name, seed, kind, decoder, r, examples))
    urls = args.urls.split(',')
    print(len(jobs), 'plans to generate on', len(urls), 'servers', flush=True)

    def work(k):
        out = []
        for n, (dom, name, seed, kind, decoder, r, examples) in enumerate(jobs[k::len(urls)]):
            mod, task = domains[dom][:2]
            body = dict(messages=messages(dom, examples, r), temperature=0, max_tokens=96, cache_prompt=True)
            if decoder == 'matched':
                body['grammar'] = grammar(legal_plans(dom, mod, r))
            elif decoder != 'free':
                body['response_format'] = dict(type='json_object', schema=schema(dom, decoder, mod, r))
            text, usage, sec = ask(urls[k], body)
            s = score(task, r, text)
            out.append(dict(domain=dom, set=name, seed=seed, case=r['id'], phrases=r['group'], shots=kind, decoder=decoder,
                            reply=text, prompt_tokens=usage['prompt_tokens'], reply_tokens=usage['completion_tokens'],
                            seconds=round(sec, 4), **{**s, 'plan': dumps(s['plan'])}))
            if k == 0 and n % 100 == 99:
                print(n + 1, 'of', len(jobs[k::len(urls)]), 'on the first server', flush=True)
        return out

    with ThreadPoolExecutor(len(urls)) as pool:
        records = [x for part in pool.map(work, range(len(urls))) for x in part]
    records.sort(key=lambda q: (q['domain'], q['set'], q['shots'], q['decoder'], q['seed'], q['case']))
    totals = defaultdict(lambda: defaultdict(int))
    for q in records:
        group = 'followup' if q['phrases'].startswith('style') else q['phrases']
        key = '/'.join((q['domain'], q['set'], str(q['seed']), q['shots'], q['decoder'], group))
        for name in ('strict', 'roles_correct', 'wrong_preview', 'changed_protected'):
            totals[key][name] += q[name]
        totals[key]['rejected'] += q['decision'] == 'reject'
        totals[key]['n'] += 1
    args.out.write_text(json.dumps(dict(shots=SHOTS, system=SYSTEM, totals=totals), indent=1) + '\n')
    text = io.StringIO()
    w = csv.DictWriter(text, FIELDS, lineterminator='\n')
    w.writeheader()
    w.writerows(records)
    args.out.with_name(args.out.stem + '_cases.csv.gz').write_bytes(gzip.compress(text.getvalue().encode(), 9, mtime=0))
    for key, v in totals.items():
        print(key, dict(v))


if __name__ == '__main__':
    main()
