# NetConfEval step-1 zero-overlap check

Run 2026-12-05 by `overlap_check.py` (this folder; machine-readable
detail in `overlap_report.json`).

## Method

Corpus side — every yang-learn split, no exceptions:

- `corpus/train.jsonl` + all `train_v*_additions.jsonl`
- `corpus/dev.jsonl` + all `dev_v*_additions.jsonl`
- `corpus/test.jsonl`
- all `corpus/holdout_v*.jsonl` (84 files)
- `corpus/benchmark.jsonl` (bench v1) and `held_out.jsonl`
  (hand-authored, both the corpus copy and `yang-learn/held_out.jsonl`)

263 files, **135,132 records**; both the `prompt` and `completion`
text of every record were indexed (270,264 texts, 169,263 unique
after normalization).

NetConfEval side: `step_1_spec_translation.jsonl` (1,665 items) and
`step_1_spec_conflict.jsonl` (1,680 items) from
`benchmarks/netconfeval/`. The compared item content is the
`human_language` field (the natural-language requirements). The
`description` field is identical boilerplate task text on every row
and was excluded.

Normalization: lowercase, every run of non-alphanumeric characters
replaced by a single space, stripped. Three match methods, an item
is flagged if any hits:

1. **exact** — normalized item text equals a normalized corpus text.
2. **shingle8** — the item shares any word 8-gram with any corpus
   text (510,598 distinct corpus shingles indexed; near-duplicate
   catcher).
3. **substring** — for shingle-sharing candidates, the normalized
   item text is a substring of the corpus text or vice versa
   (texts ≥ 40 chars only).

## Result

| Dataset | Items | Flagged (any method) |
|---|---|---|
| step_1_spec_translation | 1,665 | **0** |
| step_1_spec_conflict | 1,680 | **0** |

Zero overlap. No items need to be excluded from NetConfEval step-1
scoring on contamination grounds; all 3,345 items are scored.
This matches the expectation in BENCHMARK_PLAN.md: the yang-learn
corpus is generated from the IOS XE YANG schema, while NetConfEval
items are synthetic reachability/waypoint/load-balancing
requirements over invented topologies — disjoint sources.

## Extended checks — policy-pattern and paraphrase (added 2026-12-05)

Run 2026-12-05 by `overlap_check_extended.py` (this folder;
machine-readable detail in `overlap_report_extended.json`),
against the corpus as of this run: 275 files, **137,835 records**,
275,670 prompt+completion texts (the corpus grew after the
original check above; the scope is the same — every split, no
exceptions). Two additional checks, both blind to surface wording:

4. **Policy-pattern (near-duplicate pattern).** Both sides are
   abstracted before comparison: IPv4 prefixes → `prefix`, every
   NetConfEval location name (27 of them) → `loc`, remaining
   digit runs → `num`, then the same normalization as above.
   An item is flagged if its abstracted text exactly equals an
   abstracted corpus text (A1) or shares any abstracted word
   8-gram with one (A2) — i.e. the same policy restated with
   different host/switch names and numbers would be caught.
   Additionally (A3), each item's policy signature — (number of
   reachability pairs, waypoint keys, loadbalancing keys) from
   its expected spec — was compared against cue-phrase signature
   counts extracted from every corpus text; a corpus text whose
   cue triple exactly equals some item's signature would be
   listed for manual review.
5. **Paraphrase.** Content-word Jaccard similarity between each
   item's `human_language` and every corpus text (content words
   = normalized tokens minus a fixed stopword list; names and
   numbers kept, they are content here). Candidates were
   generated through an inverted index over the items' content
   vocabulary (81 distinct content words across all 3,345
   items); pairs are flagged at Jaccard ≥ 0.50.

### Result

| Dataset | Items | Pattern-flagged (A1/A2) | Paraphrase-flagged (B) | Max Jaccard observed |
|---|---|---|---|---|
| step_1_spec_translation | 1,665 | **0** | **0** | 0.300 |
| step_1_spec_conflict | 1,680 | **0** | **0** | 0.286 |

A3: **0 corpus texts** carry a cue signature matching any item's
policy signature. The highest-Jaccard pairs (translation row 506
vs `train_v5_additions.jsonl` completions at 0.300; conflict
row 24 vs `train_v9_additions.jsonl` completions at 0.286) share
only generic template vocabulary and sit far below the flag
threshold — they are listed in `overlap_report_extended.json`
for transparency. Conclusion unchanged and strengthened: no
exact, near-duplicate, pattern-level, or paraphrase overlap
between NetConfEval step 1 and any yang-learn corpus split.
