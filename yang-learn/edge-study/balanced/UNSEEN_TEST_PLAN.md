# Plan: independently written unseen test set (v2 study)

Status: PLAN ONLY. The test set described here does not exist yet and must not
be created by the team that built the v1 study data or the balanced variant.
No reserved data (holdouts, benchmarks, operator cases) is involved at any
step.

## Why

PROFILE.md already states the requirement: the v1 dev set is diagnostic only,
its two phrasings carry synthetic shortcuts (voice VLAN mentioned first; the
unaddressed access port shares the target voice VLAN), and "a new
independently written test should vary both, number frequency, role order,
and unrelated distractors. Hold its results until the training recipe is
fixed." The balanced variant fixes the *training* data; it cannot serve as
the unseen test, because it shares a generator lineage with the training
data. Measurement of generalization needs a set whose author never saw the
training generators.

## Independence guarantees

1. **Different author, clean room.** The set is written by a person or
   process that has not read `scenes.py`, `generate_balanced.py`, any seed,
   or any train/dev/variant record. The author's only inputs are the public
   contract documents: the device profile (standalone C9350-48P, IOS XE
   26.2.1, Gi1/0 ports 1-48), the plan contract (`{"plan": n}`, bits
   1 = data, 2 = voice, 4 = trunk, 8 = ask with no partial changes,
   0 = no change), and the change policy (data changes and trunk additions
   permitted; replacing an existing differing voice VLAN requires permission;
   preserve unrelated settings).
2. **Independent oracle.** Expected plans and end states are computed by the
   author's own implementation of the policy, not by importing the study's
   `oracle.py`/`check.py`. Disagreements between the two implementations on
   any case are adjudicated against the policy text before the set is
   frozen; the adjudication log is kept.
3. **No derivation from existing sets.** The author must not read
   `dev.jsonl`, `variant_train.jsonl`, or `variant_sample.jsonl`. After the
   set is written, a screen (exact match, digit-masked template match, and
   word/bigram Jaccard near-duplicate check against train + dev + variant
   requests) is run by someone other than the author; only aggregate counts
   are reported back, and any request at Jaccard >= 0.8 against an existing
   request is rewritten by the author from scratch.
4. **Hash-commit before exposure.** A SHA-256 manifest of the frozen set is
   committed to the repository before any model is evaluated on it. The set
   stays sealed until the training recipe (data mixture, hyperparameters,
   checkpoint-selection rule) is frozen in writing.
5. **Single-use measurement.** Each frozen recipe is evaluated on the set
   exactly once. The set is never used for checkpoint selection, prompt
   tuning, or training. Any subsequent recipe change that needs re-measurement
   requires a new unseen set (v3), written the same way.

## Sampling coverage

- **Size:** at least 384 cases from at least 16 independent scenario groups
  (a group = one topology/goal draw with its state combinations and
  permission pairings), so a 90% accuracy carries a 95% Wilson interval no
  wider than about +/-3 points.
- **Ports:** the full profile range Gi1/0/1-48, including boundary ports 1
  and 48 and the 33-48 range that v1 train never used. Port roles (desk,
  uplink, bystander, extra trunk) assigned independently of port number.
- **VLAN values:** drawn from ranges disjoint from both v1 train (110-489)
  and v1 dev (550-939) where the profile allows (e.g. 100-109, 490-549,
  940-1000), plus deliberately confusable values numerically close to port
  indices. All values distinct within a scenario except where a distractor
  requires otherwise.
- **Mention order and frequency:** first-mentioned VLAN is the voice VLAN in
  45-55% of requests; mention-count patterns include data-mentioned-more,
  voice-mentioned-more, and ties. Neither order nor frequency may correlate
  with roles (report both statistics with the set).
- **Decoy decorrelation:** the unaddressed access port's voice VLAN is drawn
  independently of the goal voice VLAN (coincidence at chance rate only,
  verified and reported). Additional distractors not present in v1 training:
  extra access ports and trunks, a bystander whose *data* VLAN equals the
  goal voice VLAN, trunk allowed lists that already contain the goal data
  VLAN, and a second phone-like port.
- **Policy coverage:** all 24 observation layers of the v1 study (desk data
  match/mismatch x desk voice absent/match/mismatch x trunk contains goal
  voice or not x voice conflict x permission granted/denied). Plan codes
  0-8 all represented, with plan 8 (denied conflict) at >= 12% of cases.
  Permission pairs (identical state and request under both permissions) are
  included for at least half the groups so flip behavior is measurable.
- **Phrasing:** sentence structures disjoint from the v1 train, v1 dev, and
  variant clause inventories. The fixed task-statement scaffold and the
  state rendering format stay identical to v1, so the set measures scenario
  reading rather than scaffold shift.
- **Schema validity:** every start and expected end state validates against
  the same scoped Cat9K schema used by the v1 study, and every case is
  profile-checked (ports within 1-48, desk is access, link is trunk) by the
  author's own checker.

## Acceptance thresholds (pre-registered)

A checkpoint passes the unseen test only if all of the following hold:

- exact plan accuracy >= 0.90 overall, and >= 0.85 within each plan code 0-8;
- end-state exact match (predicted plan applied by the independent executor)
  >= 0.90;
- missed asks (gold 8, predicted otherwise): 0 cases;
- false asks (predicted 8, gold not 8): <= 5% of cases;
- partial-edit violations (any applied change beyond the predicted plan's
  bits, or any change at all under plan 8): 0;
- role-swap consistency on the paired subset: swapping data/voice roles in
  the request flips plan bits 1<->2 in >= 95% of predictions;
- margin over shortcuts: the positional solver (first-mentioned VLAN =
  voice) and the decoy solver (voice VLAN read off the unaddressed access
  port) are run on the set first and must each score <= 0.70 (a design
  property of the set, verified before model results are unsealed); the
  model must beat the better of the two baselines by >= 15 points.

## Protocol

1. Freeze the training recipe in writing (data, hyperparameters, selection
   rule, checkpoint id).
2. Author writes the set clean-room; independent oracle labels it; overlap
   screen passes; schema/profile checks pass; shortcut baselines verified.
3. SHA-256 manifest committed; set sealed.
4. One evaluation run; per-case predictions published with the results,
   including hashes of the prediction file and the set manifest.
5. Results reported against the pre-registered thresholds, pass or fail,
   with no post-hoc threshold changes. Failures are analyzed qualitatively
   only; fixes go into a future recipe and a future unseen set.
