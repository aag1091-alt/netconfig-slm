#!/usr/bin/env python3
"""Corpus v43 generator — DEPTH tranche 41 (IV + SR/TE, IS-IS
rest-of-tree).

Plan: yang-learn/CORPUS_V43_PLAN.md. Corpus v1–v42 files are
FROZEN: this file never writes to any earlier corpus file. New
artifacts only: corpus/parts_v43/*.jsonl, corpus/instances_v43/,
corpus/holdout_v43.jsonl, corpus/train_v43_additions.jsonl,
corpus/dev_v43_additions.jsonl, corpus/manifest_v43_addendum.json.

Facts ONLY from pyang (wide load, via gen_corpus_v4.wide_facts);
verdicts ONLY from yangson against the scoped library
(scoped-library.json, unmodified — blocker B1 stands: BGP/RIP are
PM-only). Intended labels yangson disagrees with are DROPPED,
never relabeled. Holdout-v43 reservations (plan §2) are fixed in
this file's constants and the holdout is generated BEFORE train
parts.
"""
from __future__ import annotations

import json
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "coverage"))
import gen_corpus_v4 as V4          # noqa: E402

CORPUS = HERE / "corpus"
PARTS = CORPUS / "parts_v43"
INST = CORPUS / "instances_v43"
HOLDOUT_FILE = CORPUS / "holdout_v43.jsonl"
ROOT = V4.ROOT
MODEL = V4.MODEL
V4.INST = INST  # validate4 writes instance files under instances_v43

load_jsonl = V4.load_jsonl


def prior_files() -> list[Path]:
    files = [p for p in sorted(CORPUS.glob("*.jsonl"))
             if "_v43_" not in p.name and p.name != "holdout_v43.jsonl"]
    for d in sorted(CORPUS.glob("parts_v*")):
        if d.name != "parts_v43":
            files += sorted(d.glob("*.jsonl"))
    files += [HERE / "held_out.jsonl", HERE / "records.jsonl"]
    return [f for f in files if f.exists()]


def part_files() -> list[Path]:
    return sorted(PARTS.glob("*.jsonl")) if PARTS.exists() else []


def all_files(exclude: Path | None = None) -> list[Path]:
    files = prior_files() + part_files()
    if HOLDOUT_FILE.exists():
        files.append(HOLDOUT_FILE)
    return [f for f in files if exclude is None or f != exclude]


def all_prompts(exclude: Path | None = None) -> set[str]:
    out = set()
    for fn in all_files(exclude):
        for r in load_jsonl(fn):
            out.add(r["prompt"])
    return out


def dedupe(records, prompts):
    return V4.dedupe(records, prompts)


def assign_splits(records, quota: int) -> None:
    V4.assign_splits(records, quota)


def write_part(name: str, records: list[dict]) -> Path:
    PARTS.mkdir(parents=True, exist_ok=True)
    out = PARTS / f"{name}.jsonl"
    with out.open("w") as fh:
        for r in records:
            fh.write(json.dumps(r) + "\n")
    return out


def batch_guard(name: str, force: bool) -> bool:
    p = PARTS / f"{name}.jsonl"
    if p.exists() and not force:
        print(f"batch {name}: part file exists "
              f"({len(load_jsonl(p))} records) — skipping "
              f"(use --force to regenerate)")
        return False
    return True


def report(name: str, stats: dict) -> dict:
    print(f"{name}:", json.dumps(stats))
    return stats


# ------------------------------------------------------------ reservations
# Plan §2: train NETs are the v22 train NETs (train material,
# companions only); holdout NETs are NEW 49.0098.* — never in any
# train record; holdout value pools are disjoint from train pools.
NET1 = "49.0001.1921.6800.1001.00"
NET2 = "49.0001.1921.6800.1002.00"
NET3 = "49.0002.1921.6800.2001.00"
TRAIN_NETS = (NET1, NET2, NET3)
HO_NET_A = "49.0098.1000.0000.9801.00"
HO_NET_B = "49.0098.1000.0000.9802.00"
HOLDOUT_NETS = (HO_NET_A, HO_NET_B)


def assert_train_clean(records, where: str) -> None:
    for r in records:
        blob = r["prompt"] + r["completion"]
        if "49.0098" in blob:
            raise SystemExit(
                f"{where}: record {r['id']} uses holdout NET prefix")
        for net in HOLDOUT_NETS:
            if net in blob:
                raise SystemExit(
                    f"{where}: record {r['id']} uses holdout NET {net}")


# ------------------------------------------------------------ IS-IS states
ISISQ = "Cisco-IOS-XE-isis:isis"
P_ISIS = "/native/router/isis"


def _pretty(state) -> str:
    return json.dumps(state, indent=1)


def _isis_state(proc: dict) -> dict:
    return {ROOT: {"router": {ISISQ: proc}}}


def _nest(segs, v, extra=None):
    """Build the nested proc dict for a leaf at segs with value v.
    v=None removes the leaf (extras at the leaf's parent remain)."""
    if len(segs) == 1:
        out = dict(extra) if extra else {}
        if v is not None:
            out[segs[0]] = v
        return out
    inner = _nest(segs[1:], v, extra)
    # v=None (unset): keep the (possibly empty) parent chain — the
    # v4 applier pops the leaf and leaves empty parents, and the
    # after states must match that exactly
    return {segs[0]: inner}


_TRANSP_INDEX: dict = {}


def _src_for(path, facts, revs):
    if not _TRANSP_INDEX:
        for full, f in facts.items():
            _TRANSP_INDEX.setdefault(f["transp"], full)
    full = _TRANSP_INDEX.get(path)
    if full is not None:
        return {"modules": V4.src_modules([full], facts, revs)}
    return {"modules": V4.src_modules_any([path], revs)}


# ------------------------------------------------------------ IV records
def _iv_rec43(rid, cls, label, state, intended, violated, expected_node,
              path, facts, revs, group, inst_subdir, origin) -> dict:
    return {
        "id": rid, "family": "instance_validity",
        "origin": origin,
        "scenario_group": group,
        "prompt": (f"Is this configuration instance valid against "
                   f"{MODEL}? Answer valid or invalid, and if invalid "
                   f"name the single rule it breaks.\n\n"
                   f"Instance ({label}):\n{_pretty(state)}"),
        "completion": ("Valid." if intended == "valid"
                       else f"Invalid — {violated}."),
        "fact": {"instance_ref": rid, "intended_verdict": intended,
                 "violated_rule": violated,
                 "expected_node": expected_node,
                 "constraint_class": cls,
                 "instance_file": (f"instances_v43/{inst_subdir}/"
                                   f"{rid}-inst.json"),
                 "path": path},
        "source": _src_for(path, facts, revs),
        "validation": None,
        "_instance": state}


# Range classes probed GO in plan §1:
# (cls, segs, noun, type_text, extra_at_parent,
#  train_bad, train_valid, holdout_bad, holdout_valid)
RANGE_SPECS = [
    ("isis43_priority_range", ("priority",), "priority",
     "uint8 range 0..127", None,
     (128, 255), (0, 127, 64, 100), (150,), (7, 33)),
    ("isis43_maxpaths_range", ("maximum-paths",), "maximum-paths",
     "uint32 range 1..32", None,
     (0, 33), (1, 32, 8, 16), (64,), (4, 24)),
    ("isis43_adj_stagger_range",
     ("adjacency", "stagger", "init-number"),
     "adjacency/stagger/init-number", "uint32 range 2..64", None,
     (1, 65), (2, 64, 10, 32), (100,), (5, 50)),
    ("isis43_prc_interval_range", ("prc-interval", "interval"),
     "prc-interval/interval", "uint32 range 1..120", None,
     (0, 121), (1, 120, 30, 60), (200,), (15, 90)),
    ("isis43_prc_initwait_range", ("prc-interval", "initial-wait"),
     "prc-interval/initial-wait", "uint32 range 1..120000", None,
     (0, 120001), (1, 120000, 5000, 10000), (200000,), (2500, 60000)),
    ("isis43_prc_minwait_range", ("prc-interval", "minimum-wait"),
     "prc-interval/minimum-wait", "uint32 range 1..120000", None,
     (0, 120001), (1, 120000, 1000, 2000), (150000,), (500, 30000)),
    ("isis43_lspff_maxtx_range",
     ("lsp-fast-flooding", "max-lsp-tx"),
     "lsp-fast-flooding/max-lsp-tx", "uint32 range 33..5000", None,
     (32, 5001), (33, 5000, 100, 1000), (10,), (50, 4000)),
    ("isis43_lspff_delay_range",
     ("lsp-fast-flooding", "remote-psnp-delay"),
     "lsp-fast-flooding/remote-psnp-delay",
     "uint32 range 1..10000", None,
     (0, 10001), (1, 10000, 500, 2500), (20000,), (250, 7500)),
    ("isis43_dist_ip_range",
     ("distance", "ip-distance", "number"),
     "distance/ip-distance/number", "uint8 range 1..255", None,
     (0, 256), (1, 255, 115, 110), (300,), (90, 200)),
    ("isis43_dist_clns_range",
     ("distance", "clns-distance", "number"),
     "distance/clns-distance/number", "uint8 range 1..255", None,
     (0, 256), (1, 255, 120, 130), (999,), (80, 210)),
    ("isis43_update_queue_range", ("update-queue-depth",),
     "update-queue-depth", "uint32 range 1..2147483647", None,
     (0, 2147483648), (1, 2147483647, 1000, 5000),
     (3000000000,), (777, 123456)),
    ("isis43_skeptical_range", ("skeptical", "interval"),
     "skeptical/interval", "uint16 range 0..1440", None,
     (1441, -1), (0, 1440, 60, 720), (5000,), (30, 1000)),
    ("isis43_uloop_range",
     ("uloop-ribupdate", "microloop", "avoidance",
      "rib-update-delay"),
     "uloop-ribupdate/microloop/avoidance/rib-update-delay",
     "uint32 range 1..600000", None,
     (0, 600001), (1, 600000, 5000, 10000), (999999,),
     (2500, 300000)),
    ("isis43_mpls_scanner_interval_range",
     ("mpls", "traffic-eng", "scanner", "interval"),
     "mpls/traffic-eng/scanner/interval", "uint32 range 1..60",
     None, (0, 61), (1, 60, 15, 30), (100,), (10, 45)),
    ("isis43_mpls_scanner_maxflash_range",
     ("mpls", "traffic-eng", "scanner", "max-flash",
      "max-flash-value"),
     "mpls/traffic-eng/scanner/max-flash/max-flash-value",
     "uint32 range 0..200", None,
     (201, 500), (0, 200, 50, 100), (300,), (25, 150)),
    ("isis43_redist_maxprefix_num_range",
     ("redistribute", "maximum-prefix", "number"),
     "redistribute/maximum-prefix/number",
     "uint32 range 1..4294967295", None,
     (0, 4294967296), (1, 4294967295, 1000, 10000),
     (5000000000,), (500, 99999)),
    ("isis43_redist_maxprefix_thr_range",
     ("redistribute", "maximum-prefix", "threshold-value"),
     "redistribute/maximum-prefix/threshold-value",
     "uint32 range 1..100", None,
     (0, 101), (1, 100, 50, 75), (200,), (25, 90)),
    ("isis43_redist_connected_metric_range",
     ("redistribute", "connected", "metric"),
     "redistribute/connected/metric",
     "uint32 range 0..4261412864", None,
     (4261412865, 5000000000), (0, 4261412864, 100, 1000),
     (9999999999,), (500, 123456)),
    ("isis43_tiebreak_down_range",
     ("fast-reroute", "tie-break", "level-1", "downstream"),
     "fast-reroute/tie-break/level-1/downstream",
     "uint8 range 1..255", None,
     (0, 256), (1, 255, 10, 100), (300,), (20, 200)),
    ("isis43_tilfa_maxmetric_range",
     ("fast-reroute", "ti-lfa", "level-1", "maximum-metric"),
     "fast-reroute/ti-lfa/level-1/maximum-metric",
     "uint32 range 1..4294967295", None,
     (0, 4294967296), (1, 4294967295, 1000, 5000),
     (6000000000,), (777, 54321)),
    ("isis43_setsa_max_range",
     ("set-sa-bit", "intervals", "maximum"),
     "set-sa-bit/intervals/maximum", "uint32 range 1..3600",
     {"start": 10, "clear": 100},
     (0, 3601), (1, 3600, 100, 500), (7200,), (250, 1000)),
    ("isis43_distribute_throttle_range",
     ("distribute", "link-state", "link-state-only-levels",
      "throttle"),
     "distribute/link-state/link-state-only-levels/throttle",
     "uint8 range 5..20", {"levels": "level-1"},
     (4, 21), (5, 20, 10, 15), (100,), (7, 12)),
]

SPEC_BY_CLS = {s[0]: s for s in RANGE_SPECS}
P_AREA_ENC = "/native/router/isis/area-password/encrypt"


def _spec_path(spec) -> str:
    return P_ISIS + "/" + "/".join(spec[1])


def _spec_parent_path(spec) -> str:
    if len(spec[1]) == 1:
        return P_ISIS
    return P_ISIS + "/" + "/".join(spec[1][:-1])


def _range_cases(spec, bad_values, valid_values, companion_net=None):
    cls, segs, noun, ttext = spec[0], spec[1], spec[2], spec[3]
    extra = spec[4]
    path = _spec_path(spec)
    node = f"/{segs[-1]}}}"
    cases = []
    for bad in bad_values:
        proc = _nest(segs, bad, extra)
        if companion_net:
            proc = {**proc, "net": [{"tag": companion_net}]}
        cases.append((cls, f"IS-IS process with {noun} {bad}",
                      _isis_state(proc), "invalid",
                      f"isis {noun} is {ttext}; {bad} is outside "
                      f"the range", node, path))
    for good in valid_values:
        proc = _nest(segs, good, extra)
        cases.append((cls, f"IS-IS process with {noun} {good}",
                      _isis_state(proc), "valid", None, node, path))
    return cases


def _enum_cases_train():
    cases = []

    def add(label, proc, intended, violated):
        cases.append(("isis43_area_encrypt_enum", label,
                      _isis_state(proc), intended, violated,
                      "/encrypt}", P_AREA_ENC))

    for bad in ("7", "1"):
        add(f"IS-IS process with area-password encrypt {bad}",
            {"area-password": {"encrypt": bad}}, "invalid",
            "isis area-password/encrypt is an enumeration {0, 6}; "
            f"'{bad}' is not a member")
    for good in ("0", "6"):
        add(f"IS-IS process with area-password encrypt {good}",
            {"area-password": {"encrypt": good}}, "valid", None)
    return cases


def _enum_cases_holdout():
    cases = []

    def add(label, proc, intended, violated):
        cases.append(("isis43_area_encrypt_enum", label,
                      _isis_state(proc), intended, violated,
                      "/encrypt}", P_AREA_ENC))

    add("IS-IS process with area-password encrypt 9 (holdout)",
        {"area-password": {"encrypt": "9"}}, "invalid",
        "isis area-password/encrypt is an enumeration {0, 6}; "
        "'9' is not a member")
    add("IS-IS process with area-password encrypt 6 (holdout)",
        {"area-password": {"encrypt": "6"}, "priority": 7},
        "valid", None)
    return cases


def _isis_iv_cases_train():
    cases = []
    for spec in RANGE_SPECS:
        bad, valid = spec[5], spec[6]
        cases += _range_cases(spec, bad, valid[:2])
        cases += _range_cases(spec, bad, valid[2:],
                              companion_net=NET1)
    cases += _enum_cases_train()
    return cases


def _isis_iv_cases_holdout():
    cases = []
    for spec in RANGE_SPECS:
        cases += _range_cases(spec, spec[7], spec[8])
    cases += _enum_cases_holdout()
    return cases


# ---------------------------------------------------------------- SR/TE
def _srte_pair43(sr_id, te_id, template, variant, sentence, before,
                 after, edits, edited_full, facts, revs,
                 inst_subdir, origin, group_prefix):
    group = f"{group_prefix}:{template}:v{variant}"
    state_txt = _pretty(before)
    bmap, amap = V4._leaf_map(before), V4._leaf_map(after)
    changed = sorted(p for p in set(bmap) | set(amap)
                     if bmap.get(p) != amap.get(p))
    preserved = sorted(p for p in bmap
                       if p in amap and bmap[p] == amap[p])
    src = _src_for(edited_full, facts, revs)
    sr = {
        "id": sr_id, "family": "state_reconstruction",
        "origin": origin, "task_form": "full_state",
        "executable_on_device": False, "scenario_group": group,
        "prompt": (f"Apply this edit to the configuration state and "
                   f"return the full resulting state. Preserve every "
                   f"value the edit does not change.\n\nEdit: "
                   f"{sentence}\n\nState:\n{state_txt}"),
        "completion": _pretty(after),
        "fact": {"edited_path": edited_full,
                 "changed_paths": changed,
                 "preserved_paths": preserved,
                 "schema_only_reason": None,
                 "edits": edits,
                 "before_file": (f"instances_v43/{inst_subdir}/"
                                 f"{sr_id}-before.json"),
                 "after_file": (f"instances_v43/{inst_subdir}/"
                                f"{sr_id}-after.json")},
        "source": src, "validation": None,
        "_before": before, "_after": after}
    te = {
        "id": te_id, "family": "typed_edit",
        "origin": origin, "task_form": "edit_spec",
        "executable_on_device": False, "scenario_group": group,
        "prompt": (f"Return the typed edit that transforms the state "
                   f"below as instructed — the edit operations only, "
                   f"not the full state. Each edit names its target "
                   f"list and key. Preserve every value the edit does "
                   f"not touch.\n\nEdit: {sentence}\n\nState:\n"
                   f"{state_txt}"),
        "completion": _pretty({"edits": edits}),
        "fact": {"edits": edits, "edited_path": edited_full,
                 "before_file": (f"instances_v43/{inst_subdir}/"
                                 f"{te_id}-before.json"),
                 "after_file": (f"instances_v43/{inst_subdir}/"
                                f"{te_id}-after.json")},
        "source": src, "validation": None,
        "_before": before, "_after": after}
    return sr, te


# scenario pools: (cls, [values]) — variant i uses pool[i] (old /
# added / removed) and pool[i+1] (new) for set scenarios
SET_POOLS = [
    ("isis43_priority_range", [64, 100, 0, 127, 32]),
    ("isis43_maxpaths_range", [8, 16, 1, 32, 24]),
    ("isis43_prc_interval_range", [30, 60, 1, 120, 90]),
    ("isis43_lspff_maxtx_range", [100, 1000, 33, 5000, 250]),
    ("isis43_dist_ip_range", [115, 110, 1, 255, 90]),
    ("isis43_update_queue_range", [1000, 5000, 1, 2147483647, 777]),
    ("isis43_skeptical_range", [60, 720, 0, 1440, 30]),
    ("isis43_uloop_range", [5000, 10000, 1, 600000, 2500]),
    ("isis43_redist_maxprefix_num_range",
     [1000, 10000, 1, 4294967295, 500]),
    ("isis43_tiebreak_down_range", [10, 100, 1, 255, 20]),
    ("isis43_adj_stagger_range", [10, 32, 2, 64, 5]),
    ("isis43_mpls_scanner_interval_range", [15, 30, 1, 60, 45]),
]
ADD_POOLS = [
    ("isis43_prc_initwait_range", [5000, 10000, 1, 120000, 2500]),
    ("isis43_lspff_delay_range", [500, 2500, 1, 10000, 250]),
    ("isis43_dist_clns_range", [120, 130, 1, 255, 80]),
    ("isis43_mpls_scanner_maxflash_range", [50, 100, 0, 200, 25]),
    ("isis43_redist_connected_metric_range",
     [100, 1000, 0, 4261412864, 500]),
    ("isis43_tilfa_maxmetric_range", [1000, 5000, 1, 4294967295, 777]),
]
UNSET_POOLS = [
    ("isis43_prc_minwait_range", [1000, 2000, 1, 120000, 500]),
    ("isis43_redist_maxprefix_thr_range", [50, 75, 1, 100, 25]),
    ("isis43_setsa_max_range", [100, 500, 1, 3600, 250]),
    ("isis43_distribute_throttle_range", [10, 15, 5, 20, 7]),
]

HO_SET = [
    ("isis43_priority_range", 7, 33),
    ("isis43_maxpaths_range", 4, 24),
    ("isis43_prc_interval_range", 15, 90),
    ("isis43_lspff_maxtx_range", 50, 4000),
    ("isis43_dist_ip_range", 90, 200),
    ("isis43_update_queue_range", 777, 123456),
]
HO_ADD = [
    ("isis43_prc_initwait_range", 60000),
    ("isis43_lspff_delay_range", 7500),
    ("isis43_dist_clns_range", 210),
    ("isis43_mpls_scanner_maxflash_range", 150),
    ("isis43_redist_connected_metric_range", 123456),
    ("isis43_tilfa_maxmetric_range", 54321),
]
HO_UNSET = [
    ("isis43_prc_minwait_range", 30000),
    ("isis43_redist_maxprefix_thr_range", 90),
    ("isis43_setsa_max_range", 1000),
    ("isis43_distribute_throttle_range", 12),
]

TRAIN_VARIANT_NETS = (NET1, NET2, NET3, NET2)


def _scenarios_for(net, idx_pairs, add_vals, unset_vals, variant):
    """Build (template, variant, sentence, before, after, edits,
    edited) tuples from explicit (cls, old, new) / (cls, value)
    lists."""
    out = []
    base = {"net": [{"tag": net}]}
    for cls, old, new in idx_pairs:
        spec = SPEC_BY_CLS[cls]
        segs, noun, extra = spec[1], spec[2], spec[4]
        path, parent = _spec_path(spec), _spec_parent_path(spec)
        before_p = {**base, **_nest(segs, old, extra)}
        after_p = {**base, **_nest(segs, new, extra)}
        out.append((f"isis43_set_{segs[-1].replace('-', '_')}",
                    variant,
                    f"Set the IS-IS {noun} from {old} to {new}. "
                    f"Change nothing else.",
                    _isis_state(before_p), _isis_state(after_p),
                    [V4._edit(path, "set", parent, {}, {},
                              old=old, new=new)], path))
    for cls, new in add_vals:
        spec = SPEC_BY_CLS[cls]
        segs, noun, extra = spec[1], spec[2], spec[4]
        path, parent = _spec_path(spec), _spec_parent_path(spec)
        after_p = {**base, **_nest(segs, new, extra)}
        out.append((f"isis43_add_{segs[-1].replace('-', '_')}",
                    variant,
                    f"Configure the IS-IS {noun} to {new}. "
                    f"Change nothing else.",
                    _isis_state(base), _isis_state(after_p),
                    [V4._edit(path, "set", parent, {}, {},
                              new=new)], path))
    for cls, old in unset_vals:
        spec = SPEC_BY_CLS[cls]
        segs, noun, extra = spec[1], spec[2], spec[4]
        path, parent = _spec_path(spec), _spec_parent_path(spec)
        before_p = {**base, **_nest(segs, old, extra)}
        after_p = {**base, **_nest(segs, None, extra)}
        out.append((f"isis43_unset_{segs[-1].replace('-', '_')}",
                    variant,
                    f"Remove the IS-IS {noun} setting (currently "
                    f"{old}) so it returns to its default. Change "
                    f"nothing else.",
                    _isis_state(before_p), _isis_state(after_p),
                    [V4._edit(path, "unset", parent, {}, {},
                              old=old)], path))
    return out


def _train_scenarios():
    out = []
    for v in range(4):
        net = TRAIN_VARIANT_NETS[v]
        pairs = [(cls, pool[v], pool[v + 1])
                 for cls, pool in SET_POOLS]
        adds = [(cls, pool[v]) for cls, pool in ADD_POOLS]
        unsets = [(cls, pool[v]) for cls, pool in UNSET_POOLS]
        out += _scenarios_for(net, pairs, adds, unsets, v)
    return out


def _holdout_scenarios():
    return _scenarios_for(HO_NET_A, HO_SET, HO_ADD, HO_UNSET, 0)


# ------------------------------------------------------------ batches
def gen_iv(force: bool = False) -> dict:
    if not batch_guard("iv_isis_rest", force):
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    records = []
    for cls, label, state, intended, violated, node, path in \
            _isis_iv_cases_train():
        rid = f"V43-IV-{len(records) + 1:04d}"
        records.append(_iv_rec43(
            rid, cls, label, state, intended, violated, node, path,
            facts, revs, f"iv43:{cls}", "iv43",
            "template_instance_v43"))
    kept, drops = V4.validate4(records, "iv43")
    kept, n_dedup = dedupe(kept, all_prompts(
        exclude=PARTS / "iv_isis_rest.jsonl"))
    assert_train_clean(kept, "iv_isis_rest")
    assign_splits(kept, quota=16)
    write_part("iv_isis_rest", kept)
    return report("iv_isis_rest", {
        "generated": len(records), "yangson_drops": drops,
        "deduped": n_dedup, "final": len(kept),
        "verdicts": dict(Counter(
            r["fact"]["intended_verdict"] for r in kept)),
        "splits": dict(Counter(r["split"] for r in kept))})


def gen_srte(force: bool = False) -> dict:
    if not batch_guard("srte_isis_rest", force):
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    records = []
    for template, variant, sentence, before, after, edits, edited in \
            _train_scenarios():
        sr, te = _srte_pair43(
            f"V43-SR-{len(records) + 1:04d}",
            f"V43-TE-{len(records) + 2:04d}",
            template, variant, sentence, before, after, edits,
            edited, facts, revs, "srte43",
            "template_instance_v43", "scen43")
        records += [sr, te]
    kept, drops = V4.validate4(records, "srte43",
                               applier=V4.apply_edit)
    kept, n_dedup = dedupe(kept, all_prompts(
        exclude=PARTS / "srte_isis_rest.jsonl"))
    assert_train_clean(kept, "srte_isis_rest")
    assign_splits(kept, quota=10)
    write_part("srte_isis_rest", kept)
    return report("srte_isis_rest", {
        "generated": len(records), "yangson_drops": drops,
        "deduped": n_dedup, "final": len(kept),
        "families": dict(Counter(r["family"] for r in kept)),
        "splits": dict(Counter(r["split"] for r in kept))})


# ------------------------------------------------------------ holdout-v43
def gen_holdout(force: bool = False) -> dict:
    if HOLDOUT_FILE.exists() and not force:
        print(f"holdout: file exists "
              f"({len(load_jsonl(HOLDOUT_FILE))} records) — skipping")
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    out: list[dict] = []

    iv_recs = []
    for cls, label, state, intended, violated, node, path in \
            _isis_iv_cases_holdout():
        rid = f"V43-HIV-{len(iv_recs) + 1:03d}"
        r = _iv_rec43(rid, cls, label, state, intended, violated,
                      node, path, facts, revs, f"hiv43:{cls}",
                      "iv43_holdout", "template_instance_v43_holdout")
        r["split"] = "held_out_v43"
        iv_recs.append(r)
    iv_kept, iv_drops = V4.validate4(iv_recs, "iv43_holdout")

    srte_recs = []
    for template, variant, sentence, before, after, edits, edited in \
            _holdout_scenarios():
        sr, te = _srte_pair43(
            f"V43-HSR-{len(srte_recs) + 1:03d}",
            f"V43-HTE-{len(srte_recs) + 2:03d}",
            template, variant, sentence, before, after, edits,
            edited, facts, revs, "srte43_holdout",
            "template_instance_v43_holdout", "hscen43")
        for r in (sr, te):
            r["split"] = "held_out_v43"
        srte_recs += [sr, te]
    srte_kept, srte_drops = V4.validate4(
        srte_recs, "srte43_holdout", applier=V4.apply_edit)

    out += iv_kept + srte_kept
    prompts = all_prompts(exclude=HOLDOUT_FILE)
    kept, n_overlap = dedupe(out, prompts)
    if n_overlap:
        raise SystemExit(f"holdout overlap: {n_overlap} prompts "
                         f"collide with prior files")
    HOLDOUT_FILE.write_text(
        "".join(json.dumps(r) + "\n" for r in kept))
    return report("holdout", {
        "final": len(kept),
        "by_family": dict(Counter(r["family"] for r in kept)),
        "iv_drops": iv_drops, "srte_drops": srte_drops,
        "overlap_dropped": n_overlap})


# ------------------------------------------------------------ finalize
PART_NAMES = ("iv_isis_rest", "srte_isis_rest")


def gen_finalize() -> dict:
    import subprocess
    parts = {}
    for name in PART_NAMES:
        p = PARTS / f"{name}.jsonl"
        if not p.exists():
            raise SystemExit(f"missing part file {p}")
        parts[name] = load_jsonl(p)
    all_v43 = [r for name in PART_NAMES for r in parts[name]]
    ids = [r["id"] for r in all_v43]
    if len(ids) != len(set(ids)):
        raise SystemExit("duplicate record ids across v43 parts")
    train_add = sorted((r for r in all_v43 if r["split"] == "train"),
                       key=lambda r: r["id"])
    dev_add = sorted((r for r in all_v43 if r["split"] == "dev"),
                     key=lambda r: r["id"])
    for fname, recs in (("train_v43_additions.jsonl", train_add),
                        ("dev_v43_additions.jsonl", dev_add)):
        (CORPUS / fname).write_text(
            "".join(json.dumps(r) + "\n" for r in recs))
    holdout = load_jsonl(HOLDOUT_FILE)

    def coverage(files, out_name):
        cov_out = Path(f"/tmp/v43cov/{out_name}")
        cov_out.parent.mkdir(parents=True, exist_ok=True)
        cmd = [sys.executable, str(HERE / "v3_coverage.py"),
               "--cache", str(V4.COV_CACHE),
               "--files"] + [str(f) for f in files] + \
              ["--out", str(cov_out)]
        subprocess.run(cmd, check=True, capture_output=True,
                       text=True)
        return json.loads(cov_out.read_text())

    base_files = [CORPUS / "train_v3_combined.jsonl"]
    for n in range(4, 43):
        base_files += [CORPUS / f"train_v{n}_additions.jsonl",
                       CORPUS / f"dev_v{n}_additions.jsonl"]
    before = coverage(base_files, "before43.json")
    after = coverage(base_files + [CORPUS / "train_v43_additions.jsonl",
                                   CORPUS / "dev_v43_additions.jsonl"],
                     "after43.json")
    addendum = {
        "corpus": "v43 additions (tranche 41, DEPTH, IV + SR/TE, "
                  "router IS-IS rest-of-tree only; train/dev only; "
                  "benchmark v1, corpora v1-v42 and holdouts "
                  "v3-v42 frozen, untouched; no new combined file "
                  "— the v3 combined train remains the checkpoint)",
        "generator": "gen_corpus_v43.py",
        "plan": "yang-learn/CORPUS_V43_PLAN.md",
        "build_log": "yang-learn/corpus/BUILD_V43_LOG.md",
        "splits": {
            "train_additions": {
                "total": len(train_add),
                "by_family": dict(Counter(
                    r["family"] for r in train_add)),
                "by_part": {n: sum(
                    1 for r in parts[n] if r["split"] == "train")
                    for n in PART_NAMES}},
            "dev_additions": {
                "total": len(dev_add),
                "by_family": dict(Counter(
                    r["family"] for r in dev_add)),
                "by_part": {n: sum(
                    1 for r in parts[n] if r["split"] == "dev")
                    for n in PART_NAMES}}},
        "held_out_v43": {
            "total": len(holdout),
            "by_family": dict(Counter(
                r["family"] for r in holdout)),
            "file": "holdout_v43.jsonl",
            "overlap": "zero prompts shared with any v1-v43 "
                       "train/dev file, holdout-v3..v42 or "
                       "benchmark v1 (gated in-generator; "
                       "independently verified by "
                       "verify_v43_holdout.py)"},
        "coverage_strict": {
            "rule": "v3_coverage.py direct-evidence accounting",
            "denominator_raw": 154052,
            "denominator_normalized": 68248,
            "before_v43_raw": before["covered_strict_count"],
            "before_v43_normalized":
                before["covered_strict_normalized"],
            "with_v43_additions_raw": after["covered_strict_count"],
            "with_v43_additions_normalized":
                after["covered_strict_normalized"],
            "goal_raw_50pct": 77026},
        "tokens": {
            "note": "not computed in this build (same as v4-v42): "
                    "the Qwen tokenizer file used for v3 counts no "
                    "longer exists on this VM; record counts and "
                    "coverage are the reported metrics"},
        "validation": "verdicts via yangson against the scoped "
                      "library (unmodified) for every IV/SR/TE "
                      "record; SR/TE additionally apply-checked "
                      "with the v4 transparent-path applier; every "
                      "batch independently verified by fresh "
                      "checker code (verify_v43_holdout.py, "
                      "verify_v43_iv.py, verify_v43_srte.py); all "
                      "additions prompt-deduped against every "
                      "earlier split, part and holdout",
        "blockers": [
            "B1: Cisco-IOS-XE-bgp (and Cisco-IOS-XE-rip) are "
            "absent from the scoped yangson library, so no "
            "BGP/RIP instance could be arbitrated; BGP/RIP remain "
            "PM-only. Extending the library requires "
            "re-validating all prior verdicts and was NOT done.",
            "VRF_DEF_MUST: static routes under ip/route/vrf "
            "require a full /native/vrf definition subtree to "
            "satisfy a cross-tree must; VRF route variants remain "
            "out of IV/SR/TE scope.",
            "NO_RENDERER: no deterministic CLI renderer exists "
            "for the new families, so PV was skipped for them. "
            "RS was also skipped in v43: IS-IS rest-of-tree RS "
            "profiles are deferred to v44 (plan §5)."]}
    (CORPUS / "manifest_v43_addendum.json").write_text(
        json.dumps(addendum, indent=1))
    return report("finalize", {
        "train_additions": len(train_add),
        "dev_additions": len(dev_add),
        "holdout_v43": len(holdout),
        "coverage_before": [before["covered_strict_count"],
                            before["covered_strict_normalized"]],
        "coverage_after": [after["covered_strict_count"],
                           after["covered_strict_normalized"]]})


BATCHES = {"holdout": gen_holdout, "iv_isis_rest": gen_iv,
           "srte_isis_rest": gen_srte}


def main() -> int:
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    force = "--force" in sys.argv
    if not args or args == ["all"]:
        names = list(BATCHES) + ["finalize"]
    else:
        names = args
    for name in names:
        if name == "finalize":
            gen_finalize()
        else:
            BATCHES[name](force=force)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
