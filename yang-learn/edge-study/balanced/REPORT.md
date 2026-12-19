# Balanced variant + tests: report

Branch `muse/edge-v2`, directory `yang-learn/edge-study/balanced/`.
All measurements were run against the frozen v1 files (SHA-256 of
`data/train.jsonl` and `data/dev.jsonl` verified against
`results/corpus.json` before analysis). Ground truth for the v1 splits was
recovered by regenerating the study's own cases with `scenes.generate` and
asserting, for every record, that the regenerated prompt and oracle target
equal the committed JSONL record.

## 1. The shortcut claim is verified: 192/192 on dev

The rule "always take the first number mentioned as the voice VLAN" was
operationalized as a solver (`positional.py`): from the request line, the
first VLAN value mentioned (port names stripped) is taken as the goal voice
VLAN and the other distinct value as the goal data VLAN; the state, port
modes, and permission line are read from the prompt exactly, and the plan is
computed with the study's own oracle. This isolates role assignment by
mention position as the only shortcut.

| split | positional solver | first-mentioned VLAN == voice |
|---|---|---|
| dev (192) | **192/192 = 1.000** | 192/192 = 1.000 |
| train (768) | 360/768 = 0.469 | 192/768 = 0.250 |

Dev is fully beatable by the shortcut, exactly as claimed. Train is not
(first mention is the voice VLAN only in the 25% of groups using the fourth
template), so the flaw is specific to the dev split's two phrasings.

Decoy correlation in v1 (both splits): the unaddressed access port's voice
VLAN equals the goal voice VLAN in **100% of cases and 100% of groups**
(Pearson r between decoy voice value and goal voice value = **1.0**). A
model can read the target voice VLAN off the bystander port without reading
the request at all. (The Pearson correlation between the decoy *port index*
and the goal voice value is 0.04 in train; the 0.44 seen in dev is an
artifact of dev having only 8 independent groups. The structural correlation
is the value identity, r = 1.0.)

Full numbers: `results_shortcut.json` (`shortcut_analysis.py`).

## 2. Balanced variant

`generate_balanced.py` (seed 20261218) keeps the v1 train skeleton exactly —
32 groups x 12 state combinations x 2 permissions = 768 cases, same port
pool (1-32), same VLAN pool (110-489), same state construction, same oracle
— and changes only the three shortcut channels:

- **Mention order:** requests are composed from clause fragments; clause
  order is shuffled per case and whether the first-mentioned VLAN is data
  or voice is decided by an independent coin flip.
- **Mention frequency:** 0-2 extra single-role clauses per case under a
  fixed pattern distribution, so (data, voice) mention counts spread over
  (1,2), (1,3), (2,2), (2,3), (3,2) instead of v1's constant (1,2).
- **Decoy:** the bystander port's voice VLAN is drawn independently of the
  goal (the goal value is not excluded from the draw, so coincidence
  remains possible at chance rate).

| statistic | v1 train | variant train |
|---|---|---|
| cases | 768 | 768 |
| plan distribution 0-8 | 64/64/96/96/64/64/96/96/128 | identical |
| policy pairs (change / invariant) | 384 (128 / 256) | 384 (128 / 256) |
| first-mentioned VLAN == voice | 0.250 | 0.534 |
| decoy voice == goal voice (cases) | 1.000 | 0.031 (24/768) |
| decoy voice == goal voice (groups) | 32/32 | 1/32 |
| Pearson r, decoy voice vs goal voice | 1.000 | 0.041 |
| prompt tokens (SmolLM2 tokenizer), mean / median / p95 | 269.7 / 270 / 276 | 286.4 / 286 / 306 |
| prompt chars, mean | 805.6 | 838.2 |

Notes on the residuals: the variant's 24 decoy-coincidence cases are one
whole group (1/32) whose independent draw happened to land on the goal
value — chance behavior at the group level, with r = 0.04. Token length is
~6% higher on average because some requests carry an extra clause; record
count and per-record compute are otherwise matched (same state sizes, same
scaffold).

**Policy-pair claim check.** The "32 change / 64 invariant" figure is the
*dev* split's: dev has 96 permission pairs, 32 change + 64 invariant —
verified from the data. Train has 384 pairs = 128 change + 256 invariant,
and the variant preserves those counts exactly, with the same flip
condition (a pair flips iff a voice conflict exists; the non-8 member of a
flipped pair is never 8, the 8 belongs to the denied member).

**Dev exclusion screen** (960 variant requests: 768 train + 192 sample,
against all 192 dev requests): 0 exact matches, 0 digit-masked template
matches, max word-set Jaccard 0.333, max word-bigram Jaccard 0.083, 0 pairs
at or above 0.8 on either metric. Vocabulary: the variant uses 21 distinct
request words, all of them present in the original train requests (the
original train inventory is the same 21 words). Full numbers:
`results_variant.json` (`check_balanced.py`).

Files: `data/variant_train.jsonl` (768 records, SHA-256
c26c0373dbc40f02b64b7033b5a5f009d4a000634fb10f10f6d4e8d1bfa00edb) and
`data/variant_sample.jsonl` (192 dev-style diagnostic records, SHA-256
49ce725c3fb8037e428f103e861e9909720749ab952fa9f5ad6c835116a4a425),
regenerable byte-for-byte from the recorded seeds.

## 3. Tests

`python3 -m unittest test_balanced -v` — **6 test methods, all passing**,
covering 768 variant cases each where applicable:

| test | result |
|---|---|
| (a) role-swap controls | 768/768 case pairs: bits 1<->2 swap, bit 4 fixed, end states transform identically |
| (b) no partial edits | 768 cases, 0 violations (target in 0..8, apply(target) == oracle end state, every bit of a sub-8 plan is load-bearing, plan 8 changes nothing) |
| (c) unchanged unrelated fields | 768 cases, 0 violations (end state differs only in desk data/voice and goal-trunk allowed list) |
| (d) shortcut degradation | solver: dev 192/192 (sanity), variant sample **117/192 = 0.609**, variant train **512/768 = 0.667** |
| (e) policy pairs | dev 32 change / 64 invariant; train 128/256; variant 128/256; flip condition and plan distribution identical |
| (f) determinism | regeneration reproduces the committed file digest |

On (d): the residual solver accuracy is not retained positional signal —
first-mention is at chance in the variant (0.53 train / 0.44 sample). Of
the solver's 512 correct variant-train predictions, 410 had the first
mention right and 102 were plan coincidences under a wrong role swap (the
swapped plan happens to equal the true plan when the data/voice bits
coincide); on the sample the split is 84 / 33 of 117. The shortcut no
longer beats either variant set.

## 4. Unseen test

`UNSEEN_TEST_PLAN.md` specifies a clean-room, independently written and
independently oracled test set (>= 384 cases, full 1-48 port range, value
ranges disjoint from train and dev, balanced mention order/frequency,
decorrelated decoys plus new distractor types, all 24 policy layers),
hash-committed before exposure, single-use after the recipe is frozen, with
pre-registered acceptance thresholds (plan accuracy >= 0.90 overall and
>= 0.85 per code, zero missed asks, zero partial-edit violations, and a
>= 15-point margin over the better of the positional and decoy shortcut
baselines, which must themselves score <= 0.70 on the set). The set itself
was not created, per instructions.
