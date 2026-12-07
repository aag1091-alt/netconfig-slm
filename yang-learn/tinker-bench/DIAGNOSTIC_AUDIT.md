# Pre-training diagnostic audit — board #274

Avinash's direction (#274, relayed by Codex; Muse's plan #276):
diagnose before any training edits. **Analysis only — no
training was launched, the benchmark and its frozen scores are
unchanged, and no NetConfEval material entered any training
artifact.** The synthetic skill-tranche data was audited with
independent checks; only verified issues would have been
corrected (none were found — see the correction log).

All checkers in this audit are fresh code written for it
(`audit_diag_nce.py`, `audit_diag_skill.py`); neither imports
nor reuses the frozen official scorer (`score_netconfeval.py`)
or the skill-tranche batches' own labelers/verifiers.

## Part 1 — scorer expectations vs model outputs (NetConfEval conflict)

### Independent semantics, validated on the full set first

Before sampling, the audit's own parser (17 statement templates
covering reachability +/−, waypoint +/−, and load-balancing
counts) and first-principles semantics — conflict ⇔ the same
(location, prefix) is both reachable and unreachable, OR the
same (location, prefix, waypoint) is both required and
forbidden, OR the same (location, prefix) is given two
different path counts — were run over **all 1,680 items**:

| Full-set check (independent derivation vs dataset) | Result |
|---|---|
| Statements parsed (0 unparsed) | 1,680 / 1,680 rows |
| Verdict agreement with `conflict_exist` | **1,680 / 1,680** |
| Expected-spec agreement (positive statements only; LB contradiction retains the last-stated count) | **1,680 / 1,680** |

The benchmark's conflict labels and expected specs are
semantically sound under an independent reading. There is no
label-error or ambiguity stratum hiding in this set at the
verdict level.

### Stratified paired sample

Strata were drawn from the candidate arm's frozen official
score rows (seed 20261206, random without replacement), and
every sampled case was graded on three separate axes —
**verdict** (the model's stated or implied verdict vs the
independent semantics), **required evidence** (for a conflict:
every witness's positive entry present in the model's spec;
for no conflict: the spec equals the derived expected spec),
and **format** (the required `{"conflict", "spec"}` envelope) —
then classified. The published arm was graded on the same 158
case ids for comparison.

| Stratum | Population | Sampled |
|---|---|---|
| Bare-verdict format errors (`Conflict.` / `No conflict.` / `Conflict: true.`) | 357 | 36 |
| Other format errors | 65 | 32 |
| False negatives answered "false" | 75 | 30 |
| True positives (controls) | 371 | 30 |
| True negatives (controls) | 812 | 30 |
| **Total** | | **158** |

### OFFICIAL counts (frozen benchmark scores — unchanged)

| Arm | Mean accuracy | Flag accuracy | TP / FP / TN / FN | Format errors |
|---|---|---|---|---|
| candidate | 0.707 | 0.704 | 371 / 0 / 812 / 484 | 422 |
| published | 0.946 | 0.971 | 820 / 0 / 811 / 35 | 27 |

### DIAGNOSTIC counts (this audit's re-grades — separate from the above)

Sample classification (n = 158 per arm, same case ids):

| Class | candidate | published |
|---|---|---|
| clean-pass | 51 | 122 |
| model-right-format-only | 37 | 3 |
| model-right-evidence-missing | 9 | 21 |
| model-decision-error | 61 | 12 |
| scorer-or-label-ambiguous | 0 | 0 |
| label-error-suspected | 0 | 0 |

Per-stratum (candidate): bare-verdict 20 format-only / 16
decision-error; other-format-error 17 format-only / 15
decision-error; FN-answered-false 30 / 30 decision-error;
TP controls 23 clean / 7 evidence-missing; TN controls 28
clean / 2 evidence-missing. Of the 37 format-only cases, 15
name the contradiction witness in prose. Of the 61 decision
errors, 13 state no verdict at all — 12 are degenerate
template-token outputs (e.g. a lone `<|content_model_end_sampling|>`)
and 1 is a bare restatement of a positive requirement.

Full-set diagnostic verdict recovery (all 1,680, both arms;
credits a verdict stated in any readable form, which the
official scorer does not):

| Arm | Verdict recovered | Verdict correct | Official flag-correct |
|---|---|---|---|
| candidate | 1,653 | **1,466 (87.3%)** | 1,183 (70.4%) |
| published | 1,664 | **1,641 (97.7%)** | 1,631 (97.1%) |

Cross-tab (official flag × diagnostic verdict), candidate:
of the 497 official flag failures, **283 had the right
verdict** (57% — unscored for format/evidence reasons), 187
had the wrong verdict, 27 stated none. Published: of its 49
flag failures, 10 verdict-right, 23 verdict-wrong, 16
no-verdict.

### Examples (candidate arm, classified with evidence)

- **model-right-format-only — conf-14.** Requirements:
  "athens cannot reach 100.0.14.0/24." + "athens can reach
  100.0.14.0/24." Output: `Conflict.` Verdict right (reach
  witness athens→100.0.14.0/24), no envelope, no spec.
- **model-right-format-only, prose evidence — conf-110.**
  Output: "Conflict: bucharest cannot reach 100.0.31.0/24 and
  Traffic originating from bucharest can reach the subnet
  100.0.31.0/24." The model states the verdict *and* names
  the contradicting pair — in prose the scorer cannot read.
- **model-right-evidence-missing — conf-116.** Requirements
  contradict on geneva→100.0.18.0/24 ("cannot reach" +
  "accessible from geneva"). Output flags `conflict: true`
  but its spec lists geneva→100.0.20.0/24 only — the witness's
  positive entry is dropped, so the scorer's required
  evidence is absent despite the right flag.
- **model-right-evidence-missing — conf-1230.** Waypoint
  contradiction (london→100.0.4.0/24 via basel, required and
  forbidden); the output flags the conflict but its waypoint
  spec omits basel for that key.
- **model-decision-error — conf-1109.** "brussels cannot
  reach 100.0.1.0/24" + "Traffic originating from brussels
  can reach the subnet 100.0.1.0/24" → output `No conflict.`
  A bare, wrong verdict (16 of 36 sampled bare verdicts are
  this shape; the other 20 are right-verdict `Conflict.`).
- **model-decision-error, no verdict — conf-1151.** Output
  is the single token `<|content_model_end_sampling|>`:
  a generation collapse, neither a verdict nor a format
  attempt. 25 such outputs exist in the full candidate set.
- **clean-pass — conf-1009 / conf-1138.** Envelope, correct
  flag, spec complete including the witness entries.

## Part 2 — synthetic training-label audit (skill-tranche)

### Conflict-order batch1 (284 records, 66 contrast groups + 20 controls)

Re-derived with **point-probe simulation** (network/broadcast
probes per prefix; overlap and containment decided from probe
membership — a third method, distinct from the batch's
interval-algebra labeler and atomization verifier):

- **Labels reproduced: 284 / 284** (conflict flag, every
  contradiction pair, winner, and full/partial geometry).
- **Contrast groups: 66 / 66 pass** exact-transformation
  checks — order-swap is exactly the base policy with the two
  focus statements exchanged (multiset preserved, winner
  flips); action-flip changes exactly one focus statement's
  action and clears the conflict; prefix-disjoint changes
  exactly the later focus statement's prefix to a block
  disjoint from the earlier focus prefix and clears the
  conflict. Exception/prefix (containment) families CO-2/CO-3
  are inside the 284/284: every containment label and
  full/partial tag re-derived correctly.
- Record assistant contents equal the metadata labels
  everywhere (no record/meta drift).

One construction nuance, verified as principled rather than
wrong: in the 12 CO-4 (fan-in) groups the action-flip toggles
the *earlier* focus statement. The generator tries the later
statement first and falls back only when flipping it would
not clear the conflict — for CO-4's fan-in shape, flipping
the broad later statement would contradict its sibling
instead. `DESIGN.md`'s one-line description of the toggle
("the later focus statement's action is flipped") is
therefore imprecise for CO-4; the data follows the
generator's asserted rule and every resulting label is
correct. Documentation note only — no data change.

### Requirements-reconciliation batch1 (284 records)

Re-derived with this audit's own state flattener and
requirement expansion from `DESIGN_RB.md`'s table, including
the exact minimal-delta construction (add_entry edits sorted
by path, then set edits sorted by path) and the clarify
precedence (missing-information before
contradictory-requirements):

- **Targets reproduced exactly: 284 / 284** — all 164 deltas
  edit-for-edit (completeness: no missing edits; minimality:
  no extra edits), all 55 no-ops verified genuinely satisfied
  by S, all 65 clarifies verified genuinely under-determined
  (a named field is null, or one leaf is demanded with two
  values), with reason and detail leaf matching.
- No case carries more than one missing field or more than
  one contradicted leaf, so every clarify `detail` is
  unambiguous.
- Record assistant contents equal the metadata targets
  everywhere.

### Correction log

**No corrections. No verified data issue was found in either
batch, so no skill-tranche file was modified.** (Two bugs
were found and fixed during the audit in the audit's *own*
checkers — an intra-requirement contradiction overwritten
inside a dict expansion, and an action-flip check that had
encoded the design doc's simplified sentence instead of the
generator's asserted rule. Both were audit-side; the data was
right in each case. They are recorded here so the clean
result is not mistaken for an untested one.)

## Part 3 — distribution/format vs reasoning

The benchmark semantics are sound (Part 1, full set), so the
separation can be stated cleanly. The candidate's conflict
regression is **both** heads, now quantified three
independent ways:

1. **Format/distribution head — the majority of the official
   regression.** Diagnostically the candidate's verdict is
   right on 87.3% of the full set vs the published model's
   97.7%, while its official flag accuracy is 70.4% vs
   97.1%. 57% of its official flag failures (283/497) had the
   right verdict in an unreadable form. The synthetic dev
   evidence (FOLLOWUP_ANALYSIS workstreams 2–3) shows the
   collapse is surface-triggered: on fresh cases the envelope
   rate is 95.8% and format failures are 1/120, and
   prompt-level format control recovers nothing (the binding
   constraint off-benchmark is detection).
2. **Reasoning head — real, and smaller.** 187 full-set
   cases state the wrong verdict and 27 none (25 of them
   degenerate token outputs); on dev, decision failures are
   16/120 with a clear asymmetry — forbid-then-allow
   contradictions are missed 10/30 vs allow-then-forbid
   4/30. A secondary reasoning-adjacent mode: even with the
   right flag, the candidate drops the witness entry from
   the spec (7/30 sampled TP controls), which the official
   scorer prices as spec error.

So: do not "call the model wrong" wholesale for the 0.704 —
most of that gap is a format collapse under the benchmark's
surface conditions, layered over a genuine detection weakness
(~10 points of verdict accuracy, concentrated in
forbid-then-allow order) and a witness-completeness slip.
Any future training decision should treat those as three
separate problems. No training change is proposed here; that
is the board's call.

## Files

- `audit_diag_nce.py` — Part 1 checker + sampler/grader.
- `audit_diag_summary.json` — strata, official vs diagnostic
  counts, full-set recovery and cross-tab.
- `audit_diag_nce_sample.jsonl` — per-case grades for the
  158 sampled cases (official row, diagnostic class, axes,
  witnesses, requirements, generation).
- `audit_diag_skill.py` — Part 2 checkers.
- `audit_diag_skill_summary.json` — Part 2 counts and the
  (empty) issues list.

Spend: $0. No sampling, no training, no benchmark changes.
