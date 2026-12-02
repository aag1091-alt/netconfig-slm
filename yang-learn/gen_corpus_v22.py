#!/usr/bin/env python3
"""Corpus v22 generator — DEPTH tranche 20 (IV + SR/TE, router IS-IS).

Plan: yang-learn/CORPUS_V22_PLAN.md. Corpus v1–v21 files are FROZEN:
this file never writes to any earlier corpus file. New artifacts
only: corpus/parts_v22/*.jsonl, corpus/instances_v22/,
corpus/holdout_v22.jsonl, corpus/train_v22_additions.jsonl,
corpus/dev_v22_additions.jsonl, corpus/manifest_v22_addendum.json.

Facts ONLY from pyang (wide load, via gen_corpus_v4.wide_facts);
verdicts ONLY from yangson against the scoped library
(scoped-library.json, unmodified — blocker B1 stands: BGP/RIP are
PM-only). Intended labels yangson disagrees with are DROPPED, never
relabeled. Holdout-v22 reservations (plan §2) are fixed in this
file's constants and the holdout is generated BEFORE train parts.
"""
from __future__ import annotations

import json
import sys
from collections import Counter
from copy import deepcopy
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "coverage"))
import gen_corpus_v4 as V4          # noqa: E402

CORPUS = HERE / "corpus"
PARTS = CORPUS / "parts_v22"
INST = CORPUS / "instances_v22"
HOLDOUT_FILE = CORPUS / "holdout_v22.jsonl"
ROOT = V4.ROOT
MODEL = V4.MODEL
V4.INST = INST  # validate4 writes instance files under instances_v22

load_jsonl = V4.load_jsonl


def prior_files() -> list[Path]:
    files = [p for p in sorted(CORPUS.glob("*.jsonl"))
             if "_v22_" not in p.name and p.name != "holdout_v22.jsonl"]
    for d in sorted(CORPUS.glob("parts_v*")):
        if d.name != "parts_v22":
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
# Plan §2: train NETs vs holdout NETs are disjoint; holdout value
# pools are disjoint from train value pools per class.
NET1 = "49.0001.1921.6800.1001.00"
NET2 = "49.0001.1921.6800.1002.00"
NET3 = "49.0002.1921.6800.2001.00"
TRAIN_NETS = (NET1, NET2, NET3)
HO_NET_A = "49.0099.1000.0000.9901.00"
HO_NET_B = "49.0099.1000.0000.9902.00"
HOLDOUT_NETS = (HO_NET_A, HO_NET_B)


def assert_train_clean(records, where: str) -> None:
    for r in records:
        blob = r["prompt"] + r["completion"]
        for net in HOLDOUT_NETS:
            if net in blob:
                raise SystemExit(
                    f"{where}: record {r['id']} uses holdout NET {net}")


# ------------------------------------------------------------ IS-IS states
ISISQ = "Cisco-IOS-XE-isis:isis"
P_ISIS = "/native/router/isis"
P_MTU = "/native/router/isis/lsp-mtu"
P_REFRESH = "/native/router/isis/lsp-refresh-interval"
P_LIFETIME = "/native/router/isis/max-lsp-lifetime"
P_MAXAREA = "/native/router/isis/max-area-addresses"
P_FLOOD = "/native/router/isis/fast-flood/number"
P_PSNP = "/native/router/isis/psnp-interval/number"
P_NET = "/native/router/isis/net"
P_NET_TAG = "/native/router/isis/net/tag"
P_LEVELS = "/native/router/isis/is-type/levels"
P_BACKDOOR = "/native/router/isis/is-type/backdoor"
P_SHUTDOWN = "/native/router/isis/protocol/shutdown"
P_NSF_CISCO = "/native/router/isis/nsf/cisco"
P_NSF_IETF = "/native/router/isis/nsf/ietf"


def _pretty(state) -> str:
    return json.dumps(state, indent=1)


def _isis_state(proc: dict) -> dict:
    return {ROOT: {"router": {ISISQ: proc}}}


# ------------------------------------------------------------ IV records
def _iv_rec22(rid, cls, label, state, intended, violated, expected_node,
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
                 "instance_file": (f"instances_v22/{inst_subdir}/"
                                   f"{rid}-inst.json"),
                 "path": path},
        "source": {"modules": V4.src_modules([path], facts, revs)},
        "validation": None,
        "_instance": state}


# Range classes probed GO in plan §1:
# (cls, builder, path, node, noun, type_text, lo, hi,
#  train_bad, train_valid, holdout_bad, holdout_valid)
def _leaf(key):
    return lambda v: {key: v}


def _nested(cont, key):
    return lambda v: {cont: {key: v}}


RANGE_SPECS = [
    ("isis_mtu_range", _leaf("lsp-mtu"), P_MTU, "/lsp-mtu}",
     "lsp-mtu", "uint32 range 128..4352", 128, 4352,
     (127, 4353), (128, 4352, 1492, 2000), (100,), (256, 4000)),
    ("isis_refresh_range", _leaf("lsp-refresh-interval"), P_REFRESH,
     "/lsp-refresh-interval}", "lsp-refresh-interval",
     "uint32 range 1..65535", 1, 65535,
     (0, 65536), (1, 65535, 900, 1200), (65537,), (30, 60000)),
    ("isis_lifetime_range", _leaf("max-lsp-lifetime"), P_LIFETIME,
     "/max-lsp-lifetime}", "max-lsp-lifetime",
     "uint32 range 1..65535", 1, 65535,
     (0, 65536), (1, 65535, 1200, 1800), (70000,), (999,)),
    ("isis_maxarea_range", _leaf("max-area-addresses"), P_MAXAREA,
     "/max-area-addresses}", "max-area-addresses",
     "uint32 range 3..254", 3, 254,
     (2, 255), (3, 254, 10, 100), (1,), (5, 200)),
    ("isis_fastflood_range", _nested("fast-flood", "number"), P_FLOOD,
     "/number}", "fast-flood/number", "uint32 range 1..15", 1, 15,
     (0, 16), (1, 15, 5, 10), (99,), (3,)),
    ("isis_psnp_range", _nested("psnp-interval", "number"), P_PSNP,
     "/number}", "psnp-interval/number", "uint32 range 1..10000",
     1, 10000,
     (0, 10001), (1, 10000, 100, 500), (20000,), (42,)),
]


def _range_cases(spec, bad_values, valid_values, companion_net=None):
    cls, build, path, node, noun, ttext, _lo, _hi = spec[:8]
    cases = []
    for bad in bad_values:
        proc = build(bad)
        if companion_net:
            proc = {**proc, "net": [{"tag": companion_net}]}
        cases.append((cls, f"IS-IS process with {noun} {bad}",
                      _isis_state(proc), "invalid",
                      f"isis {noun} is {ttext}; {bad} is outside "
                      f"the range", node, path))
    for good in valid_values:
        proc = build(good)
        cases.append((cls, f"IS-IS process with {noun} {good}",
                      _isis_state(proc), "valid", None, node, path))
    return cases


def _special_cases_train():
    cases = []

    def add(cls, label, proc, intended, violated, node, path):
        cases.append((cls, label, _isis_state(proc), intended,
                      violated, node, path))

    # is-type levels enumeration (level-2 is NOT a member)
    add("isis_levels_enum", "IS-IS process with is-type level-3",
        {"is-type": {"levels": "level-3"}}, "invalid",
        "isis is-type/levels is an enumeration {level-1, "
        "level-2-only, level-1-2}; 'level-3' is not a member",
        "/levels}", P_LEVELS)
    add("isis_levels_enum", "IS-IS process with is-type level-2",
        {"is-type": {"levels": "level-2"}}, "invalid",
        "isis is-type/levels is an enumeration {level-1, "
        "level-2-only, level-1-2}; 'level-2' is not a member "
        "(the level-2-only member is spelled level-2-only)",
        "/levels}", P_LEVELS)
    for good in ("level-1-2", "level-1", "level-2-only"):
        add("isis_levels_enum",
            f"IS-IS process with is-type {good}",
            {"is-type": {"levels": good}}, "valid", None,
            "/levels}", P_LEVELS)
    # is-type backdoor when-gate
    for bad_levels in ("level-1", "level-2-only"):
        add("isis_backdoor_when",
            f"IS-IS process with backdoor at {bad_levels}",
            {"is-type": {"levels": bad_levels, "backdoor": [None]}},
            "invalid",
            "isis is-type/backdoor is allowed only when "
            f"is-type/levels is level-1-2 (when condition); "
            f"levels is {bad_levels}, so the member is not "
            f"allowed", "/is-type}", P_BACKDOOR)
    add("isis_backdoor_when",
        "IS-IS process with backdoor at level-1-2",
        {"is-type": {"levels": "level-1-2", "backdoor": [None]}},
        "valid", None, "/is-type}", P_BACKDOOR)
    # protocol shutdown must on ../../net
    add("isis_shutdown_must",
        "IS-IS process shut down with no NET",
        {"protocol": {"shutdown": [None]}}, "invalid",
        "isis protocol/shutdown requires a net entry for the "
        "process (must condition); no net is configured, so "
        "shutdown is not allowed", "/shutdown}", P_SHUTDOWN)
    add("isis_shutdown_must",
        "IS-IS process shut down with no NET (lsp-mtu set)",
        {"lsp-mtu": 1500, "protocol": {"shutdown": [None]}},
        "invalid",
        "isis protocol/shutdown requires a net entry for the "
        "process (must condition); no net is configured, so "
        "shutdown is not allowed", "/shutdown}", P_SHUTDOWN)
    add("isis_shutdown_must",
        "IS-IS process shut down with a NET",
        {"net": [{"tag": NET1}], "protocol": {"shutdown": [None]}},
        "valid", None, "/shutdown}", P_SHUTDOWN)
    add("isis_shutdown_must",
        "IS-IS process shut down with a NET (refresh set)",
        {"net": [{"tag": NET2}], "lsp-refresh-interval": 900,
         "protocol": {"shutdown": [None]}},
        "valid", None, "/shutdown}", P_SHUTDOWN)
    # nsf musts: NET presence + mutual exclusion
    add("isis_nsf_must", "IS-IS process with nsf cisco and no NET",
        {"nsf": {"cisco": True}}, "invalid",
        "isis nsf/cisco may be true only when a net entry is "
        "configured for the process (must condition); no net is "
        "configured", "/cisco}", P_NSF_CISCO)
    add("isis_nsf_must", "IS-IS process with nsf ietf and no NET",
        {"nsf": {"ietf": True}}, "invalid",
        "isis nsf/ietf may be true only when a net entry is "
        "configured for the process (must condition); no net is "
        "configured", "/ietf}", P_NSF_IETF)
    add("isis_nsf_must",
        "IS-IS process with nsf cisco and ietf both true",
        {"net": [{"tag": NET2}],
         "nsf": {"cisco": True, "ietf": True}}, "invalid",
        "isis nsf/cisco and nsf/ietf are mutually exclusive "
        "(must condition); both are true", "/cisco}", P_NSF_CISCO)
    add("isis_nsf_must", "IS-IS process with nsf cisco and a NET",
        {"net": [{"tag": NET1}], "nsf": {"cisco": True}},
        "valid", None, "/cisco}", P_NSF_CISCO)
    add("isis_nsf_must", "IS-IS process with nsf ietf and a NET",
        {"net": [{"tag": NET3}], "nsf": {"ietf": True}},
        "valid", None, "/ietf}", P_NSF_IETF)
    return cases


def _isis_iv_cases_train():
    cases = []
    for spec in RANGE_SPECS:
        bad, valid = spec[8], spec[9]
        # round A: boundary bads + boundary valids
        cases += _range_cases(spec, bad, valid[:2])
        # round B: bads again with a NET companion (distinct
        # prompts), mid valids plain
        cases += _range_cases(spec, bad, valid[2:],
                              companion_net=NET1)
        # companion applies to bads only in _range_cases; valids
        # in round B were built without it — see builder: valids
        # never get the companion, bads do. (Both rounds distinct.)
    cases += _special_cases_train()
    return cases


def _special_cases_holdout():
    cases = []

    def add(cls, label, proc, intended, violated, node, path):
        cases.append((cls, label, _isis_state(proc), intended,
                      violated, node, path))

    add("isis_levels_enum", "IS-IS process with is-type level-12",
        {"is-type": {"levels": "level-12"}}, "invalid",
        "isis is-type/levels is an enumeration {level-1, "
        "level-2-only, level-1-2}; 'level-12' is not a member",
        "/levels}", P_LEVELS)
    add("isis_levels_enum",
        "IS-IS process with is-type level-2-only (holdout)",
        {"is-type": {"levels": "level-2-only"},
         "net": [{"tag": HO_NET_A}]}, "valid", None,
        "/levels}", P_LEVELS)
    add("isis_backdoor_when",
        "IS-IS process with backdoor at level-1 (holdout)",
        {"is-type": {"levels": "level-1", "backdoor": [None]},
         "lsp-mtu": 256}, "invalid",
        "isis is-type/backdoor is allowed only when "
        "is-type/levels is level-1-2 (when condition); levels "
        "is level-1, so the member is not allowed",
        "/is-type}", P_BACKDOOR)
    add("isis_backdoor_when",
        "IS-IS process with backdoor at level-1-2 (holdout)",
        {"is-type": {"levels": "level-1-2", "backdoor": [None]},
         "net": [{"tag": HO_NET_A}]}, "valid", None,
        "/is-type}", P_BACKDOOR)
    add("isis_shutdown_must",
        "IS-IS process shut down with no NET (holdout)",
        {"psnp-interval": {"number": 42},
         "protocol": {"shutdown": [None]}}, "invalid",
        "isis protocol/shutdown requires a net entry for the "
        "process (must condition); no net is configured, so "
        "shutdown is not allowed", "/shutdown}", P_SHUTDOWN)
    add("isis_shutdown_must",
        "IS-IS process shut down with a NET (holdout)",
        {"net": [{"tag": HO_NET_A}],
         "protocol": {"shutdown": [None]}}, "valid", None,
        "/shutdown}", P_SHUTDOWN)
    add("isis_nsf_must",
        "IS-IS process with nsf ietf and no NET (holdout)",
        {"lsp-mtu": 256, "nsf": {"ietf": True}}, "invalid",
        "isis nsf/ietf may be true only when a net entry is "
        "configured for the process (must condition); no net is "
        "configured", "/ietf}", P_NSF_IETF)
    add("isis_nsf_must",
        "IS-IS process with nsf cisco and a NET (holdout)",
        {"net": [{"tag": HO_NET_A}], "nsf": {"cisco": True}},
        "valid", None, "/cisco}", P_NSF_CISCO)
    return cases


def _isis_iv_cases_holdout():
    cases = []
    for spec in RANGE_SPECS:
        cases += _range_cases(spec, spec[10], spec[11])
    cases += _special_cases_holdout()
    return cases


# ---------------------------------------------------------------- SR/TE
def _srte_pair22(sr_id, te_id, template, variant, sentence, before,
                 after, edits, edited_full, facts, revs,
                 inst_subdir, origin, group_prefix):
    group = f"{group_prefix}:{template}:v{variant}"
    state_txt = _pretty(before)
    bmap, amap = V4._leaf_map(before), V4._leaf_map(after)
    changed = sorted(p for p in set(bmap) | set(amap)
                     if bmap.get(p) != amap.get(p))
    preserved = sorted(p for p in bmap
                       if p in amap and bmap[p] == amap[p])
    if edited_full in facts:
        src = {"modules": V4.src_modules([edited_full], facts, revs)}
    else:
        src = {"modules": V4.src_modules_any([edited_full], revs)}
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
                 "before_file": (f"instances_v22/{inst_subdir}/"
                                 f"{sr_id}-before.json"),
                 "after_file": (f"instances_v22/{inst_subdir}/"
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
                 "before_file": (f"instances_v22/{inst_subdir}/"
                                 f"{te_id}-before.json"),
                 "after_file": (f"instances_v22/{inst_subdir}/"
                                f"{te_id}-after.json")},
        "source": src, "validation": None,
        "_before": before, "_after": after}
    return sr, te


def _isis_scenarios(variants):
    """(template, variant, sentence, before, after, edits, edited)

    Each variant: dict with keys net, mtu (old,new), refresh
    (old,new), maxarea (old,new), flood, psnp, add_net, keep_net,
    levels (old,new)."""
    out = []
    for v, var in enumerate(variants):
        net = var["net"]
        base_net = [{"tag": net}]
        # set_lsp_mtu
        old, new = var["mtu"]
        out.append(("isis_set_mtu", v,
                    f"Set the IS-IS lsp-mtu from {old} to {new}. "
                    f"Change nothing else.",
                    _isis_state({"net": base_net, "lsp-mtu": old}),
                    _isis_state({"net": base_net, "lsp-mtu": new}),
                    [V4._edit(P_MTU, "set", P_ISIS, {}, {},
                              old=old, new=new)], P_MTU))
        # set_refresh
        old, new = var["refresh"]
        out.append(("isis_set_refresh", v,
                    f"Set the IS-IS lsp-refresh-interval from {old} "
                    f"to {new}. Change nothing else.",
                    _isis_state({"net": base_net,
                                 "lsp-refresh-interval": old}),
                    _isis_state({"net": base_net,
                                 "lsp-refresh-interval": new}),
                    [V4._edit(P_REFRESH, "set", P_ISIS, {}, {},
                              old=old, new=new)], P_REFRESH))
        # set_maxarea
        old, new = var["maxarea"]
        out.append(("isis_set_maxarea", v,
                    f"Set the IS-IS max-area-addresses from {old} "
                    f"to {new}. Change nothing else.",
                    _isis_state({"net": base_net,
                                 "max-area-addresses": old}),
                    _isis_state({"net": base_net,
                                 "max-area-addresses": new}),
                    [V4._edit(P_MAXAREA, "set", P_ISIS, {}, {},
                              old=old, new=new)], P_MAXAREA))
        # add_fastflood
        n = var["flood"]
        out.append(("isis_add_fastflood", v,
                    f"Configure IS-IS fast-flood with number {n}. "
                    f"Change nothing else.",
                    _isis_state({"net": base_net}),
                    _isis_state({"net": base_net,
                                 "fast-flood": {"number": n}}),
                    [V4._edit(P_FLOOD, "set", P_ISIS, {}, {},
                              new=n)], P_FLOOD))
        # add_psnp
        n = var["psnp"]
        out.append(("isis_add_psnp", v,
                    f"Configure the IS-IS psnp-interval with number "
                    f"{n}. Change nothing else.",
                    _isis_state({"net": base_net}),
                    _isis_state({"net": base_net,
                                 "psnp-interval": {"number": n}}),
                    [V4._edit(P_PSNP, "set", P_ISIS, {}, {},
                              new=n)], P_PSNP))
        # add_net
        added = var["add_net"]
        out.append(("isis_add_net", v,
                    f"Add the NET {added} to the IS-IS process. "
                    f"Change nothing else.",
                    _isis_state({"lsp-mtu": 1492}),
                    _isis_state({"lsp-mtu": 1492,
                                 "net": [{"tag": added}]}),
                    [V4._edit(P_NET, "add_entry", P_NET,
                              {"tag": added}, {P_NET: {"tag": added}},
                              new={"tag": added})], P_NET_TAG))
        # remove_net
        keep = var["keep_net"]
        out.append(("isis_remove_net", v,
                    f"Remove the NET {added} from the IS-IS "
                    f"process. Change nothing else.",
                    _isis_state({"net": [{"tag": keep},
                                         {"tag": added}]}),
                    _isis_state({"net": [{"tag": keep}]}),
                    [V4._edit(P_NET, "remove_entry", P_NET,
                              {"tag": added}, {P_NET: {"tag": added}},
                              old={"tag": added})], P_NET_TAG))
        # set_levels
        old, new = var["levels"]
        out.append(("isis_set_levels", v,
                    f"Set the IS-IS is-type levels from {old} to "
                    f"{new}. Change nothing else.",
                    _isis_state({"is-type": {"levels": old}}),
                    _isis_state({"is-type": {"levels": new}}),
                    [V4._edit(P_LEVELS, "set", P_ISIS, {}, {},
                              old=old, new=new)], P_LEVELS))
        # add_shutdown (NET present — must condition satisfied)
        out.append(("isis_add_shutdown", v,
                    f"Shut down the IS-IS protocol. Change nothing "
                    f"else.",
                    _isis_state({"net": base_net}),
                    _isis_state({"net": base_net,
                                 "protocol": {"shutdown": [None]}}),
                    [V4._edit(P_SHUTDOWN, "set", P_ISIS, {}, {},
                              new=[None])], P_SHUTDOWN))
        # unset_mtu
        old = var["mtu"][0]
        out.append(("isis_unset_mtu", v,
                    f"Remove the IS-IS lsp-mtu setting (currently "
                    f"{old}) so it returns to its default. Change "
                    f"nothing else.",
                    _isis_state({"net": base_net, "lsp-mtu": old}),
                    _isis_state({"net": base_net}),
                    [V4._edit(P_MTU, "unset", P_ISIS, {}, {},
                              old=old)], P_MTU))
    return out


TRAIN_VARIANTS = [
    {"net": NET1, "mtu": (1492, 1500), "refresh": (900, 1200),
     "maxarea": (3, 10), "flood": 10, "psnp": 100,
     "add_net": NET2, "keep_net": NET1,
     "levels": ("level-1-2", "level-1")},
    {"net": NET2, "mtu": (1500, 2000), "refresh": (1200, 1800),
     "maxarea": (10, 100), "flood": 5, "psnp": 500,
     "add_net": NET3, "keep_net": NET2,
     "levels": ("level-1", "level-2-only")},
    {"net": NET3, "mtu": (2000, 128), "refresh": (1800, 65535),
     "maxarea": (100, 254), "flood": 15, "psnp": 10000,
     "add_net": NET1, "keep_net": NET3,
     "levels": ("level-2-only", "level-1-2")},
    {"net": NET2, "mtu": (128, 4352), "refresh": (65535, 1),
     "maxarea": (254, 3), "flood": 1, "psnp": 1,
     "add_net": NET3, "keep_net": NET1,
     "levels": ("level-1-2", "level-2-only")},
]

HOLDOUT_VARIANTS = [
    {"net": HO_NET_A, "mtu": (256, 4000), "refresh": (30, 60000),
     "maxarea": (5, 200), "flood": 3, "psnp": 42,
     "add_net": HO_NET_B, "keep_net": HO_NET_A,
     "levels": ("level-1", "level-2-only")},
]


# ------------------------------------------------------------ batches
def gen_iv(force: bool = False) -> dict:
    if not batch_guard("iv_isis", force):
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    records = []
    for cls, label, state, intended, violated, node, path in \
            _isis_iv_cases_train():
        rid = f"V22-IV-{len(records) + 1:04d}"
        records.append(_iv_rec22(
            rid, cls, label, state, intended, violated, node, path,
            facts, revs, f"iv22:{cls}", "iv22",
            "template_instance_v22"))
    kept, drops = V4.validate4(records, "iv22")
    kept, n_dedup = dedupe(kept, all_prompts(
        exclude=PARTS / "iv_isis.jsonl"))
    assert_train_clean(kept, "iv_isis")
    assign_splits(kept, quota=10)
    write_part("iv_isis", kept)
    return report("iv_isis", {
        "generated": len(records), "yangson_drops": drops,
        "deduped": n_dedup, "final": len(kept),
        "verdicts": dict(Counter(
            r["fact"]["intended_verdict"] for r in kept)),
        "splits": dict(Counter(r["split"] for r in kept))})


def gen_srte(force: bool = False) -> dict:
    if not batch_guard("srte_isis", force):
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    records = []
    for template, variant, sentence, before, after, edits, edited in \
            _isis_scenarios(TRAIN_VARIANTS):
        sr, te = _srte_pair22(
            f"V22-SR-{len(records) + 1:04d}",
            f"V22-TE-{len(records) + 2:04d}",
            template, variant, sentence, before, after, edits,
            edited, facts, revs, "srte22",
            "template_instance_v22", "scen22")
        records += [sr, te]
    kept, drops = V4.validate4(records, "srte22",
                               applier=V4.apply_edit)
    kept, n_dedup = dedupe(kept, all_prompts(
        exclude=PARTS / "srte_isis.jsonl"))
    assert_train_clean(kept, "srte_isis")
    assign_splits(kept, quota=8)
    write_part("srte_isis", kept)
    return report("srte_isis", {
        "generated": len(records), "yangson_drops": drops,
        "deduped": n_dedup, "final": len(kept),
        "families": dict(Counter(r["family"] for r in kept)),
        "splits": dict(Counter(r["split"] for r in kept))})


# ------------------------------------------------------------ holdout-v22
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
        rid = f"V22-HIV-{len(iv_recs) + 1:03d}"
        r = _iv_rec22(rid, cls, label, state, intended, violated,
                      node, path, facts, revs, f"hiv22:{cls}",
                      "iv22_holdout", "template_instance_v22_holdout")
        r["split"] = "held_out_v22"
        iv_recs.append(r)
    iv_kept, iv_drops = V4.validate4(iv_recs, "iv22_holdout")

    srte_recs = []
    for template, variant, sentence, before, after, edits, edited in \
            _isis_scenarios(HOLDOUT_VARIANTS):
        sr, te = _srte_pair22(
            f"V22-HSR-{len(srte_recs) + 1:03d}",
            f"V22-HTE-{len(srte_recs) + 2:03d}",
            template, variant, sentence, before, after, edits,
            edited, facts, revs, "srte22_holdout",
            "template_instance_v22_holdout", "hscen22")
        for r in (sr, te):
            r["split"] = "held_out_v22"
        srte_recs += [sr, te]
    srte_kept, srte_drops = V4.validate4(
        srte_recs, "srte22_holdout", applier=V4.apply_edit)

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
PART_NAMES = ("iv_isis", "srte_isis")


def gen_finalize() -> dict:
    import subprocess
    parts = {}
    for name in PART_NAMES:
        p = PARTS / f"{name}.jsonl"
        if not p.exists():
            raise SystemExit(f"missing part file {p}")
        parts[name] = load_jsonl(p)
    all_v22 = [r for name in PART_NAMES for r in parts[name]]
    ids = [r["id"] for r in all_v22]
    if len(ids) != len(set(ids)):
        raise SystemExit("duplicate record ids across v22 parts")
    train_add = sorted((r for r in all_v22 if r["split"] == "train"),
                       key=lambda r: r["id"])
    dev_add = sorted((r for r in all_v22 if r["split"] == "dev"),
                     key=lambda r: r["id"])
    for fname, recs in (("train_v22_additions.jsonl", train_add),
                        ("dev_v22_additions.jsonl", dev_add)):
        (CORPUS / fname).write_text(
            "".join(json.dumps(r) + "\n" for r in recs))
    holdout = load_jsonl(HOLDOUT_FILE)

    def coverage(files, out_name):
        cov_out = Path(f"/tmp/v22cov/{out_name}")
        cov_out.parent.mkdir(parents=True, exist_ok=True)
        cmd = [sys.executable, str(HERE / "v3_coverage.py"),
               "--cache", str(V4.COV_CACHE),
               "--files"] + [str(f) for f in files] + \
              ["--out", str(cov_out)]
        subprocess.run(cmd, check=True, capture_output=True,
                       text=True)
        return json.loads(cov_out.read_text())

    base_files = [CORPUS / "train_v3_combined.jsonl"]
    for n in range(4, 22):
        base_files += [CORPUS / f"train_v{n}_additions.jsonl",
                       CORPUS / f"dev_v{n}_additions.jsonl"]
    before = coverage(base_files, "before22.json")
    after = coverage(base_files + [CORPUS / "train_v22_additions.jsonl",
                                   CORPUS / "dev_v22_additions.jsonl"],
                     "after22.json")
    addendum = {
        "corpus": "v22 additions (tranche 20, DEPTH, IV + SR/TE, "
                  "router IS-IS only; train/dev only; benchmark v1, "
                  "corpora v1-v21 and holdouts v3-v21 frozen, "
                  "untouched; no new combined file — the v3 "
                  "combined train remains the checkpoint)",
        "generator": "gen_corpus_v22.py",
        "plan": "yang-learn/CORPUS_V22_PLAN.md",
        "build_log": "yang-learn/corpus/BUILD_V22_LOG.md",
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
        "held_out_v22": {
            "total": len(holdout),
            "by_family": dict(Counter(
                r["family"] for r in holdout)),
            "file": "holdout_v22.jsonl",
            "overlap": "zero prompts shared with any v1-v22 "
                       "train/dev file, holdout-v3..v21 or "
                       "benchmark v1 (gated in-generator; "
                       "independently verified by "
                       "verify_v22_holdout.py)"},
        "coverage_strict": {
            "rule": "v3_coverage.py direct-evidence accounting",
            "denominator_raw": 154052,
            "denominator_normalized": 68248,
            "before_v22_raw": before["covered_strict_count"],
            "before_v22_normalized":
                before["covered_strict_normalized"],
            "with_v22_additions_raw": after["covered_strict_count"],
            "with_v22_additions_normalized":
                after["covered_strict_normalized"],
            "goal_raw_50pct": 77026},
        "tokens": {
            "note": "not computed in this build (same as v4-v21): "
                    "the Qwen tokenizer file used for v3 counts no "
                    "longer exists on this VM; record counts and "
                    "coverage are the reported metrics"},
        "validation": "verdicts via yangson against the scoped "
                      "library (unmodified) for every IV/SR/TE "
                      "record; SR/TE additionally apply-checked "
                      "with the v4 transparent-path applier; every "
                      "batch independently verified by fresh "
                      "checker code (verify_v22_holdout.py, "
                      "verify_v22_iv.py, verify_v22_srte.py); all "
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
            "RS was also skipped in v22: IS-IS RS profiles need "
            "new declarative predicate design (plan §3)."]}
    (CORPUS / "manifest_v22_addendum.json").write_text(
        json.dumps(addendum, indent=1))
    return report("finalize", {
        "train_additions": len(train_add),
        "dev_additions": len(dev_add),
        "holdout_v22": len(holdout),
        "coverage_before": [before["covered_strict_count"],
                            before["covered_strict_normalized"]],
        "coverage_after": [after["covered_strict_count"],
                           after["covered_strict_normalized"]]})


BATCHES = {"holdout": gen_holdout, "iv_isis": gen_iv,
           "srte_isis": gen_srte}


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
