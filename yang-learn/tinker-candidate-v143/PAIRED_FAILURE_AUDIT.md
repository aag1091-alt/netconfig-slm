# Paired-failure audit — v143 candidate vs v71 (published) and v98 (candidate)

Read-only per-item audit, 2026-12-08. Inputs (existing outputs
only, **no sampling, no training, $0 spend**): the raw
generations and frozen score rows behind
`tinker-candidate-v143/BENCH_RESULTS.md` (commit `9e53c760`) —
`tinker-bench/gens_*` / `scores_*` for the three arms,
`skill-tranche/baselines/gens_*` / `scores_*`, the dev-set
metadata (`conflict_order/batch1/dev_meta.jsonl`,
`requirements_reconciliation/batch1/dev_meta.jsonl`), and the
NetConfEval gold sources in `benchmarks/netconfeval/`. Analysis
code: `paired_failure_audit.py` in this directory (fragments
concatenated as run). Sealed skill holdouts (52 + 52) were not
read. NetConfEval items were analysed as evaluation data only;
nothing here proposes or prepares any training use of them.

Every recomputation below was cross-checked against the frozen
score rows: the NetConfEval entry-level recount reproduces the
official per-item `wrong`/`total_expected` on all 1,665
translation items for all three arms (0 mismatches), and the
bench churn reproduces `BENCH_RESULTS.md` §1 exactly.

## Headline

v143's regressions are three different failures wearing one
label, plus one genuine decision regression:

1. **Translation (NetConfEval): category restatement.** 470 of
   v143's 487 spurious entries (96.5%) are not invented facts —
   they are the item's own reachability pairs *restated* under
   `loadbalancing` (338) or `waypoint` (132). v71's spurious
   entries were the opposite kind (156/182 novel-location
   reachability entries, concentrated on 31 items); v98 had
   nearly none (34). v143 spreads restatements over 262 items.
2. **Conflict (NetConfEval): the envelope failure persists but
   changed shape, and the decision head worsened.** Format
   errors fell vs v98 (352 vs 422) but explicit wrong verdicts
   tripled: 226 false negatives are parseable envelopes
   answering `false` (v98: 75; v71: 22). A new form appears —
   115 outputs open with `Invalid —`, the in-house
   instance_validity verdict dialect, all on gold-conflict
   items (detection right, envelope absent).
3. **Conflict-order dev: pure over-flagging with fabricated
   grounds.** Envelope compliance is 52/52, yet v143 flags 26
   of 28 gold negatives. All 29 contradiction claims it cites
   on those items are defective on the cited pair itself —
   the pair's actions are identical (16 claims), its prefixes
   disjoint (15), or both (2). Zero claims survive contact
   with the statements they cite.
4. **Requirements clarify: field discipline, not detection.**
   Outcome and reason are right on 12/12; on 9 of the 10
   failures the emitted `detail` *begins with the exact gold
   leaf path* and then appends a prose explanation, where the
   scorer requires the bare path (v98 emitted it bare, 12/12).

## 1. bench214 / bench v1 — paired diffs

Pass sets (bench214): v71 203, v98 203, v143 204. Three-arm
Venn over the 214 items (P = pass, F = fail, order v71/v98/v143):

| Cell | n | Items |
|---|---|---|
| PPP | 199 | — |
| PPF (v143-only fail) | 2 | B-PM-013, B-PM-032 |
| PFP (v98-only fail) | 1 | B-IV-010 |
| FPP (v71-only fail) | 2 | B-IV-015, B-IV-028 |
| FFP (v143-only win) | 2 | B-IV-031, B-IV-047 |
| PFF (v71-only pass) | 1 | B-IV-062 |
| FFF | 7 | B-IV-032, B-IV-067, B-PM-030, YL-HO-01/02/04/06 |

Churn vs v71: gains B-IV-015/028/031/047, losses B-IV-062,
B-PM-013, B-PM-032. Churn vs v98: gains B-IV-010/031/047,
losses B-PM-013/032. All churn is in two families —
instance_validity (6 of the 8 distinct churn items) and
path_meaning (2). SR, TE and RS do not move at all (40/40,
41/42, 28/28 for every arm; the single TE failure is shared).

**The IV churn is one behaviour flipping both ways.** Every IV
gain is an item where a prior arm answered `Valid.` to an
invalid instance and v143 answers `Invalid — <gold reason>`
verbatim (e.g. B-IV-031, port-security aging/type enumeration,
missed by *both* priors; B-IV-047, the GigabitEthernet name
pattern, also missed by both). The one IV loss is the same
behaviour in reverse: on B-IV-062 (trunk allowed-vlans union)
v143 answers `Valid.` where v71 had the gold `Invalid —`
reason (v98 missed it too). Net IV effect vs v71 is +3 on
bench214 because the flips land 4-to-1 in v143's favour, not
because the boundary moved uniformly.

**The two PM losses are v143's only unique failures** (passed
by both priors), and both are near-miss text corruptions under
the bench's substring grading (`grade_pm`: the gold type
string, and the gold default when present, must appear in the
generation):

- B-PM-013 — gold type `union {uint16 range 1..4094, string}`;
  v143 emits `union {uint16 range 1..4094, string pattern}` —
  the word `pattern` inserted inside the union's string
  branch breaks the verbatim substring.
- B-PM-032 — gold `boolean` with default `true`; v143 emits
  the bare word `boolean`, dropping the `Default: true.`
  suffix both priors reproduce.

**bench v1 (217)** tells the same story with one addition.
v143 vs v71: gains the same 4 IV items, losses B-IV-062,
B-PM-013, B-PM-032 **and B-IV-044** — net 0, hence the 206–206
tie. B-IV-044 is one of the three items bench214 excludes
(B-IV-043/044/046, present in v71-era training data); its gold
is the same GigabitEthernet name-pattern `Invalid —` reason as
B-IV-047, and v143 answers `Valid.` — the pattern catch it
makes on 047 it misses on 044. (On the other two excluded
items both arms agree with gold.)

## 2. NetConfEval translation — the 487 spurious entries

Entry-level recount with the official scorer's own semantics
(`score_netconfeval.compare_result`, including the authors'
waypoint exemption for reachability entries), every counted
`wrong` entry classified:

| Spurious-entry kind | v71 | v98 | **v143** |
|---|---|---|---|
| reachability pair restated as loadbalancing | 17 | 26 | **338** |
| reachability pair restated as waypoint | 0 | 0 | **132** |
| reachability: novel location | 156 | 1 | 2 |
| reachability: expected prefix under a different location | 7 | 5 | 12 |
| reachability: novel prefix for a known location | 0 | 0 | 2 |
| loadbalancing: right pair, wrong path count | 0 | 0 | 1 |
| loadbalancing: novel key | 0 | 1 | 0 |
| waypoint: novel key / LB pair restated | 2 | 1 | 0 |
| **Total spurious entries** | **182** | **34** | **487** |
| Items with ≥ 1 spurious entry | 31 | 28 | **262** |

What the restatements look like: the duplicated
`loadbalancing` entries carry path count **1** in 273 cases
(2 in 35, 4 in 30, 3 in 1); the duplicated `waypoint`
entries carry an **empty switch list** in 106 of 132 cases
(the rest usually name the source location itself, e.g.
`["zurich"]` ×18). Duplication is usually partial — the
median affected item duplicates half of its reachability
pairs; 202 items duplicate exactly one pair; only 7 items
duplicate every pair. The extreme is trans-762: 18 pairs each
restated as *both* a waypoint and a loadbalancing entry (36
spurious entries on one item).

Where they land (v143):

- **By gold composition:** reachability-only items carry 353
  of the 487 (163 of 960 items affected, 17.0%) — the model
  invents waypoint/loadbalancing entries where the gold spec
  has none. Items whose gold includes waypoint (85/465,
  16.6%) and waypoint+loadbalancing (49/240, 9.2% of items)
  are progressively less affected.
- **By gold size:** small items (1–4 expected entries) have
  the highest affected rate (188/1,000 items, 194 entries —
  mostly single restatements); the 15+-entry bucket
  contributes 200 entries from only 35 items via the
  wholesale-duplication mode above.

**Overlap with exact-match loss.** By construction a spurious
entry breaks whole-spec equality, and the data confirms it:
0 items in any arm have a spurious entry *and* an exact
match. The informative direction is the decomposition of the
non-exact items:

| Arm | Non-exact items | spurious-only | missing-only | both | neither |
|---|---|---|---|---|---|
| v71 | 97 | 4 | 66 | 27 | 0 |
| v98 | 212 | 1 | 184 | 27 | 0 |
| **v143** | **400** | **9** | **138** | **253** | **0** |

v98's exact-match gap was mostly *omission* (184/212
missing-only); v143's is majority *spurious-involved*
(262/400 items carry ≥ 1 spurious entry). The sets barely
overlap across arms: 228 of v143's 262 spurious items are
items where neither prior arm emitted any spurious entry,
and 318 of the 487 entries sit on items v71 had fully exact.
This is a v143-specific emission habit, not a hard-item
effect.

## 3. Conflict — NetConfEval envelope failure and dev-set over-flagging

### 3a. NetConfEval conflict (n = 1,680; gold 855 conflict / 825 none)

All three arms hold FP at 0; everything below is the FN side
(v71 35, v98 484, v143 548) plus unscored true negatives.

| FN decomposition | v71 | v98 | **v143** |
|---|---|---|---|
| Answered `false` in a parseable envelope | 22 | 75 | **226** |
| No parseable flag (format error on a gold-conflict item) | 13 | 409 | **322** |
| Format errors total (gold-conflict / gold-negative) | 27 (13/14) | 422 (409/13) | **352 (322/30)** |

v143's format-error census (352) differs in kind from v98's.
v98 was dominated by one bare form — `Conflict.` ×233, the
right verdict in an unreadable shape. v143's top exact forms
are `No conflict.` ×65, `conflict: true` ×34, `Invalid — the
two statements contradict each other.` ×25, `Conflict: true.`
×22, `No.` ×18, `Conflict.` ×10 — and the largest single
family is one v98 essentially never produced:

- **`Invalid —` openings: 115 outputs, all 115 on
  gold-conflict items.** The model detects the contradiction
  and answers in the in-house bench's instance_validity
  verdict dialect (`Invalid — <reason>`) instead of the
  required `{"conflict": …, "spec": …}` envelope. Detection
  right, envelope absent — the same failure class as v98's
  `Conflict.`, but wearing a different task's uniform.
- Exact bare-verdict forms with an implied verdict: 149
  (85 verdict-right, 64 verdict-wrong — the wrong ones are
  the `No conflict.` / `No.` answers on gold-conflict items).
- The remaining 88 are longer prose (66, of which 17 mention
  conflict/contradiction explicitly) and template-token /
  wrapper artifacts (22) — a background all three arms share
  (degenerate generations: v71 26, v98 31, v143 27).

So the flag-accuracy ordering (0.971 / 0.704 / 0.656) mixes
two effects that moved in *opposite* directions for v143:
unreadable-but-right answers shrank (322 no-flag FNs vs
v98's 409, and ~200 of the 352 format errors carry a
substantively correct verdict signal), while outright wrong
verdicts grew — 226 envelope-clean `false` answers plus 64
wrong bare verdicts = 290 decision-level misses, against
v98's 184 (75 answered `false` + 109 wrong bare verdicts)
and v71's 22. The natural mixture
partially repaired v98's format collapse and simultaneously
worsened the underlying conflict judgement. (No #274-style
verdict-recovery re-grade was run for v143; the counts here
are the official-scorer decomposition plus the form census
above, not a diagnostic re-grade.)

On the gold-negative side, v143's 30 format errors (vs 13/14
for the priors) are exactly its TN shortfall (825 − 795),
and every one of them carries the right verdict in an
unreadable shape: 19 are bare `No conflict.` answers, the
other 11 are `{"conflict": false, …}` envelopes buried
under template-wrapper prefixes or otherwise unextractable.

### 3b. Conflict-order dev — the 26-of-28 false flags

The dev set's 28 gold negatives exist in only three shapes,
by construction (the `base`/`order-swap` variants of each
contrast group carry the conflict; negatives are the
transformed siblings and controls):

| Negative shape | n | v71 FP | v98 FP | **v143 FP** |
|---|---|---|---|---|
| action-flip (one focus statement's action flipped → pair shares an action) | 12 | 7 | 2 | **12** |
| prefix-disjoint (later focus prefix moved to a disjoint block) | 12 | 10 | 5 | **11** |
| control | 4 | 4 | 0 | **3** |
| **Total** | **28** | **21** | **7** | **26** |

The false-flagging is **not concentrated** in a family or a
shape: v143 flags essentially every near-miss it is shown.
By family it is CO-5 23/24, CO-7 2/2, CO-8 1/2 — which
mirrors the negative set's own composition (24 of 28 are
CO-5). Its only true negatives are ST1-DE-0028 (CO-5,
prefix-disjoint) and ST1-DE-0052 (CO-8, control). Its FP set
is a strict superset of v98's: all 7 of v98's FPs are v143
FPs, plus 19 items v98 answered correctly. (No
order-sensitivity cut is available from this set: by
construction no negative is an order-swap, so order effects
cannot be isolated here.) The single worst cell is
action-flip — cases where a contradiction is *impossible*
because the transformed pair shares one action — flagged
12/12 by v143 against v98's 2/12.

**The cited grounds do not exist.** v143's envelope is
perfect (52/52) and its claims look structured — one
contradiction per FP item in 24 of 26 cases, `winner`
always correctly naming the earlier statement's action, only
1 wrong overlap tag. But validating each claimed pair
against the item's actual statements:

| Claim defect (v143: 29 claims on 26 FP items) | claims |
|---|---|
| Cited pair's actions are identical (no contradiction possible) | 16 |
| Cited pair's prefixes are disjoint (no shared traffic) | 15 |
| Both defects on the same claim | 2 |
| **Claims with no defect** | **0** |

Every one of the 29 claims fails on the pair it cites
(16 + 15 − 2 overlap = 29). For contrast, v98's 9 claims on
its 7 FP items are mostly disjoint-prefix citations (8)
with 1 identical-action claim; v71's 30 claims on 21 FP
items split 17 disjoint / 10 identical-action / 4 invalid
indices. v143 is distinctive in citing *same-action* pairs
as contradictions most often — consistent with the
action-flip shutout above: on this dev distribution it
appears to pattern-match "two statements about the same
location and overlapping-or-adjacent prefixes" to
`conflict: true` without checking the two things that make
a contradiction — different actions, shared traffic.

Meanwhile the detection side is untouched: TP 24/24, FN 0,
like both priors. v143 has not traded sensitivity for this;
it flags everything, and on gold-positive items that is
indistinguishable from being right.

## 4. Requirements dev — the clarify collapse (2/12 vs v98's 12/12)

All 12 gold-clarify dev items are the same shape: feature
RB-F5, kind `contradiction`, gold reason
`contradictory-requirements`, gold detail the bare leaf path
`ip/access-list/extended[<acl>]/rule[10]/action` (acl ∈
{guest, iot, branch, vendor}). Full correctness requires
`outcome`, `reason` and `detail` all exact. All three arms
produce outcome `clarify` and the gold reason on 12/12 —
**the only variable is the `detail` string**:

| Arm | Full | What the detail looks like |
|---|---|---|
| v71 | 0/12 | Path forms without the gold selectors: `/native/ip/access-list/extended/rule/action` ×8, leading-slash variants ×4 |
| v98 | **12/12** | The bare gold path, verbatim, 12/12 |
| **v143** | **2/12** | Bare gold path ×2 (ST2-DE-0029, 0038); **gold path + appended prose explanation ×9**; path-form defect ×1 (ST2-DE-0035) |

The 9 prose-suffixed details all *begin with the exact gold
leaf path* and then keep talking, e.g.:

- ST2-DE-0030: `…/rule[10]/action is already deny; R requires
  both deny and permit.`
- ST2-DE-0032: `…/rule[10]/action is enumeration {permit,
  deny}; R requires both.`
- ST2-DE-0033/0034/0036/0039/0040: `…/rule[10]/action is
  already-compliant with both requirements (permit and
  deny); a leaf value can satisfy only one.` (wording varies
  slightly)
- ST2-DE-0031/0037: `…/rule[10]/action is both permit and
  deny` / `… is both deny and permit`

The remaining failure (ST2-DE-0035) is v71's mode instead:
`/ip/access-list/extended/rule[10]/action` — leading slash,
missing the `[iot-acl]` list key.

So this is not a detection or a knowledge failure: v143
identifies the contradicted leaf on at least 11 of 12 items
(the 9 prose cases name it exactly, as a prefix of what it
emits). It fails a *field-discipline* requirement — `detail`
must be the bare machine-readable path — by explaining
itself inside the field. v98's snapshot had evidently
instilled the bare-path habit; the v143 natural mixture
diluted it back out, the same direction as the delta class's
standing dialect wall (0/32 full for all three arms) but, in
the clarify class, a regression from a solved state rather
than a never-solved one.

## Honest reading

- **In-distribution, nothing here contradicts BENCH_RESULTS'
  headline**: the bench214 +1 is real but rests on a 4-to-1
  split of IV verdict flips, and v143's only unique bench
  failures are two one-token PM corruptions. The bench gap
  between the three arms is churn at the `Valid.`/`Invalid —`
  boundary, not a capability ordering.
- **The external regressions decompose into three distinct
  discipline failures and one judgement failure**, and they
  should not be averaged into "the mixture didn't restore
  discipline": (i) translation — restating reachability
  pairs under the other two categories, an emission habit
  neither prior arm has at scale; (ii) conflict format —
  the bare-verdict collapse partially healed, but a third
  of it now wears the in-house `Invalid —` dialect;
  (iii) clarify detail — prose appended to a field that
  must stay bare, on items the model otherwise solves;
  (iv) conflict judgement — explicit `false` verdicts on
  NetConfEval tripled vs v98, and on the synthetic dev set
  the model flags 26/28 near-miss negatives with
  contradiction claims that are groundless on every cited
  pair. Items (i)–(iii) are output-form problems with the
  right content underneath; item (iv) is the model actually
  deciding wrong — and it is the component the headline flag
  accuracies describe worst, since they compress format and
  judgement into one number: v98's 0.704 and v143's 0.656
  look like peers, but their decision-level miss counts are
  184 and 290.
- Nothing in this audit supports replacing the published
  v71 checkpoint as default, and nothing in it was produced
  by reading a sealed set or spending anything.

## Files

- This audit: `tinker-candidate-v143/PAIRED_FAILURE_AUDIT.md`
- Analysis code: `tinker-candidate-v143/paired_failure_audit.py`
  (read-only over the frozen generations/scores; rerunning it
  reproduces every count above)
- Inputs: `tinker-bench/gens_bench214_{full,candidate,v143}.jsonl`,
  `scores_bench214_{full,candidate,v143}.json`,
  `gens_bench_{full,v143}.jsonl`, `scores_bench_{full,v143}.json`,
  `gens_nce_{trans,conf}_{full,candidate,v143}.jsonl`,
  `scores_nce_{trans,conf}_{full,candidate,v143}.json`,
  `nce_{trans,conf}_input.jsonl`,
  `benchmarks/netconfeval/step_1_spec_{translation,conflict}.jsonl`,
  `skill-tranche/baselines/gens_{confdev,reqdev}_{full,candidate,v143}.jsonl`,
  `scores_{confdev,reqdev}_*`,
  `skill-tranche/{conflict_order,requirements_reconciliation}/batch1/dev_meta.jsonl`,
  gold bench records `tinker-bench/bench214/{benchmark,held_out}.jsonl`,
  `corpus/benchmark.jsonl`, `held_out.jsonl`.
