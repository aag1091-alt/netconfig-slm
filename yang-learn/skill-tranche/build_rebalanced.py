#!/usr/bin/env python3
"""Build the REBALANCED rule+replay arm (Muse Board #298).

Design (Codex #298, restated in this project's terms): a matched
replay intervention from the same v98 starting weights as the two
completed arms --

  * the 360 rule cases (180 conflict_order + 180
    requirements_reconciliation train records) and the common
    120-record dialect-teaching block are kept INTACT: identical
    records in identical slots to the completed rule-and-format
    arm (tinker-arm-rule/train_arm_rule_chat.jsonl);
  * the rule arm's non-target filler (2,072 - 120 = 1,952 slots
    of corpus format records) is REPLACED by legacy typed_edit
    replay: TRAIN-only records in the plain legacy form defined
    by REPLAY_MANIFEST.json / PAIRED_TYPED_EDIT_DIAGNOSTIC.md --
    positive edits with no `keys` map on any target (key present
    only where the gold carries one, incl. key-less add_entry)
    and negative cases with the string error-code envelope
    (target_not_found / invalid_key);
  * supervised tokens, steps and seed are matched to the
    completed rule arm: N = 2,432 (76 steps at batch 32, 1
    epoch), seed 20261207, supervised-token total matched to
    the rule arm's 236,556 within the EXPERIMENT_PLAN.md
    tolerance (one batch budget = 32 x max completion tokens).

SUPPLY CONSTRAINT found at build time (the reason for the
repetition below): the frozen train pool holds 10,006 typed_edit
records, but only ~657 unique records are in the plain legacy
form -- 9,349 positives use the newer `keys`-map form, the very
form the paired diagnostic implicates in the bench214 losses.
Filling 1,952 filler slots with unique plain-legacy records is
therefore impossible. The filler is the FULL eligible
plain-legacy pool (which includes all 233 REPLAY_MANIFEST rows)
repeated as evenly as possible (copy counts differ by at most
one before token adjustment; per-record copy counts are then
adjusted by +-1 copy to land the supervised-token total on the
rule arm's). No keys-form records are used as filler (they
teach the competing envelope), no other family is used (#298
specifies typed_edit replay), and no paraphrases or direct
variants are created (#298 guardrail). Repetition is the
standard replay mechanism; the bench214 guard remains the
judge of whether it generalizes.

Screens (same discipline as build_arms.py): dedupe by
(id, prompt); candidate-v98 EXCLUSION_LEDGER prompt-hash
exclusion; semantics scan (conflict/contradict/reconcile/
requirement vocabulary); prompt-side exact/normalized overlap
screen against the pinned dev sets, the reserved holdouts
(skill 52+52 + sealed v98 holdout) and NetConfEval inputs --
any hit excludes the record. After assembly, the project's
standard full overlap check runs on the whole arm and the
prompt-side exact/normalized counts are asserted ZERO against
every reference group. No NetConfEval-derived items anywhere.
Reserved holdouts are used only as overlap-check references,
never as data.

Run with the tinker-smoke venv python (needs tinker-cookbook
for the renderer). Deterministic: SEED fixed; every selection,
shuffle and adjustment decision is seeded and recorded in
REBALANCED_MANIFEST.json.
"""
from __future__ import annotations

import hashlib
import json
import random
import re
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent          # skill-tranche/
YL = HERE.parent                                # yang-learn/
CORPUS = YL / "corpus"
PKG_RULE = YL / "tinker-arm-rule"
PKG_OUT = YL / "tinker-arm-replay"

sys.path.insert(0, str(HERE))
import build_arms as ba  # noqa: E402  (overlap kit + token counter)

SEED = ba.SEED                                  # 20261207
N = ba.N                                        # 2432
BATCH_SIZE = ba.BATCH_SIZE                      # 32
DIALECT_N = ba.DIALECT_N                        # 120
RULE_N = ba.RULE_N                              # 360
FILLER_N = N - DIALECT_N - RULE_N               # 1952
MAX_LEN = ba.MAX_LEN
RULE_ARM_TOKENS = 236556                        # ARM_MANIFEST.json (rule arm)


def pair_key(messages) -> str:
    return hashlib.sha256(json.dumps(
        messages, sort_keys=True).encode()).hexdigest()


def classify_plain_legacy(rec) -> str | None:
    """REPLAY_MANIFEST strata classification of a corpus record.
    Returns 'positive_plain_legacy', 'negative_string_error' or
    None (not plain legacy form)."""
    try:
        comp = json.loads(rec["completion"])
    except Exception:
        return None
    if "error" in comp:
        return "negative_string_error" if isinstance(comp["error"], str) \
            else None
    if "edits" in comp:
        edits = comp["edits"]
        if any("keys" in e.get("target", {}) or "keys" in e
               for e in edits):
            return None
        return "positive_plain_legacy"
    return None


def load_te_candidates():
    """All corpus-train typed_edit records, deduped, ledger and
    semantics screens applied (build_arms.load_format_candidates
    discipline, typed_edit only)."""
    ledger_hashes = set()
    ledger = YL / "tinker-candidate-v98" / "EXCLUSION_LEDGER.json"
    for e in json.loads(ledger.read_text())["removed"]:
        ledger_hashes.add(e["prompt_sha256"])
    files = [CORPUS / "train.jsonl"] + sorted(
        p for p in CORPUS.glob("train_v*_additions.jsonl")
        if "combined" not in p.name)
    seen = set()
    kept, stats = [], Counter()
    for path in files:
        for line in path.read_text().splitlines():
            if not line.strip():
                continue
            rec = json.loads(line)
            if rec.get("family") != "typed_edit":
                continue
            stats["read_typed_edit"] += 1
            k = hashlib.sha256(
                (rec["id"] + "\n" + rec["prompt"]).encode()).hexdigest()
            if k in seen:
                stats["dupes"] += 1
                continue
            seen.add(k)
            if hashlib.sha256(rec["prompt"].encode()).hexdigest() \
                    in ledger_hashes:
                stats["excluded_ledger_collision"] += 1
                continue
            text = rec["prompt"] + "\n" + rec["completion"]
            hit = [name for name, pat in ba.EXCLUSION_PATTERNS.items()
                   if pat.search(text)]
            if hit:
                stats["excluded_semantics_scan"] += 1
                for h in hit:
                    stats[f"scan_hit_{h}"] += 1
                continue
            kept.append(rec)
    return kept, dict(stats)


def main() -> int:
    rng = random.Random(SEED)
    refs_raw = ba.reference_sets()
    refs = {name: {"prompts": ba.load_ref(g["prompts"]),
                   "all": ba.load_ref(g["all"])}
            for name, g in refs_raw.items()}

    def screen_bad_groups(messages):
        bad = []
        prompt = next(m["content"] for m in messages
                      if m["role"] == "user")
        for name, ref in refs.items():
            rp = ref["prompts"]
            if hashlib.sha256(prompt.encode()).hexdigest() in rp["sha"] \
                    or ba.norm(prompt) in rp["exact"]:
                bad.append(name)
        return bad

    # ---------- reconstruct the rule arm's slot layout ----------
    rule_manifest = json.loads(
        (PKG_RULE / "ARM_MANIFEST.json").read_text())
    dialect_slots = rule_manifest["matching"]["dialect_slots"]
    rule_slots = rule_manifest["matching"]["substituted_slots"]
    assert len(dialect_slots) == DIALECT_N and len(rule_slots) == RULE_N
    rule_arm = [json.loads(l) for l in
                (PKG_RULE / "train_arm_rule_chat.jsonl")
                .read_text().splitlines() if l.strip()]
    assert len(rule_arm) == N

    block_keys = set()
    for line in (HERE / "dialect_block.jsonl").read_text().splitlines():
        if line.strip():
            block_keys.add(pair_key(json.loads(line)["messages"]))
    rule_src_keys = set()
    for sub in ("conflict_order", "requirements_reconciliation"):
        for line in (HERE / sub / "batch1" / "train.jsonl") \
                .read_text().splitlines():
            if line.strip():
                rule_src_keys.add(pair_key(json.loads(line)["messages"]))

    skeleton = [None] * N     # slot -> fixed record (dialect/rule)
    n_d = n_r = 0
    for i, rec in enumerate(rule_arm):
        k = pair_key(rec["messages"])
        if i in dialect_slots:
            assert k in block_keys, f"slot {i}: expected dialect record"
            skeleton[i] = rec
            n_d += 1
        elif i in rule_slots:
            assert k in rule_src_keys, f"slot {i}: expected rule record"
            skeleton[i] = rec
            n_r += 1
    assert n_d == DIALECT_N and n_r == RULE_N, (n_d, n_r)
    filler_slots = [i for i in range(N) if skeleton[i] is None]
    assert len(filler_slots) == FILLER_N
    print(f"slot layout verified: dialect {n_d} @ fixed slots, "
          f"rule {n_r} @ fixed slots, filler slots {len(filler_slots)}",
          flush=True)

    # ---------- eligible plain-legacy typed_edit pool ----------
    candidates, pool_stats = load_te_candidates()
    eligible, strata_counts = [], Counter()
    n_not_plain = n_screened = 0
    for rec in candidates:
        stratum = classify_plain_legacy(rec)
        if stratum is None:
            n_not_plain += 1
            continue
        msgs = [{"role": "user", "content": rec["prompt"]},
                {"role": "assistant", "content": rec["completion"]}]
        if screen_bad_groups(msgs):
            n_screened += 1
            continue
        eligible.append({"id": rec["id"], "family": "typed_edit",
                         "stratum": stratum, "messages": msgs,
                         "prompt_sha256": hashlib.sha256(
                             rec["prompt"].encode()).hexdigest()})
        strata_counts[stratum] += 1
    pool_stats["not_plain_legacy_form"] = n_not_plain
    pool_stats["excluded_eval_overlap_screen"] = n_screened
    pool_stats["eligible_plain_legacy"] = len(eligible)
    print(f"pool: {pool_stats}", flush=True)
    print(f"strata: {dict(strata_counts)}", flush=True)

    # all 233 REPLAY_MANIFEST rows must be in the eligible pool
    replay = json.loads((HERE / "REPLAY_MANIFEST.json").read_text())
    replay_keys = {(e["id"], e["prompt_sha256"])
                   for entries in replay["strata"].values()
                   for e in entries}
    assert len(replay_keys) == 233, len(replay_keys)
    elig_keys = {(r["id"], r["prompt_sha256"]) for r in eligible}
    missing = replay_keys - elig_keys
    assert not missing, f"replay rows missing from pool: {missing}"
    print("all 233 REPLAY_MANIFEST rows present in eligible pool",
          flush=True)

    # ---------- tokenize ----------
    count = ba.make_token_counter()
    fixed_tokens = 0
    for rec in skeleton:
        if rec is not None:
            sup, total = count(rec["messages"])
            assert total <= MAX_LEN
            fixed_tokens += sup
    filler_target = RULE_ARM_TOKENS - fixed_tokens
    print(f"fixed (dialect+rule) supervised tokens: {fixed_tokens}; "
          f"filler target: {filler_target}", flush=True)
    for r in eligible:
        sup, total = count(r["messages"])
        assert total <= MAX_LEN, r["id"]
        r["sup"] = sup
    unique_total = sum(r["sup"] for r in eligible)
    print(f"eligible unique: {len(eligible)} records, "
          f"{unique_total} supervised tokens", flush=True)

    # ---------- repetition selection with token adjustment ------
    # Copy counts start from the divmod split (record count exact:
    # rem records get cycles+1 copies, the rest cycles). The pool's
    # mean supervised length (~119) exceeds the rule-arm filler's
    # (~106), so uniform repetition overshoots the token target;
    # count-preserving swaps (one copy moved from a longer record
    # to a shorter one, or the reverse) then walk the token total
    # onto the target. Every swap strictly reduces |target - cur|,
    # so the loop terminates; every record keeps >= 1 copy.
    U = len(eligible)
    order = eligible[:]
    rng.shuffle(order)
    cycles, rem = divmod(FILLER_N, U)
    copies = {}
    for j, r in enumerate(order):
        copies[r["id"]] = cycles + (1 if j < rem else 0)
    assert sum(copies.values()) == FILLER_N
    cur = sum(copies[r["id"]] * r["sup"] for r in eligible)
    adjustments = 0
    while cur != filler_target and adjustments < 20000:
        diff = filler_target - cur
        best = None   # (new_abs_diff, donor, receiver)
        if diff < 0:  # shed tokens: copy moves long -> short
            donors = [r for r in order if copies[r["id"]] > 1]
            recvs = order
            for a in donors:
                for b in recvs:
                    if a is b or copies[b["id"]] >= 6:
                        continue
                    nd = abs(diff + a["sup"] - b["sup"])
                    if nd < abs(diff) and (best is None or nd < best[0]):
                        best = (nd, a, b)
        else:         # gain tokens: copy moves short -> long
            donors = [r for r in order if copies[r["id"]] > 1]
            for a in donors:
                for b in order:
                    if a is b or copies[b["id"]] >= 6:
                        continue
                    nd = abs(diff - b["sup"] + a["sup"])
                    if nd < abs(diff) and (best is None or nd < best[0]):
                        best = (nd, a, b)
        if best is None:
            break
        _, donor, recv = best
        copies[donor["id"]] -= 1
        copies[recv["id"]] += 1
        cur += recv["sup"] - donor["sup"]
        adjustments += 1
    assert sum(copies.values()) == FILLER_N
    filler_tokens = cur
    delta = (fixed_tokens + filler_tokens) - RULE_ARM_TOKENS
    max_completion = max([r["sup"] for r in eligible] +
                         [1])
    tolerance = BATCH_SIZE * 640   # rule arm's max completion
    print(f"repetition: base cycles={cycles} rem={rem}, "
          f"adjustments={adjustments}, filler tokens={filler_tokens}, "
          f"arm total={fixed_tokens + filler_tokens}, "
          f"delta vs rule arm={delta}, tolerance={tolerance}",
          flush=True)
    assert abs(delta) < tolerance, (delta, tolerance)
    copy_hist = Counter(copies.values())
    print(f"copy-count histogram: {dict(sorted(copy_hist.items()))}",
          flush=True)

    # ---------- assemble ----------
    filler_records = []
    for r in order:
        for c in range(copies[r["id"]]):
            filler_records.append({**r, "copy": c})
    assert len(filler_records) == FILLER_N, len(filler_records)
    rng.shuffle(filler_records)
    arm = skeleton[:]
    for slot, rec in zip(filler_slots, filler_records):
        arm[slot] = {"messages": rec["messages"]}
    assert all(a is not None for a in arm) and len(arm) == N
    arm_total = fixed_tokens + filler_tokens

    # ---------- full standard overlap check on the assembled arm
    def arm_overlap(records):
        prompts = [m["content"] for r in records for m in r["messages"]
                   if m["role"] == "user"]
        texts = [m["content"] for r in records for m in r["messages"]]
        out = {}
        for name, ref in refs.items():
            entry = {"prompts": ba.check_texts(prompts, ref["prompts"]),
                     "all_texts": ba.check_texts(texts, ref["all"])}
            hits = [m["content"] for r in records for m in r["messages"]
                    if m["role"] == "assistant"
                    and hashlib.sha256(m["content"].encode()).hexdigest()
                    in ref["all"]["sha"]]
            entry["assistant_exact_matches"] = {
                "count": len(hits),
                "distinct_examples": sorted(set(hits))[:5]}
            out[name] = entry
        return out

    overlap = arm_overlap(arm)
    for gname, entry in overlap.items():
        res = entry["prompts"]
        assert res["sha256_exact"] == 0, (gname, res)
        assert res["normalized_exact"] == 0, (gname, res)
    print("overlap prompt-side exact/normalized: 0 everywhere "
          "(asserted)", flush=True)

    # ---------- write outputs ----------
    PKG_OUT.mkdir(parents=True, exist_ok=True)
    out_path = PKG_OUT / "train_arm_replay_chat.jsonl"
    with open(out_path, "w") as f:
        for rec in arm:
            f.write(json.dumps({"messages": rec["messages"]}) + "\n")
    out_sha = hashlib.sha256(out_path.read_bytes()).hexdigest()

    import subprocess
    head = subprocess.run(["git", "rev-parse", "HEAD"], cwd=YL.parent,
                          capture_output=True, text=True).stdout.strip()
    ordered_ids = []
    fill_by_slot = {slot: rec for slot, rec in zip(filler_slots,
                                                   filler_records)}
    rule_ids = rule_manifest["ordered_record_ids"]
    for i in range(N):
        if i in fill_by_slot:
            r = fill_by_slot[i]
            ordered_ids.append(f"{r['id']}#copy{r['copy']}")
        else:
            ordered_ids.append(rule_ids[i])

    manifest = {
        "experiment": "rebalanced rule+replay arm (Muse Board #298; "
                      "follow-on to EXPERIMENT_PLAN.md)",
        "arm": "rule-and-format + legacy typed_edit replay filler",
        "seed": SEED,
        "base_model": ba.FREE_MODEL_ID,
        "seed_checkpoint": ba.SEED_CHECKPOINT,
        "design": {
            "rule_records": "360 skill-tranche train records, "
                            "identical records in identical slots "
                            "to the completed rule-and-format arm",
            "dialect_block": "120 transcription records, identical "
                             "records in identical slots to both "
                             "completed arms",
            "filler": "1,952 slots of TRAIN-only plain-legacy "
                      "typed_edit replay (REPLAY_MANIFEST strata): "
                      "the full eligible unique pool repeated as "
                      "evenly as token matching allows",
            "filler_rationale": (
                "Supply constraint: only "
                f"{U} unique plain-legacy typed_edit records exist "
                "in the frozen train pool (9,349 of 10,006 "
                "typed_edit records use the newer keys-map form "
                "implicated by PAIRED_TYPED_EDIT_DIAGNOSTIC.md). "
                "Unique-only fill of 1,952 slots is impossible; "
                "keys-form filler would teach the competing "
                "envelope, and #298 specifies typed_edit replay "
                "only, with no paraphrases or variants. The "
                "eligible pool is therefore repeated. Copy counts "
                "start from the even divmod split (x3/x2), but the "
                "pool's mean supervised length (~119 tokens) "
                "exceeds the rule-arm filler's (~106), so even "
                "repetition overshoots the token target beyond "
                "the plan tolerance; count-preserving swaps then "
                "concentrate copies onto shorter records (cap 6, "
                "floor 1 -- see matching.copy_count_histogram) "
                "until the supervised-token total matches the "
                "rule arm's exactly. Every eligible record keeps "
                "at least one copy."),
            "replay_manifest_rows_included": 233,
        },
        "format_pool": {"families": ["typed_edit"],
                        "strata": dict(strata_counts),
                        "stats": pool_stats},
        "matching": {
            "n_records": N,
            "batch_size": BATCH_SIZE,
            "steps": N // BATCH_SIZE,
            "supervised_tokens_rule_arm": RULE_ARM_TOKENS,
            "supervised_tokens_this_arm": arm_total,
            "token_delta_vs_rule_arm": delta,
            "tolerance_one_batch_budget": tolerance,
            "within_tolerance": abs(delta) < tolerance,
            "fixed_slots_identical_to_rule_arm": DIALECT_N + RULE_N,
            "dialect_slots": dialect_slots,
            "rule_slots": rule_slots,
            "unique_filler_records": U,
            "filler_slots": FILLER_N,
            "copy_count_histogram": dict(sorted(copy_hist.items())),
            "token_adjustment_steps": adjustments,
        },
        "output_file": "tinker-arm-replay/train_arm_replay_chat.jsonl",
        "output_sha256": out_sha,
        "ordered_record_ids": ordered_ids,
        "overlap_vs_reference_sets": overlap,
        "repo_head_at_build": head,
    }
    (PKG_OUT / "REBALANCED_MANIFEST.json").write_text(
        json.dumps(manifest, indent=1) + "\n")
    print(json.dumps(manifest["matching"], indent=1))
    print("overlap:", json.dumps(overlap))
    print(f"wrote {out_path} sha256={out_sha}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
