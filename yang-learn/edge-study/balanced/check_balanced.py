"""Task 2 checks for the balanced variant.

Reports (results_variant.json):
- plan-code distribution of the variant vs the original train (must be equal);
- policy pairs / flips / invariant pairs for dev, train and the variant
  (dev claim under test: 96 pairs = 32 change + 64 invariant);
- mention statistics: first-mentioned-VLAN == voice rate and the
  (data mentions, voice mentions) pattern distribution, variant vs original;
- decoy correlation after the fix: bystander voice == goal voice rate and
  Pearson correlations, variant vs original;
- dev exclusion screen: variant requests vs dev requests -- exact match,
  digit-masked template match, and near-duplicate screening (word-set and
  word-bigram Jaccard on the request line);
- vocabulary: every word used in a variant request occurs in the original
  train requests (case-insensitive, digits stripped);
- prompt lengths: characters, words, and SmolLM2 tokens when the tokenizer
  is importable (run with a transformers-enabled python for token stats;
  otherwise token fields are null and char/word stats still reported).

Original-split ground truth is recovered by regenerating scenes.generate and
matching by id, exactly as in shortcut_analysis.py.
"""
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
sys.path.insert(0, str(HERE))
from scenes import generate, render                    # noqa: E402
from oracle import expected                             # noqa: E402
import positional                                       # noqa: E402
from generate_balanced import generate_variant, SEED, SAMPLE_SEED  # noqa: E402
from shortcut_analysis import load_verified, bystander, pearson    # noqa: E402

WORD_RE = re.compile(r"[a-z']+")


def words(text):
    return WORD_RE.findall(re.sub(r'\d+', ' ', text.lower()))


def jaccard(a, b):
    return len(a & b) / len(a | b) if a and b else 0.0


def bigrams(ws):
    return set(zip(ws, ws[1:]))


def pairs_and_flips(cases, target_of):
    pairs = defaultdict(list)
    for c in cases:
        pairs[(json.dumps(c['state'], sort_keys=True), c['request'])].append(
            target_of(c))
    assert all(len(v) == 2 for v in pairs.values())
    flips = sum(a != b for a, b in pairs.values())
    return {'pairs': len(pairs), 'change_pairs': flips,
            'invariant_pairs': len(pairs) - flips}


def mention_stats(cases):
    first = Counter()
    patterns = Counter()
    for c in cases:
        m = positional.vlan_mentions(c['request'])
        first[positional.first_mention_is_voice(c['request'], c['goal']['v'])] += 1
        patterns[(m.count(c['goal']['d']), m.count(c['goal']['v']))] += 1
    n = len(cases)
    return {'first_mentioned_is_voice_rate': first[True] / n,
            'mention_count_patterns': {f'{d},{v}': k for (d, v), k
                                       in sorted(patterns.items())}}


def decoy_stats(cases):
    bys = [bystander(c) for c in cases]
    match = sum(b['voice'] == c['goal']['v'] for b, c in zip(bys, cases))
    groups = {c['group'] for c in cases}
    match_groups = {c['group'] for b, c in zip(bys, cases)
                    if b['voice'] == c['goal']['v']}
    return {'decoy_voice_equals_goal_voice_rate': match / len(cases),
            'decoy_voice_equals_goal_voice_groups':
                f'{len(match_groups)}/{len(groups)}',
            'pearson_decoy_voice_value_vs_goal_voice': pearson(
                [b['voice'] for b in bys], [c['goal']['v'] for c in cases]),
            'pearson_decoy_port_index_vs_goal_voice': pearson(
                [int(b['port'].split('/')[-1]) for b in bys],
                [c['goal']['v'] for c in cases])}


def length_stats(prompts, tokenizer):
    def stats(vals):
        s = sorted(vals)
        n = len(s)
        return {'mean': sum(s) / n, 'median': s[n // 2],
                'p95': s[int(n * 0.95)], 'min': s[0], 'max': s[-1]}
    out = {'chars': stats([len(p) for p in prompts]),
           'words': stats([len(p.split()) for p in prompts]),
           'tokens': None}
    if tokenizer is not None:
        out['tokens'] = stats([len(tokenizer(p)['input_ids']) for p in prompts])
    return out


def load_tokenizer():
    try:
        from transformers import AutoTokenizer
        return AutoTokenizer.from_pretrained(
            'HuggingFaceTB/SmolLM2-135M-Instruct')
    except Exception:
        return None


def main():
    train_cases, train_recs = load_verified('train')
    dev_cases, dev_recs = load_verified('dev')
    variant_cases = list(generate_variant())
    sample_cases = list(generate_variant(seed=SAMPLE_SEED, groups=8,
                                         prefix='vsample'))
    tok = load_tokenizer()

    def target_of(recs):
        return lambda c: recs[c['id']]['target']['plan']

    # Exclusion screen: variant (train + sample) requests vs dev requests.
    dev_req = [c['request'] for c in dev_cases]
    dev_req_set = set(dev_req)
    dev_masked = {re.sub(r'\d+', '#', r) for r in dev_req}
    dev_word_sets = [set(words(r)) for r in dev_req]
    dev_bigram_sets = [bigrams(words(r)) for r in dev_req]
    max_word_j, max_bi_j, near = 0.0, 0.0, 0
    exact = masked = 0
    variant_requests = [c['request'] for c in variant_cases + sample_cases]
    for r in variant_requests:
        exact += r in dev_req_set
        masked += re.sub(r'\d+', '#', r) in dev_masked
        ws, bs = set(words(r)), bigrams(words(r))
        for dw, db in zip(dev_word_sets, dev_bigram_sets):
            jw, jb = jaccard(ws, dw), jaccard(bs, db)
            max_word_j, max_bi_j = max(max_word_j, jw), max(max_bi_j, jb)
            near += jw >= 0.8 or jb >= 0.8

    train_vocab = set()
    for c in train_cases:
        train_vocab.update(words(c['request']))
    variant_vocab = set()
    for r in variant_requests:
        variant_vocab.update(words(r))

    out = {
        'plan_distribution_original_train': dict(sorted(Counter(
            train_recs[c['id']]['target']['plan'] for c in train_cases).items())),
        'plan_distribution_variant_train': dict(sorted(Counter(
            expected(c)[0] for c in variant_cases).items())),
        'policy_pairs': {
            'dev': pairs_and_flips(dev_cases, target_of(dev_recs)),
            'train': pairs_and_flips(train_cases, target_of(train_recs)),
            'variant_train': pairs_and_flips(
                variant_cases, lambda c: expected(c)[0]),
        },
        'mentions': {
            'original_train': mention_stats(train_cases),
            'original_dev': mention_stats(dev_cases),
            'variant_train': mention_stats(variant_cases),
            'variant_sample': mention_stats(sample_cases),
        },
        'decoy': {
            'original_train': decoy_stats(train_cases),
            'original_dev': decoy_stats(dev_cases),
            'variant_train': decoy_stats(variant_cases),
        },
        'dev_exclusion_screen': {
            'variant_requests_screened': len(variant_requests),
            'exact_matches': exact,
            'digit_masked_template_matches': masked,
            'max_word_jaccard_vs_any_dev_request': max_word_j,
            'max_bigram_jaccard_vs_any_dev_request': max_bi_j,
            'pairs_at_or_above_0.8_either_metric': near,
        },
        'vocabulary': {
            'variant_words_not_in_original_train_requests':
                sorted(variant_vocab - train_vocab),
            'variant_word_count': len(variant_vocab),
            'original_train_word_count': len(train_vocab),
        },
        'prompt_lengths': {
            'original_train': length_stats(
                [train_recs[c['id']]['prompt'] for c in train_cases], tok),
            'variant_train': length_stats(
                [render(c) for c in variant_cases], tok),
        },
        'tokenizer_used': tok is not None,
    }
    (HERE / 'results_variant.json').write_text(json.dumps(out, indent=2) + '\n')
    print(json.dumps(out, indent=2))


if __name__ == '__main__':
    main()
