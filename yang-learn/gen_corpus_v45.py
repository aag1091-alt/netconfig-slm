#!/usr/bin/env python3
"""Corpus v45 generator — DEPTH tranche 43 (IV + SR/TE, LISP
rest-of-tree).

Plan: yang-learn/CORPUS_V45_PLAN.md. Corpus v1–v44 files are
FROZEN: this file never writes to any earlier corpus file. New
artifacts only: corpus/parts_v45/*.jsonl, corpus/instances_v45/,
corpus/holdout_v45.jsonl, corpus/train_v45_additions.jsonl,
corpus/dev_v45_additions.jsonl, corpus/manifest_v45_addendum.json.

Facts ONLY from pyang (wide load, via gen_corpus_v4.wide_facts);
verdicts ONLY from yangson against the scoped library
(scoped-library.json, unmodified — blocker B1 stands: BGP/RIP are
PM-only). Intended labels yangson disagrees with are DROPPED,
never relabeled. Holdout-v45 reservations (plan §2) are fixed in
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
PARTS = CORPUS / "parts_v45"
INST = CORPUS / "instances_v45"
HOLDOUT_FILE = CORPUS / "holdout_v45.jsonl"
ROOT = V4.ROOT
MODEL = V4.MODEL
V4.INST = INST  # validate4 writes instance files under instances_v45

load_jsonl = V4.load_jsonl


def prior_files() -> list[Path]:
    files = [p for p in sorted(CORPUS.glob("*.jsonl"))
             if "_v45_" not in p.name and p.name != "holdout_v45.jsonl"]
    for d in sorted(CORPUS.glob("parts_v*")):
        if d.name != "parts_v45":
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
# Plan §2: train names are the v24 TRAIN names (train material);
# holdout names are NEW RES45 names — never in any train record;
# holdout value pools are disjoint from train pools.
LS_CORE, LS_EDGE = "LS-CORE", "LS-EDGE"
RLS_CORE, RLS_EDGE = "RLS-CORE", "RLS-EDGE"
SITE_CORE, EXT_CORE = "S-CORE", "EXT-CORE"
LS_HO, RLS_HO = "LS-RES45", "RLS-RES45"
SITE_HO, EXT_HO = "S-RES45", "EXT-RES45"
HOLDOUT_MARKERS = ("RES45", "10.98.")
TRAIN_CTX = {"site": SITE_CORE, "rls": RLS_CORE,
             "rls_addr": "10.2.2.2", "ls": LS_CORE,
             "ls_ip": "10.10.0.1"}
HOLDOUT_CTX = {"site": SITE_HO, "rls": RLS_HO,
               "rls_addr": "10.98.0.2", "ls": LS_HO,
               "ls_ip": "10.98.0.1"}
COMP_DOMAIN = {"domain-id": 100}


def assert_train_clean(records, where: str) -> None:
    for r in records:
        blob = r["prompt"] + r["completion"]
        for marker in HOLDOUT_MARKERS:
            if marker in blob:
                raise SystemExit(
                    f"{where}: record {r['id']} uses holdout "
                    f"marker {marker}")


# ------------------------------------------------------------ LISP states
LISPQ = "Cisco-IOS-XE-lisp:lisp"
P_LISP = "/native/router/lisp"


def _pretty(state) -> str:
    return json.dumps(state, indent=1)


def _lisp_state(proc: dict) -> dict:
    return {ROOT: {"router": {LISPQ: proc}}}


def _nest(segs, v, extra=None):
    """Nested proc dict for a leaf at segs with value v.
    v=None removes the leaf (extras at the leaf's parent remain)."""
    if len(segs) == 1:
        out = dict(extra) if extra else {}
        if v is not None:
            out[segs[0]] = v
        return out
    inner = _nest(segs[1:], v, extra)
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
def _iv_rec45(rid, cls, label, state, intended, violated, expected_node,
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
                 "instance_file": (f"instances_v45/{inst_subdir}/"
                                   f"{rid}-inst.json"),
                 "path": path},
        "source": _src_for(path, facts, revs),
        "validation": None,
        "_instance": state}


# Plain-container range classes probed GO in plan §1:
# (cls, segs, noun, type_text,
#  train_bad, train_valid, holdout_bad, holdout_valid)
PLAIN_SPECS = [
    ("lisp45_ipv4_pmtu_min_range",
     ("ipv4", "path-mtu-discovery", "min"),
     "ipv4/path-mtu-discovery/min", "uint16 range 68..65535",
     (67, 65536), (68, 65535, 1500, 1400), (60,), (1200, 2000)),
    ("lisp45_ipv6_pmtu_max_range",
     ("ipv6", "path-mtu-discovery", "max"),
     "ipv6/path-mtu-discovery/max", "uint16 range 68..65535",
     (67, 65536), (68, 65535, 1500, 9000), (60,), (1200, 2000)),
    ("lisp45_ipv6_pmtu_min_range",
     ("ipv6", "path-mtu-discovery", "min"),
     "ipv6/path-mtu-discovery/min", "uint16 range 68..65535",
     (67, 65536), (68, 65535, 1400, 1200), (10,), (2000, 2100)),
    ("lisp45_ms_nmr_ttl_range",
     ("map-server", "nmr", "non-site-ttl"),
     "map-server/nmr/non-site-ttl", "uint16 range 1..1440",
     (0, 1441), (1, 1440, 720, 360), (2000,), (100, 1300)),
    ("lisp45_plat_local_range",
     ("platform", "resource-usage", "local-host"),
     "platform/resource-usage/local-host", "uint8 range 1..100",
     (0, 101), (1, 100, 50, 80), (200,), (25, 90)),
    ("lisp45_plat_warning_range",
     ("platform", "resource-usage", "warning"),
     "platform/resource-usage/warning", "uint8 range 1..95",
     (0, 96), (1, 95, 50, 25), (100,), (60, 75)),
    ("lisp45_svc4_etr_ttl_range",
     ("service", "ipv4", "etr", "map-cache-ttl"),
     "service/ipv4/etr/map-cache-ttl", "uint16 range 60..10080",
     (59, 10081), (60, 10080, 3600, 7200), (30,), (1800, 5400)),
    ("lisp45_svc4_itr_ttl_range",
     ("service", "ipv4", "itr", "nmr-ttl"),
     "service/ipv4/itr/nmr-ttl", "uint16 range 1..900",
     (0, 901), (1, 900, 300, 600), (1000,), (150, 450)),
    ("lisp45_svc4_mcl_max_range",
     ("service", "ipv4", "map-cache-limit",
      "max-map-cache-entries"),
     "service/ipv4/map-cache-limit/max-map-cache-entries",
     "uint32 range 0..100000",
     (-1, 100001), (0, 100000, 5000, 10000), (200000,),
     (2500, 7500)),
    ("lisp45_svc4_mcl_wt_range",
     ("service", "ipv4", "map-cache-limit", "warning-threshold"),
     "service/ipv4/map-cache-limit/warning-threshold",
     "uint8 range 0..100",
     (-1, 101), (0, 100, 80, 50), (200,), (25, 33)),
    ("lisp45_svc4_mcp_interval_range",
     ("service", "ipv4", "map-cache-persistent", "interval"),
     "service/ipv4/map-cache-persistent/interval",
     "uint16 range 1..1440",
     (0, 1441), (1, 1440, 720, 360), (2000,), (100, 200)),
    ("lisp45_svc4_reghist_range",
     ("service", "ipv4", "registration-history", "limit"),
     "service/ipv4/registration-history/limit",
     "uint32 range 0..1000000",
     (-1, 1000001), (0, 1000000, 5000, 1000), (2000000,),
     (9999, 7777)),
    ("lisp45_svc4_sitereg_limit_range",
     ("service", "ipv4", "site-registration", "limit"),
     "service/ipv4/site-registration/limit",
     "uint32 range 1..4294967295",
     (0, 4294967296), (1, 4294967295, 1000, 2000),
     (5000000000,), (500, 750)),
    ("lisp45_svc4_sitereg_wt_range",
     ("service", "ipv4", "site-registration", "warning-threshold"),
     "service/ipv4/site-registration/warning-threshold",
     "uint8 range 1..100",
     (0, 101), (1, 100, 50, 75), (200,), (33, 90)),
    ("lisp45_svc4_smr_max_range",
     ("service", "ipv4", "solicit-map-request", "max-per-entry"),
     "service/ipv4/solicit-map-request/max-per-entry",
     "uint8 range 1..100",
     (0, 101), (1, 100, 10, 20), (200,), (5, 55)),
    ("lisp45_svc4_smr_supp_range",
     ("service", "ipv4", "solicit-map-request",
      "suppression-time"),
     "service/ipv4/solicit-map-request/suppression-time",
     "uint16 range 1..600",
     (0, 601), (1, 600, 60, 120), (1000,), (30, 45)),
    ("lisp45_svc4_dist_alt_range",
     ("service", "ipv4", "distance", "alt"),
     "service/ipv4/distance/alt", "uint8 range 1..255",
     (0, 256), (1, 255, 100, 150), (300,), (90, 200)),
    ("lisp45_svc6_etr_ttl_range",
     ("service", "ipv6", "etr", "map-cache-ttl"),
     "service/ipv6/etr/map-cache-ttl", "uint16 range 60..10080",
     (59, 10081), (60, 10080, 3600, 1800), (30,), (7200, 2400)),
    ("lisp45_svc6_itr_ttl_range",
     ("service", "ipv6", "itr", "nmr-ttl"),
     "service/ipv6/itr/nmr-ttl", "uint16 range 1..900",
     (0, 901), (1, 900, 300, 150), (1000,), (600, 700)),
    ("lisp45_svceth_etr_ttl_range",
     ("service", "ethernet", "etr", "map-cache-ttl"),
     "service/ethernet/etr/map-cache-ttl",
     "uint16 range 60..10080",
     (59, 10081), (60, 10080, 3600, 5400), (30,), (900, 1200)),
    ("lisp45_svceth_mcl_max_range",
     ("service", "ethernet", "map-cache-limit",
      "max-map-cache-entries"),
     "service/ethernet/map-cache-limit/max-map-cache-entries",
     "uint32 range 0..100000",
     (-1, 100001), (0, 100000, 5000, 7500), (200000,),
     (1250, 1500)),
    ("lisp45_svceth_sitereg_wt_range",
     ("service", "ethernet", "site-registration",
      "warning-threshold"),
     "service/ethernet/site-registration/warning-threshold",
     "uint8 range 1..100",
     (0, 101), (1, 100, 50, 25), (200,), (75, 90)),
]

PLAIN_BY_CLS = {s[0]: s for s in PLAIN_SPECS}


def _plain_path(spec) -> str:
    return P_LISP + "/" + "/".join(spec[1])


def _plain_parent_path(spec) -> str:
    if len(spec[1]) == 1:
        return P_LISP
    return P_LISP + "/" + "/".join(spec[1][:-1])


def _plain_cases(spec, bad_values, valid_values, companion=None):
    cls, segs, noun, ttext = spec[0], spec[1], spec[2], spec[3]
    path = _plain_path(spec)
    node = f"/{segs[-1]}}}"
    cases = []
    for bad in bad_values:
        proc = _nest(segs, bad)
        if companion:
            proc = {**proc, **companion}
        cases.append((cls, f"LISP process with {noun} {bad}",
                      _lisp_state(proc), "invalid",
                      f"lisp {noun} is {ttext}; {bad} is outside "
                      f"the range", node, path))
    for good in valid_values:
        proc = _nest(segs, good)
        cases.append((cls, f"LISP process with {noun} {good}",
                      _lisp_state(proc), "valid", None, node, path))
    return cases


# List-bearing range classes probed GO in plan §1. Builders take
# (value, ctx).
def _b_site_id(v, ctx):
    return {"site": [{"sname": ctx["site"], "site-id": v}]}


def _b_rls_weight(v, ctx):
    return {"remote-locator-set": [{"name": ctx["rls"],
            "ipv4-address": [{"address": ctx["rls_addr"],
                              "weight": v}]}]}


def _b_ls_weight(v, ctx):
    return {"locator-set": [{"name": ctx["ls"], "ip-address": [
        {"ip": ctx["ls_ip"], "priority-and-weight":
         {"weight": v}}]}]}


P_SITE_ID = "/native/router/lisp/site/site-id"
P_RLS_W = ("/native/router/lisp/remote-locator-set/ipv4-address/"
           "weight")
P_LS_W = ("/native/router/lisp/locator-set/ip-address/"
          "priority-and-weight/weight")
LIST_SPECS = [
    ("lisp45_site_id_range", _b_site_id, P_SITE_ID, "/site-id}",
     "site/site-id", "uint32 range 0..4294967295",
     (-1, 4294967296), (0, 4294967295, 42, 100),
     (5000000000,), (777, 123456)),
    ("lisp45_rls_weight_range", _b_rls_weight, P_RLS_W, "/weight}",
     "remote-locator-set/ipv4-address/weight",
     "uint8 range 0..100",
     (-1, 101), (0, 100, 50, 75), (200,), (25, 90)),
    ("lisp45_ls_weight_range", _b_ls_weight, P_LS_W, "/weight}",
     "locator-set/ip-address/priority-and-weight/weight",
     "uint8 range 0..100",
     (-1, 101), (0, 100, 50, 25), (200,), (75, 33)),
]


def _list_cases(spec, bad_values, valid_values, ctx):
    cls, build, path, node, noun, ttext = spec[:6]
    cases = []
    for bad in bad_values:
        cases.append((cls, f"LISP process with {noun} {bad}",
                      _lisp_state(build(bad, ctx)), "invalid",
                      f"lisp {noun} is {ttext}; {bad} is outside "
                      f"the range", node, path))
    for good in valid_values:
        cases.append((cls, f"LISP process with {noun} {good}",
                      _lisp_state(build(good, ctx)), "valid", None,
                      node, path))
    return cases


P_SVC_AF = ("/native/router/lisp/site/allow-locator-service-etr/"
            "address-family")
P_SVC_TYPE = ("/native/router/lisp/extranet/eid-record-subscriber/"
              "service-insertion/service-type")


def _enum_cases_train():
    cases = []

    def add(cls, label, proc, intended, violated, node, path):
        cases.append((cls, label, _lisp_state(proc), intended,
                      violated, node, path))

    def site_af(af, iid, sname=SITE_CORE):
        return {"site": [{"sname": sname,
                          "allow-locator-service-etr": [
                              {"instance-id": iid,
                               "address-family": af}]}]}

    for bad, iid in (("ipv5", 1), ("ipv9", 2)):
        add("lisp45_site_svc_af_enum",
            f"LISP site with service-etr address-family {bad}",
            site_af(bad, iid), "invalid",
            "lisp site/allow-locator-service-etr/address-family "
            f"is an enumeration {{ipv4, ipv6}}; '{bad}' is not a "
            "member", "/address-family}", P_SVC_AF)
    for good, iid in (("ipv4", 1), ("ipv6", 2)):
        add("lisp45_site_svc_af_enum",
            f"LISP site with service-etr address-family {good}",
            site_af(good, iid), "valid", None, "/address-family}",
            P_SVC_AF)

    def ext_type(stype, sub, sid, name=EXT_CORE):
        return {"extranet": [{"ext-name": name,
                              "eid-record-subscriber": [
                                  {"instance-id": sub,
                                   "service-insertion":
                                   {"service-id": sid,
                                    "service-type": stype}}]}]}

    for bad, sub, sid in (("nat", 8, 1), ("gre", 11, 2)):
        add("lisp45_ext_svc_type_enum",
            f"LISP extranet with service-insertion type {bad}",
            ext_type(bad, sub, sid), "invalid",
            "lisp extranet/eid-record-subscriber/service-"
            "insertion/service-type is an enumeration "
            f"{{firewall, s2s}}; '{bad}' is not a member",
            "/service-type}", P_SVC_TYPE)
    for good, sub, sid in (("firewall", 8, 1), ("s2s", 11, 2)):
        add("lisp45_ext_svc_type_enum",
            f"LISP extranet with service-insertion type {good}",
            ext_type(good, sub, sid), "valid", None,
            "/service-type}", P_SVC_TYPE)
    return cases


def _enum_cases_holdout():
    cases = []

    def add(cls, label, proc, intended, violated, node, path):
        cases.append((cls, label, _lisp_state(proc), intended,
                      violated, node, path))

    add("lisp45_site_svc_af_enum",
        "LISP site with service-etr address-family ipv5 "
        "(holdout)",
        {"site": [{"sname": SITE_HO,
                   "allow-locator-service-etr": [
                       {"instance-id": 98,
                        "address-family": "ipv5"}]}]}, "invalid",
        "lisp site/allow-locator-service-etr/address-family is "
        "an enumeration {ipv4, ipv6}; 'ipv5' is not a member",
        "/address-family}", P_SVC_AF)
    add("lisp45_site_svc_af_enum",
        "LISP site with service-etr address-family ipv6 "
        "(holdout)",
        {"site": [{"sname": SITE_HO,
                   "allow-locator-service-etr": [
                       {"instance-id": 98,
                        "address-family": "ipv6"}]}]}, "valid",
        None, "/address-family}", P_SVC_AF)
    add("lisp45_ext_svc_type_enum",
        "LISP extranet with service-insertion type nat "
        "(holdout)",
        {"extranet": [{"ext-name": EXT_HO,
                       "eid-record-subscriber": [
                           {"instance-id": 78,
                            "service-insertion":
                            {"service-id": 3,
                             "service-type": "nat"}}]}]}, "invalid",
        "lisp extranet/eid-record-subscriber/service-insertion/"
        "service-type is an enumeration {firewall, s2s}; 'nat' "
        "is not a member", "/service-type}", P_SVC_TYPE)
    add("lisp45_ext_svc_type_enum",
        "LISP extranet with service-insertion type s2s "
        "(holdout)",
        {"extranet": [{"ext-name": EXT_HO,
                       "eid-record-subscriber": [
                           {"instance-id": 78,
                            "service-insertion":
                            {"service-id": 3,
                             "service-type": "s2s"}}]}]}, "valid",
        None, "/service-type}", P_SVC_TYPE)
    return cases


def _lisp_iv_cases_train():
    cases = []
    for spec in PLAIN_SPECS:
        bad, valid = spec[4], spec[5]
        cases += _plain_cases(spec, bad, valid[:2])
        cases += _plain_cases(spec, bad, valid[2:],
                              companion=COMP_DOMAIN)
    for spec in LIST_SPECS:
        cases += _list_cases(spec, spec[6], spec[7], TRAIN_CTX)
    cases += _enum_cases_train()
    return cases


def _lisp_iv_cases_holdout():
    cases = []
    for spec in PLAIN_SPECS:
        cases += _plain_cases(spec, spec[6], spec[7])
    for spec in LIST_SPECS:
        cases += _list_cases(spec, spec[8], spec[9], HOLDOUT_CTX)
    cases += _enum_cases_holdout()
    return cases


# ---------------------------------------------------------------- SR/TE
def _srte_pair45(sr_id, te_id, template, variant, sentence, before,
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
                 "before_file": (f"instances_v45/{inst_subdir}/"
                                 f"{sr_id}-before.json"),
                 "after_file": (f"instances_v45/{inst_subdir}/"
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
                 "before_file": (f"instances_v45/{inst_subdir}/"
                                 f"{te_id}-before.json"),
                 "after_file": (f"instances_v45/{inst_subdir}/"
                                f"{te_id}-after.json")},
        "source": src, "validation": None,
        "_before": before, "_after": after}
    return sr, te


# scenario pools over the plain-container classes:
# (cls, [values]) — variant i uses pool[i] (old / added / removed)
# and pool[i+1] (new) for set scenarios
SET_POOLS = [
    ("lisp45_ipv4_pmtu_min_range", [1500, 1400, 68, 65535, 1200]),
    ("lisp45_ipv6_pmtu_max_range", [1500, 9000, 68, 65535, 1400]),
    ("lisp45_ms_nmr_ttl_range", [720, 360, 1, 1440, 100]),
    ("lisp45_plat_local_range", [50, 80, 1, 100, 25]),
    ("lisp45_svc4_etr_ttl_range", [3600, 7200, 60, 10080, 1800]),
    ("lisp45_svc4_itr_ttl_range", [300, 600, 1, 900, 450]),
    ("lisp45_svc4_mcl_wt_range", [80, 50, 0, 100, 25]),
    ("lisp45_svc4_sitereg_wt_range", [50, 75, 1, 100, 33]),
    ("lisp45_svc4_smr_max_range", [10, 20, 1, 100, 5]),
    ("lisp45_svc4_dist_alt_range", [100, 150, 1, 255, 90]),
    ("lisp45_svc6_etr_ttl_range", [3600, 1800, 60, 10080, 7200]),
    ("lisp45_svceth_sitereg_wt_range", [50, 25, 1, 100, 75]),
]
ADD_POOLS = [
    ("lisp45_ipv6_pmtu_min_range", [1400, 1200, 68, 65535, 2000]),
    ("lisp45_plat_warning_range", [50, 25, 1, 95, 75]),
    ("lisp45_svc4_mcl_max_range", [5000, 10000, 0, 100000, 2500]),
    ("lisp45_svc4_mcp_interval_range", [720, 360, 1, 1440, 100]),
    ("lisp45_svc4_reghist_range", [5000, 1000, 0, 1000000, 9999]),
    ("lisp45_svceth_mcl_max_range", [5000, 7500, 0, 100000, 1250]),
]
UNSET_POOLS = [
    ("lisp45_svc4_sitereg_limit_range",
     [1000, 2000, 1, 4294967295, 500]),
    ("lisp45_svc4_smr_supp_range", [60, 120, 1, 600, 30]),
    ("lisp45_svc6_itr_ttl_range", [300, 150, 1, 900, 600]),
    ("lisp45_svceth_etr_ttl_range", [3600, 5400, 60, 10080, 900]),
]

HO_SET = [
    ("lisp45_ipv4_pmtu_min_range", 1100, 2100),
    ("lisp45_ipv6_pmtu_max_range", 1200, 2000),
    ("lisp45_ms_nmr_ttl_range", 200, 1300),
    ("lisp45_plat_local_range", 30, 90),
    ("lisp45_svc4_etr_ttl_range", 2400, 5400),
    ("lisp45_svc4_smr_max_range", 15, 55),
]
HO_ADD = [
    ("lisp45_ipv6_pmtu_min_range", 2100),
    ("lisp45_plat_warning_range", 60),
    ("lisp45_svc4_mcl_max_range", 3000),
    ("lisp45_svc4_mcp_interval_range", 200),
    ("lisp45_svc4_reghist_range", 7777),
    ("lisp45_svceth_mcl_max_range", 1500),
]
HO_UNSET = [
    ("lisp45_svc4_sitereg_limit_range", 750),
    ("lisp45_svc4_smr_supp_range", 45),
    ("lisp45_svc6_itr_ttl_range", 700),
    ("lisp45_svceth_etr_ttl_range", 1200),
]

TRAIN_VARIANT_DOMAINS = (100, 200, 300, 400)
HO_DOMAIN = 9800


def _scenarios_for(domain, idx_pairs, add_vals, unset_vals, variant):
    out = []
    base = {"domain-id": domain}
    for cls, old, new in idx_pairs:
        spec = PLAIN_BY_CLS[cls]
        segs, noun = spec[1], spec[2]
        path, parent = _plain_path(spec), _plain_parent_path(spec)
        before_p = {**base, **_nest(segs, old)}
        after_p = {**base, **_nest(segs, new)}
        out.append((f"lisp45_set_{segs[-1].replace('-', '_')}",
                    variant,
                    f"Set the LISP {noun} from {old} to {new}. "
                    f"Change nothing else.",
                    _lisp_state(before_p), _lisp_state(after_p),
                    [V4._edit(path, "set", parent, {}, {},
                              old=old, new=new)], path))
    for cls, new in add_vals:
        spec = PLAIN_BY_CLS[cls]
        segs, noun = spec[1], spec[2]
        path, parent = _plain_path(spec), _plain_parent_path(spec)
        after_p = {**base, **_nest(segs, new)}
        out.append((f"lisp45_add_{segs[-1].replace('-', '_')}",
                    variant,
                    f"Configure the LISP {noun} to {new}. "
                    f"Change nothing else.",
                    _lisp_state(base), _lisp_state(after_p),
                    [V4._edit(path, "set", parent, {}, {},
                              new=new)], path))
    for cls, old in unset_vals:
        spec = PLAIN_BY_CLS[cls]
        segs, noun = spec[1], spec[2]
        path, parent = _plain_path(spec), _plain_parent_path(spec)
        before_p = {**base, **_nest(segs, old)}
        after_p = {**base, **_nest(segs, None)}
        out.append((f"lisp45_unset_{segs[-1].replace('-', '_')}",
                    variant,
                    f"Remove the LISP {noun} setting (currently "
                    f"{old}) so it returns to its default. Change "
                    f"nothing else.",
                    _lisp_state(before_p), _lisp_state(after_p),
                    [V4._edit(path, "unset", parent, {}, {},
                              old=old)], path))
    return out


def _train_scenarios():
    out = []
    for v in range(4):
        pairs = [(cls, pool[v], pool[v + 1])
                 for cls, pool in SET_POOLS]
        adds = [(cls, pool[v]) for cls, pool in ADD_POOLS]
        unsets = [(cls, pool[v]) for cls, pool in UNSET_POOLS]
        out += _scenarios_for(TRAIN_VARIANT_DOMAINS[v], pairs,
                              adds, unsets, v)
    return out


def _holdout_scenarios():
    return _scenarios_for(HO_DOMAIN, HO_SET, HO_ADD, HO_UNSET, 0)


# ------------------------------------------------------------ batches
def gen_iv(force: bool = False) -> dict:
    if not batch_guard("iv_lisp_rest", force):
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    records = []
    for cls, label, state, intended, violated, node, path in \
            _lisp_iv_cases_train():
        rid = f"V45-IV-{len(records) + 1:04d}"
        records.append(_iv_rec45(
            rid, cls, label, state, intended, violated, node, path,
            facts, revs, f"iv45:{cls}", "iv45",
            "template_instance_v45"))
    kept, drops = V4.validate4(records, "iv45")
    kept, n_dedup = dedupe(kept, all_prompts(
        exclude=PARTS / "iv_lisp_rest.jsonl"))
    assert_train_clean(kept, "iv_lisp_rest")
    assign_splits(kept, quota=16)
    write_part("iv_lisp_rest", kept)
    return report("iv_lisp_rest", {
        "generated": len(records), "yangson_drops": drops,
        "deduped": n_dedup, "final": len(kept),
        "verdicts": dict(Counter(
            r["fact"]["intended_verdict"] for r in kept)),
        "splits": dict(Counter(r["split"] for r in kept))})


def gen_srte(force: bool = False) -> dict:
    if not batch_guard("srte_lisp_rest", force):
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    records = []
    for template, variant, sentence, before, after, edits, edited in \
            _train_scenarios():
        sr, te = _srte_pair45(
            f"V45-SR-{len(records) + 1:04d}",
            f"V45-TE-{len(records) + 2:04d}",
            template, variant, sentence, before, after, edits,
            edited, facts, revs, "srte45",
            "template_instance_v45", "scen45")
        records += [sr, te]
    kept, drops = V4.validate4(records, "srte45",
                               applier=V4.apply_edit)
    kept, n_dedup = dedupe(kept, all_prompts(
        exclude=PARTS / "srte_lisp_rest.jsonl"))
    assert_train_clean(kept, "srte_lisp_rest")
    assign_splits(kept, quota=10)
    write_part("srte_lisp_rest", kept)
    return report("srte_lisp_rest", {
        "generated": len(records), "yangson_drops": drops,
        "deduped": n_dedup, "final": len(kept),
        "families": dict(Counter(r["family"] for r in kept)),
        "splits": dict(Counter(r["split"] for r in kept))})


# ------------------------------------------------------------ holdout-v45
def gen_holdout(force: bool = False) -> dict:
    if HOLDOUT_FILE.exists() and not force:
        print(f"holdout: file exists "
              f"({len(load_jsonl(HOLDOUT_FILE))} records) — skipping")
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    out: list[dict] = []

    iv_recs = []
    for cls, label, state, intended, violated, node, path in \
            _lisp_iv_cases_holdout():
        rid = f"V45-HIV-{len(iv_recs) + 1:03d}"
        r = _iv_rec45(rid, cls, label, state, intended, violated,
                      node, path, facts, revs, f"hiv45:{cls}",
                      "iv45_holdout", "template_instance_v45_holdout")
        r["split"] = "held_out_v45"
        iv_recs.append(r)
    iv_kept, iv_drops = V4.validate4(iv_recs, "iv45_holdout")

    srte_recs = []
    for template, variant, sentence, before, after, edits, edited in \
            _holdout_scenarios():
        sr, te = _srte_pair45(
            f"V45-HSR-{len(srte_recs) + 1:03d}",
            f"V45-HTE-{len(srte_recs) + 2:03d}",
            template, variant, sentence, before, after, edits,
            edited, facts, revs, "srte45_holdout",
            "template_instance_v45_holdout", "hscen45")
        for r in (sr, te):
            r["split"] = "held_out_v45"
        srte_recs += [sr, te]
    srte_kept, srte_drops = V4.validate4(
        srte_recs, "srte45_holdout", applier=V4.apply_edit)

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
PART_NAMES = ("iv_lisp_rest", "srte_lisp_rest")


def gen_finalize() -> dict:
    import subprocess
    parts = {}
    for name in PART_NAMES:
        p = PARTS / f"{name}.jsonl"
        if not p.exists():
            raise SystemExit(f"missing part file {p}")
        parts[name] = load_jsonl(p)
    all_v45 = [r for name in PART_NAMES for r in parts[name]]
    ids = [r["id"] for r in all_v45]
    if len(ids) != len(set(ids)):
        raise SystemExit("duplicate record ids across v45 parts")
    train_add = sorted((r for r in all_v45 if r["split"] == "train"),
                       key=lambda r: r["id"])
    dev_add = sorted((r for r in all_v45 if r["split"] == "dev"),
                     key=lambda r: r["id"])
    for fname, recs in (("train_v45_additions.jsonl", train_add),
                        ("dev_v45_additions.jsonl", dev_add)):
        (CORPUS / fname).write_text(
            "".join(json.dumps(r) + "\n" for r in recs))
    holdout = load_jsonl(HOLDOUT_FILE)

    def coverage(files, out_name):
        cov_out = Path(f"/tmp/v45cov/{out_name}")
        cov_out.parent.mkdir(parents=True, exist_ok=True)
        cmd = [sys.executable, str(HERE / "v3_coverage.py"),
               "--cache", str(V4.COV_CACHE),
               "--files"] + [str(f) for f in files] + \
              ["--out", str(cov_out)]
        subprocess.run(cmd, check=True, capture_output=True,
                       text=True)
        return json.loads(cov_out.read_text())

    base_files = [CORPUS / "train_v3_combined.jsonl"]
    for n in range(4, 45):
        base_files += [CORPUS / f"train_v{n}_additions.jsonl",
                       CORPUS / f"dev_v{n}_additions.jsonl"]
    before = coverage(base_files, "before45.json")
    after = coverage(base_files + [CORPUS / "train_v45_additions.jsonl",
                                   CORPUS / "dev_v45_additions.jsonl"],
                     "after45.json")
    addendum = {
        "corpus": "v45 additions (tranche 43, DEPTH, IV + SR/TE, "
                  "router LISP rest-of-tree only; train/dev only; "
                  "benchmark v1, corpora v1-v44 and holdouts "
                  "v3-v44 frozen, untouched; no new combined file "
                  "— the v3 combined train remains the checkpoint)",
        "generator": "gen_corpus_v45.py",
        "plan": "yang-learn/CORPUS_V45_PLAN.md",
        "build_log": "yang-learn/corpus/BUILD_V45_LOG.md",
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
        "held_out_v45": {
            "total": len(holdout),
            "by_family": dict(Counter(
                r["family"] for r in holdout)),
            "file": "holdout_v45.jsonl",
            "overlap": "zero prompts shared with any v1-v45 "
                       "train/dev file, holdout-v3..v44 or "
                       "benchmark v1 (gated in-generator; "
                       "independently verified by "
                       "verify_v45_holdout.py)"},
        "coverage_strict": {
            "rule": "v3_coverage.py direct-evidence accounting",
            "denominator_raw": 154052,
            "denominator_normalized": 68248,
            "before_v45_raw": before["covered_strict_count"],
            "before_v45_normalized":
                before["covered_strict_normalized"],
            "with_v45_additions_raw": after["covered_strict_count"],
            "with_v45_additions_normalized":
                after["covered_strict_normalized"],
            "goal_raw_50pct": 77026},
        "tokens": {
            "note": "not computed in this build (same as v4-v44): "
                    "the Qwen tokenizer file used for v3 counts no "
                    "longer exists on this VM; record counts and "
                    "coverage are the reported metrics"},
        "validation": "verdicts via yangson against the scoped "
                      "library (unmodified) for every IV/SR/TE "
                      "record; SR/TE additionally apply-checked "
                      "with the v4 transparent-path applier; every "
                      "batch independently verified by fresh "
                      "checker code (verify_v45_holdout.py, "
                      "verify_v45_iv.py, verify_v45_srte.py); all "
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
            "RS was also skipped in v45: LISP rest-of-tree RS "
            "profiles are deferred to v46 (plan §5)."]}
    (CORPUS / "manifest_v45_addendum.json").write_text(
        json.dumps(addendum, indent=1))
    return report("finalize", {
        "train_additions": len(train_add),
        "dev_additions": len(dev_add),
        "holdout_v45": len(holdout),
        "coverage_before": [before["covered_strict_count"],
                            before["covered_strict_normalized"]],
        "coverage_after": [after["covered_strict_count"],
                           after["covered_strict_normalized"]]})


BATCHES = {"holdout": gen_holdout, "iv_lisp_rest": gen_iv,
           "srte_lisp_rest": gen_srte}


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
