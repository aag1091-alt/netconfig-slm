#!/usr/bin/env python3
"""Corpus v24 generator — DEPTH tranche 22 (IV + SR/TE, router LISP).

Plan: yang-learn/CORPUS_V24_PLAN.md. Corpus v1–v23 files are FROZEN:
this file never writes to any earlier corpus file. New artifacts
only: corpus/parts_v24/*.jsonl, corpus/instances_v24/,
corpus/holdout_v24.jsonl, corpus/train_v24_additions.jsonl,
corpus/dev_v24_additions.jsonl, corpus/manifest_v24_addendum.json.

Facts ONLY from pyang (wide load, via gen_corpus_v4.wide_facts);
verdicts ONLY from yangson against the scoped library
(scoped-library.json, unmodified — blocker B1 stands: BGP/RIP are
PM-only). Intended labels yangson disagrees with are DROPPED, never
relabeled. Holdout-v24 reservations (plan §2) are fixed in this
file's constants and the holdout is generated BEFORE train parts.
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
PARTS = CORPUS / "parts_v24"
INST = CORPUS / "instances_v24"
HOLDOUT_FILE = CORPUS / "holdout_v24.jsonl"
ROOT = V4.ROOT
MODEL = V4.MODEL
V4.INST = INST  # validate4 writes instance files under instances_v24

load_jsonl = V4.load_jsonl


def prior_files() -> list[Path]:
    files = [p for p in sorted(CORPUS.glob("*.jsonl"))
             if "_v24_" not in p.name and p.name != "holdout_v24.jsonl"]
    for d in sorted(CORPUS.glob("parts_v*")):
        if d.name != "parts_v24":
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
# Plan §2: train names/ids/values vs holdout names/ids/values are
# disjoint; holdout markers never appear in any train/dev record.
LS_CORE, LS_EDGE = "LS-CORE", "LS-EDGE"
RLS_CORE, RLS_EDGE = "RLS-CORE", "RLS-EDGE"
PL_CORE, SITE_CORE, EXT_CORE = "PL-CORE", "S-CORE", "EXT-CORE"
TRAIN_NAMES = (LS_CORE, LS_EDGE, RLS_CORE, RLS_EDGE,
               PL_CORE, SITE_CORE, EXT_CORE)
LS_HO, LS_HO_KEEP = "LS-HOLDOUT", "LS-HOLDOUT-KEEP"
RLS_HO, PL_HO = "RLS-HOLDOUT", "PL-HOLDOUT"
SITE_HO, EXT_HO = "S-HOLDOUT", "EXT-HOLDOUT"
HOLDOUT_MARKERS = ("HOLDOUT", "4242", "10.99.")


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
LLQ = "Cisco-IOS-XE-lisp:lisp-list"
P_LISP = "/native/router/lisp"
P_LL = "/native/router/lisp-list"
P_LL_ID = "/native/router/lisp-list/lisp"
P_MTU = "/native/router/lisp/control-packet/mtu"
P_CACHE = "/native/router/lisp/ddt/cache-limit"
P_ROOT = "/native/router/lisp/ddt/root"
P_DOMAIN = "/native/router/lisp/domain-id"
P_MH = "/native/router/lisp/multihoming-id"
P_PERIOD = "/native/router/lisp/other-xtr-probe/period"
P_PDT = "/native/router/lisp/publication-delete-timer"
P_WT = ("/native/router/lisp/map-server/site-registration/"
        "warning-threshold")
P_PMTU = "/native/router/lisp/ipv4/path-mtu-discovery/max"
P_INST = "/native/router/lisp/instance-container/instance-list"
P_INST_ID = P_INST + "/instance-id"
P_ENC4 = "/native/router/lisp/service/ipv4/encapsulation"
P_ENC6 = "/native/router/lisp/service/ipv6/encapsulation"
P_AF = ("/native/router/lisp/site/allow-locator-default-etr/"
        "address-family")
P_LD = "/native/router/lisp/locator-down/address"
P_PL_PREFIX = "/native/router/lisp/prefix-list/ipv4-prefix/prefix"
P_RLS = "/native/router/lisp/remote-locator-set"
P_RLS_ADDR = P_RLS + "/ipv4-address/address"
P_EXT_PROV = ("/native/router/lisp/extranet/eid-record-provider/"
              "instance-id")
P_PO = "/native/router/lisp/map-server/session/passive-open"
P_FPP = ("/native/router/lisp/service/ipv4/first-packet-petr/"
         "remote-locator-set")
P_LS = "/native/router/lisp/locator-set"
P_LS_NAME = P_LS + "/name"
P_DEC = ("/native/router/lisp/locator-set/ip-address/"
         "priority-and-weight/decrement")


def _pretty(state) -> str:
    return json.dumps(state, indent=1)


def _lisp_state(proc: dict) -> dict:
    return {ROOT: {"router": {LISPQ: proc}}}


def _router_state(proc: dict, ll_entries=None) -> dict:
    router = {LISPQ: proc}
    if ll_entries is not None:
        router[LLQ] = ll_entries
    return {ROOT: {"router": router}}


# ------------------------------------------------------------ IV records
def _iv_rec24(rid, cls, label, state, intended, violated, expected_node,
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
                 "instance_file": (f"instances_v24/{inst_subdir}/"
                                   f"{rid}-inst.json"),
                 "path": path},
        "source": {"modules": V4.src_modules([path], facts, revs)},
        "validation": None,
        "_instance": state}


# Range classes probed GO in plan §1. Builders take (value, ctx)
# where ctx carries the domain's locator-set name / locator IP.
# (cls, builder, path, node, noun, type_text,
#  train_bad, train_valid, holdout_bad, holdout_valid, companion)
def _b_mtu(v, ctx):
    return {"control-packet": {"mtu": v}}


def _b_cache(v, ctx):
    return {"ddt": {"cache-limit": v}}


def _b_domain(v, ctx):
    return {"domain-id": v}


def _b_mh(v, ctx):
    return {"multihoming-id": v}


def _b_period(v, ctx):
    return {"other-xtr-probe": {"period": v}}


def _b_pdt(v, ctx):
    return {"publication-delete-timer": v}


def _b_wt(v, ctx):
    return {"map-server": {"site-registration":
                           {"warning-threshold": v}}}


def _b_pmtu(v, ctx):
    return {"ipv4": {"path-mtu-discovery": {"max": v}}}


def _b_inst(v, ctx):
    return {"instance-container":
            {"instance-list": [{"instance-id": v}]}}


def _b_dec(v, ctx):
    return {"locator-set": [{"name": ctx["ls"], "ip-address": [
        {"ip": ctx["ip"], "priority-and-weight":
         {"track-peers": [None], "decrement": v}}]}]}


COMP_DOMAIN = {"domain-id": 100}
COMP_MH = {"multihoming-id": 7}
RANGE_SPECS = [
    ("lisp_mtu_range", _b_mtu, P_MTU, "/mtu}", "control-packet/mtu",
     "uint32 range 304..10000",
     (303, 10001), (304, 10000, 1500, 1400), (200,), (500, 9000),
     COMP_DOMAIN),
    ("lisp_cache_range", _b_cache, P_CACHE, "/cache-limit}",
     "ddt/cache-limit", "uint32 range 1..100000",
     (0, 100001), (1, 100000, 5000, 99999), (200000,), (77777,),
     COMP_DOMAIN),
    ("lisp_domain_range", _b_domain, P_DOMAIN, "/domain-id}",
     "domain-id", "uint32 range 1..4294967038",
     (0, 4294967039), (1, 4294967038, 100, 200), (4294967040,),
     (31337,), COMP_MH),
    ("lisp_mh_range", _b_mh, P_MH, "/multihoming-id}",
     "multihoming-id", "uint16 range 1..65535",
     (0, 65536), (1, 65535, 100, 200), (70000,), (4243,),
     COMP_DOMAIN),
    ("lisp_period_range", _b_period, P_PERIOD, "/period}",
     "other-xtr-probe/period", "uint16 range 5..900",
     (4, 901), (5, 900, 60, 300), (1000,), (77,), COMP_DOMAIN),
    ("lisp_pdt_range", _b_pdt, P_PDT, "/publication-delete-timer}",
     "publication-delete-timer", "uint16 range 3..1440",
     (2, 1441), (3, 1440, 60, 120), (2000,), (999,), COMP_DOMAIN),
    ("lisp_wt_range", _b_wt, P_WT, "/warning-threshold}",
     "map-server/site-registration/warning-threshold",
     "uint8 range 1..100",
     (0, 101), (1, 100, 50, 75), (200,), (33,), COMP_DOMAIN),
    ("lisp_pmtu_range", _b_pmtu, P_PMTU, "/max}",
     "ipv4/path-mtu-discovery/max", "uint16 range 68..65535",
     (67, 65536), (68, 65535, 1500, 9000), (66000,), (1400,),
     COMP_DOMAIN),
    ("lisp_inst_key_range", _b_inst, P_INST_ID, "/instance-id}",
     "instance-list/instance-id", "uint32 range 0..16777214",
     (16777215,), (0, 16777214, 100, 200), (16777216,), (4242,),
     COMP_DOMAIN),
    ("lisp_dec_range", _b_dec, P_DEC, "/decrement}",
     "priority-and-weight/decrement", "int16 range -255..-1",
     (0, -256), (-1, -255, -5, -100), (5,), (-42,), COMP_DOMAIN),
]
TRAIN_CTX = {"ls": LS_CORE, "ip": "10.10.0.1"}
HOLDOUT_CTX = {"ls": LS_HO, "ip": "10.99.0.1"}
HOLDOUT_COMPANION = {"domain-id": 9900}


def _range_cases(spec, bad_values, valid_values, ctx, companion=None):
    cls, build, path, node, noun, ttext = spec[:6]
    cases = []
    for bad in bad_values:
        proc = build(bad, ctx)
        if companion:
            proc = {**proc, **companion}
        cases.append((cls, f"LISP process with {noun} {bad}",
                      _lisp_state(proc), "invalid",
                      f"lisp {noun} is {ttext}; {bad} is outside "
                      f"the range", node, path))
    for good in valid_values:
        proc = build(good, ctx)
        cases.append((cls, f"LISP process with {noun} {good}",
                      _lisp_state(proc), "valid", None, node, path))
    return cases


def _special_cases_train():
    cases = []

    def add(cls, label, state, intended, violated, node, path):
        cases.append((cls, label, state, intended,
                      violated, node, path))

    def C(proc):
        return _lisp_state(proc)

    # lisp-list key range (list form, plan §1)
    for bad in (0, 65521):
        add("lisp_lisplist_key_range",
            f"LISP list entry with id {bad}",
            {ROOT: {"router": {LLQ: [{"lisp": bad}]}}}, "invalid",
            f"lisp lisp-list/lisp is uint16 range 1..65520; {bad} "
            f"is outside the range", "/lisp}", P_LL_ID)
    for good in (1, 65520):
        add("lisp_lisplist_key_range",
            f"LISP list entry with id {good}",
            {ROOT: {"router": {LLQ: [{"lisp": good}]}}}, "valid",
            None, "/lisp}", P_LL_ID)
    # service ipv4 encapsulation enumeration
    for bad in ("gre", "udp"):
        add("lisp_encap_enum",
            f"LISP process with ipv4 encapsulation {bad}",
            C({"service": {"ipv4": {"encapsulation": bad}}}),
            "invalid",
            "lisp service/ipv4/encapsulation is an enumeration "
            f"{{lisp, vxlan}}; '{bad}' is not a member",
            "/encapsulation}", P_ENC4)
    for good in ("lisp", "vxlan"):
        add("lisp_encap_enum",
            f"LISP process with ipv4 encapsulation {good}",
            C({"service": {"ipv4": {"encapsulation": good}}}),
            "valid", None, "/encapsulation}", P_ENC4)
    # site address-family enumeration
    def site_proc(af, iid=1, sname=SITE_CORE):
        return {"site": [{"sname": sname,
                          "allow-locator-default-etr": [
                              {"instance-id": iid,
                               "address-family": af}]}]}

    add("lisp_addr_family_enum", "LISP site with address-family ipv5",
        C(site_proc("ipv5")), "invalid",
        "lisp site/allow-locator-default-etr/address-family is "
        "an enumeration {ipv4, ipv6}; 'ipv5' is not a member",
        "/address-family}", P_AF)
    for good in ("ipv4", "ipv6"):
        add("lisp_addr_family_enum",
            f"LISP site with address-family {good}",
            C(site_proc(good)), "valid", None, "/address-family}",
            P_AF)
    # locator-down address union pattern
    for bad in ("999.1.1.1", "not-an-ip"):
        add("lisp_locator_down_pattern",
            f"LISP process with locator-down address {bad}",
            C({"locator-down": {"address": bad}}), "invalid",
            "lisp locator-down/address must be an IPv4 or IPv6 "
            f"address; '{bad}' matches neither", "/address}", P_LD)
    for good in ("10.1.1.1", "fd00::1"):
        add("lisp_locator_down_pattern",
            f"LISP process with locator-down address {good}",
            C({"locator-down": {"address": good}}), "valid", None,
            "/address}", P_LD)
    # prefix-list ipv4-prefix pattern
    def pl_proc(prefix, name=PL_CORE):
        return {"prefix-list": [{"name": name, "ipv4-prefix": [
            {"prefix": prefix}]}]}

    for bad in ("10.0.0.0/33", "999.0.0.0/24"):
        add("lisp_prefix_pattern",
            f"LISP prefix-list with prefix {bad}",
            C(pl_proc(bad)), "invalid",
            "lisp prefix-list/ipv4-prefix/prefix must be an "
            f"inet:ipv4-prefix; '{bad}' does not match the "
            f"pattern", "/prefix}", P_PL_PREFIX)
    for good in ("10.0.0.0/24", "192.168.0.0/16"):
        add("lisp_prefix_pattern",
            f"LISP prefix-list with prefix {good}",
            C(pl_proc(good)), "valid", None, "/prefix}", P_PL_PREFIX)
    # remote-locator-set ipv4-address pattern
    def rls_proc(addr, name=RLS_CORE):
        return {"remote-locator-set": [{"name": name,
                                        "ipv4-address": [
                                            {"address": addr}]}]}

    for bad in ("999.1.1.1", "10.2.2.256"):
        add("lisp_rls_addr_pattern",
            f"LISP remote locator set with address {bad}",
            C(rls_proc(bad)), "invalid",
            "lisp remote-locator-set/ipv4-address/address must "
            f"be an inet:ipv4-address; '{bad}' does not match "
            f"the pattern", "/address}", P_RLS_ADDR)
    add("lisp_rls_addr_pattern",
        "LISP remote locator set with address 10.2.2.2",
        C(rls_proc("10.2.2.2")), "valid", None, "/address}",
        P_RLS_ADDR)
    # ddt root union pattern
    for bad in ("999.1.1.1",):
        add("lisp_ddt_root_pattern",
            f"LISP process with ddt root {bad}",
            C({"ddt": {"root": bad}}), "invalid",
            "lisp ddt/root must be an IPv4 or IPv6 address; "
            f"'{bad}' matches neither", "/root}", P_ROOT)
    for good in ("10.3.3.3", "fd00::2"):
        add("lisp_ddt_root_pattern",
            f"LISP process with ddt root {good}",
            C({"ddt": {"root": good}}), "valid", None, "/root}",
            P_ROOT)
    # extranet provider/subscriber mutual-exclusion must
    def ext_proc(prov, sub, name=EXT_CORE):
        return {"extranet": [{"ext-name": name,
                              "eid-record-provider": [
                                  {"instance-id": prov}],
                              "eid-record-subscriber": [
                                  {"instance-id": sub}]}]}

    for prov, sub in ((7, 7), (11, 11)):
        add("lisp_extranet_must",
            f"LISP extranet with provider and subscriber "
            f"instance-id {prov}",
            C(ext_proc(prov, sub)), "invalid",
            "lisp extranet eid-record-provider and "
            "eid-record-subscriber instance-ids must differ "
            f"(must condition); both are {prov}", "/instance-id}",
            P_EXT_PROV)
    for prov, sub in ((7, 8), (11, 12)):
        add("lisp_extranet_must",
            f"LISP extranet with provider {prov} and subscriber "
            f"{sub}",
            C(ext_proc(prov, sub)), "valid", None, "/instance-id}",
            P_EXT_PROV)
    # passive-open locator-set must
    add("lisp_passive_open_must",
        "LISP process with passive-open naming a missing "
        "locator-set",
        C({"map-server": {"session": {"passive-open":
                                      "MISSING-LS"}}}), "invalid",
        "lisp map-server/session/passive-open must name a "
        "configured locator-set (must condition); no locator-set "
        "named MISSING-LS is configured", "/passive-open}", P_PO)
    for name in (LS_CORE, LS_EDGE):
        add("lisp_passive_open_must",
            f"LISP process with passive-open naming {name}",
            C({"map-server": {"session": {"passive-open": name}},
               "locator-set": [{"name": name}]}), "valid", None,
            "/passive-open}", P_PO)
    # first-packet-petr remote-locator-set must
    add("lisp_fpp_must",
        "LISP process with first-packet-petr naming a missing "
        "remote locator set",
        C({"service": {"ipv4": {"first-packet-petr":
                                {"remote-locator-set":
                                 "MISSING-RLS"}}}}), "invalid",
        "lisp service/ipv4/first-packet-petr/remote-locator-set "
        "must name a configured remote-locator-set (must "
        "condition); no remote-locator-set named MISSING-RLS is "
        "configured", "/remote-locator-set}", P_FPP)
    add("lisp_fpp_must",
        "LISP process with first-packet-petr naming RLS-CORE",
        C({"service": {"ipv4": {"first-packet-petr":
                                {"remote-locator-set": RLS_CORE}}},
           "remote-locator-set": [{"name": RLS_CORE}]}), "valid",
        None, "/remote-locator-set}", P_FPP)
    # decrement when-gate (no track-peers)
    def dec_proc(dec, track, name=LS_CORE, ip="10.10.0.1"):
        pw = {"decrement": dec}
        if track:
            pw = {"track-peers": [None], "decrement": dec}
        return {"locator-set": [{"name": name, "ip-address": [
            {"ip": ip, "priority-and-weight": pw}]}]}

    add("lisp_dec_when",
        "LISP locator set with decrement and no track-peers",
        C(dec_proc(-9, False)), "invalid",
        "lisp priority-and-weight/decrement is allowed only "
        "when track-peers is configured (when condition); "
        "track-peers is absent, so the member is not allowed",
        "/priority-and-weight}", P_DEC)
    add("lisp_dec_when",
        "LISP locator set with decrement and track-peers",
        C(dec_proc(-7, True)), "valid", None,
        "/priority-and-weight}", P_DEC)
    return cases


def _special_cases_holdout():
    cases = []

    def add(cls, label, state, intended, violated, node, path):
        cases.append((cls, label, state, intended,
                      violated, node, path))

    def C(proc):
        return _lisp_state(proc)

    add("lisp_lisplist_key_range",
        "LISP list entry with id 65522 (holdout)",
        {ROOT: {"router": {LLQ: [{"lisp": 65522}]}}}, "invalid",
        "lisp lisp-list/lisp is uint16 range 1..65520; 65522 is "
        "outside the range", "/lisp}", P_LL_ID)
    add("lisp_lisplist_key_range",
        "LISP list entry with id 4242 (holdout)",
        {ROOT: {"router": {LLQ: [{"lisp": 4242}]}}}, "valid",
        None, "/lisp}", P_LL_ID)
    add("lisp_encap_enum",
        "LISP process with ipv6 encapsulation gre (holdout)",
        C({"service": {"ipv6": {"encapsulation": "gre"}}}),
        "invalid",
        "lisp service/ipv6/encapsulation is an enumeration "
        "{lisp, vxlan}; 'gre' is not a member",
        "/encapsulation}", P_ENC6)
    add("lisp_encap_enum",
        "LISP process with ipv6 encapsulation vxlan (holdout)",
        C({"service": {"ipv6": {"encapsulation": "vxlan"}}}),
        "valid", None, "/encapsulation}", P_ENC6)
    add("lisp_addr_family_enum",
        "LISP site with address-family ipv5 (holdout)",
        C({"site": [{"sname": SITE_HO,
                     "allow-locator-default-etr": [
                         {"instance-id": 99,
                          "address-family": "ipv5"}]}]}), "invalid",
        "lisp site/allow-locator-default-etr/address-family is "
        "an enumeration {ipv4, ipv6}; 'ipv5' is not a member",
        "/address-family}", P_AF)
    add("lisp_addr_family_enum",
        "LISP site with address-family ipv6 (holdout)",
        C({"site": [{"sname": SITE_HO,
                     "allow-locator-default-etr": [
                         {"instance-id": 99,
                          "address-family": "ipv6"}]}]}), "valid",
        None, "/address-family}", P_AF)
    add("lisp_locator_down_pattern",
        "LISP process with locator-down address 999.99.0.1 "
        "(holdout)",
        C({"locator-down": {"address": "999.99.0.1"}}), "invalid",
        "lisp locator-down/address must be an IPv4 or IPv6 "
        "address; '999.99.0.1' matches neither", "/address}", P_LD)
    add("lisp_locator_down_pattern",
        "LISP process with locator-down address 10.99.0.1 "
        "(holdout)",
        C({"locator-down": {"address": "10.99.0.1"}}), "valid",
        None, "/address}", P_LD)
    add("lisp_prefix_pattern",
        "LISP prefix-list with prefix 10.99.0.0/33 (holdout)",
        C({"prefix-list": [{"name": PL_HO, "ipv4-prefix": [
            {"prefix": "10.99.0.0/33"}]}]}), "invalid",
        "lisp prefix-list/ipv4-prefix/prefix must be an "
        "inet:ipv4-prefix; '10.99.0.0/33' does not match the "
        "pattern", "/prefix}", P_PL_PREFIX)
    add("lisp_prefix_pattern",
        "LISP prefix-list with prefix 10.99.0.0/24 (holdout)",
        C({"prefix-list": [{"name": PL_HO, "ipv4-prefix": [
            {"prefix": "10.99.0.0/24"}]}]}), "valid", None,
        "/prefix}", P_PL_PREFIX)
    add("lisp_rls_addr_pattern",
        "LISP remote locator set with address 999.99.0.1 "
        "(holdout)",
        C({"remote-locator-set": [{"name": RLS_HO, "ipv4-address": [
            {"address": "999.99.0.1"}]}]}), "invalid",
        "lisp remote-locator-set/ipv4-address/address must be "
        "an inet:ipv4-address; '999.99.0.1' does not match the "
        "pattern", "/address}", P_RLS_ADDR)
    add("lisp_rls_addr_pattern",
        "LISP remote locator set with address 10.99.0.2 (holdout)",
        C({"remote-locator-set": [{"name": RLS_HO, "ipv4-address": [
            {"address": "10.99.0.2"}]}]}), "valid", None,
        "/address}", P_RLS_ADDR)
    add("lisp_ddt_root_pattern",
        "LISP process with ddt root 999.99.0.9 (holdout)",
        C({"ddt": {"root": "999.99.0.9"}}), "invalid",
        "lisp ddt/root must be an IPv4 or IPv6 address; "
        "'999.99.0.9' matches neither", "/root}", P_ROOT)
    add("lisp_ddt_root_pattern",
        "LISP process with ddt root 10.99.0.3 (holdout)",
        C({"ddt": {"root": "10.99.0.3"}}), "valid", None,
        "/root}", P_ROOT)
    add("lisp_extranet_must",
        "LISP extranet with provider and subscriber instance-id "
        "77 (holdout)",
        C({"extranet": [{"ext-name": EXT_HO,
                         "eid-record-provider": [
                             {"instance-id": 77}],
                         "eid-record-subscriber": [
                             {"instance-id": 77}]}]}), "invalid",
        "lisp extranet eid-record-provider and "
        "eid-record-subscriber instance-ids must differ (must "
        "condition); both are 77", "/instance-id}", P_EXT_PROV)
    add("lisp_extranet_must",
        "LISP extranet with provider 77 and subscriber 78 "
        "(holdout)",
        C({"extranet": [{"ext-name": EXT_HO,
                         "eid-record-provider": [
                             {"instance-id": 77}],
                         "eid-record-subscriber": [
                             {"instance-id": 78}]}]}), "valid", None,
        "/instance-id}", P_EXT_PROV)
    add("lisp_passive_open_must",
        "LISP process with passive-open naming a missing "
        "locator-set (holdout)",
        C({"map-server": {"session": {"passive-open":
                                      "HOLDOUT-MISSING"}}}),
        "invalid",
        "lisp map-server/session/passive-open must name a "
        "configured locator-set (must condition); no locator-set "
        "named HOLDOUT-MISSING is configured", "/passive-open}",
        P_PO)
    add("lisp_passive_open_must",
        "LISP process with passive-open naming LS-HOLDOUT",
        C({"map-server": {"session": {"passive-open": LS_HO}},
           "locator-set": [{"name": LS_HO}]}), "valid", None,
        "/passive-open}", P_PO)
    add("lisp_fpp_must",
        "LISP process with first-packet-petr naming a missing "
        "remote locator set (holdout)",
        C({"service": {"ipv4": {"first-packet-petr":
                                {"remote-locator-set":
                                 "HOLDOUT-MISSING"}}}}), "invalid",
        "lisp service/ipv4/first-packet-petr/remote-locator-set "
        "must name a configured remote-locator-set (must "
        "condition); no remote-locator-set named HOLDOUT-MISSING "
        "is configured", "/remote-locator-set}", P_FPP)
    add("lisp_fpp_must",
        "LISP process with first-packet-petr naming RLS-HOLDOUT",
        C({"service": {"ipv4": {"first-packet-petr":
                                {"remote-locator-set": RLS_HO}}},
           "remote-locator-set": [{"name": RLS_HO}]}), "valid",
        None, "/remote-locator-set}", P_FPP)
    add("lisp_dec_when",
        "LISP locator set with decrement and no track-peers "
        "(holdout)",
        C({"locator-set": [{"name": LS_HO, "ip-address": [
            {"ip": "10.99.0.1", "priority-and-weight":
             {"decrement": -11}}]}]}), "invalid",
        "lisp priority-and-weight/decrement is allowed only "
        "when track-peers is configured (when condition); "
        "track-peers is absent, so the member is not allowed",
        "/priority-and-weight}", P_DEC)
    add("lisp_dec_when",
        "LISP locator set with decrement and track-peers "
        "(holdout)",
        C({"locator-set": [{"name": LS_HO, "ip-address": [
            {"ip": "10.99.0.1", "priority-and-weight":
             {"track-peers": [None], "decrement": -13}}]}]}),
        "valid", None, "/priority-and-weight}", P_DEC)
    return cases


def _lisp_iv_cases_train():
    cases = []
    for spec in RANGE_SPECS:
        bad, valid = spec[6], spec[7]
        companion = spec[10]
        # round A: boundary bads + boundary valids
        cases += _range_cases(spec, bad, valid[:2], TRAIN_CTX)
        # round B: bads again with a companion leaf (distinct
        # prompts), mid valids plain
        cases += _range_cases(spec, bad, valid[2:], TRAIN_CTX,
                              companion=companion)
    cases += _special_cases_train()
    return cases


def _lisp_iv_cases_holdout():
    cases = []
    for spec in RANGE_SPECS:
        comp = HOLDOUT_COMPANION if spec[0] != "lisp_domain_range" \
            else {"multihoming-id": 77}
        cases += _range_cases(spec, spec[8], spec[9], HOLDOUT_CTX,
                              companion=comp)
    cases += _special_cases_holdout()
    return cases


# ---------------------------------------------------------------- SR/TE
def _srte_pair24(sr_id, te_id, template, variant, sentence, before,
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
                 "before_file": (f"instances_v24/{inst_subdir}/"
                                 f"{sr_id}-before.json"),
                 "after_file": (f"instances_v24/{inst_subdir}/"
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
                 "before_file": (f"instances_v24/{inst_subdir}/"
                                 f"{te_id}-before.json"),
                 "after_file": (f"instances_v24/{inst_subdir}/"
                                f"{te_id}-after.json")},
        "source": src, "validation": None,
        "_before": before, "_after": after}
    return sr, te


def _lisp_scenarios(variants):
    """(template, variant, sentence, before, after, edits, edited)

    Each variant: dict with keys domain, mtu (old,new), cache
    (old,new), period, pdt (old,new), ls, ls_keep, rls (name,
    addr), enc (old,new), inst, llid, ll_existing."""
    out = []
    for v, var in enumerate(variants):
        d = var["domain"]
        # set_mtu
        old, new = var["mtu"]
        out.append(("lisp_set_mtu", v,
                    f"Set the LISP control-packet mtu from {old} "
                    f"to {new}. Change nothing else.",
                    _lisp_state({"domain-id": d,
                                 "control-packet": {"mtu": old}}),
                    _lisp_state({"domain-id": d,
                                 "control-packet": {"mtu": new}}),
                    [V4._edit(P_MTU, "set", P_LISP, {}, {},
                              old=old, new=new)], P_MTU))
        # set_cache
        old, new = var["cache"]
        out.append(("lisp_set_cache", v,
                    f"Set the LISP ddt cache-limit from {old} to "
                    f"{new}. Change nothing else.",
                    _lisp_state({"domain-id": d,
                                 "ddt": {"cache-limit": old}}),
                    _lisp_state({"domain-id": d,
                                 "ddt": {"cache-limit": new}}),
                    [V4._edit(P_CACHE, "set", P_LISP, {}, {},
                              old=old, new=new)], P_CACHE))
        # set_domain
        out.append(("lisp_set_domain", v,
                    f"Set the LISP domain-id from {d} to "
                    f"{var['domain_new']}. Change nothing else.",
                    _lisp_state({"domain-id": d}),
                    _lisp_state({"domain-id": var["domain_new"]}),
                    [V4._edit(P_DOMAIN, "set", P_LISP, {}, {},
                              old=d, new=var["domain_new"])],
                    P_DOMAIN))
        # add_period
        n = var["period"]
        out.append(("lisp_add_period", v,
                    f"Configure the LISP other-xtr-probe period "
                    f"to {n}. Change nothing else.",
                    _lisp_state({"domain-id": d}),
                    _lisp_state({"domain-id": d,
                                 "other-xtr-probe": {"period": n}}),
                    [V4._edit(P_PERIOD, "set", P_LISP, {}, {},
                              new=n)], P_PERIOD))
        # set_pdt
        old, new = var["pdt"]
        out.append(("lisp_set_pdt", v,
                    f"Set the LISP publication-delete-timer from "
                    f"{old} to {new}. Change nothing else.",
                    _lisp_state({"domain-id": d,
                                 "publication-delete-timer": old}),
                    _lisp_state({"domain-id": d,
                                 "publication-delete-timer": new}),
                    [V4._edit(P_PDT, "set", P_LISP, {}, {},
                              old=old, new=new)], P_PDT))
        # add_locator_set
        ls = var["ls"]
        out.append(("lisp_add_ls", v,
                    f"Add the locator-set {ls} to the LISP "
                    f"process. Change nothing else.",
                    _lisp_state({"domain-id": d}),
                    _lisp_state({"domain-id": d,
                                 "locator-set": [{"name": ls}]}),
                    [V4._edit(P_LS, "add_entry", P_LS,
                              {"name": ls}, {P_LS: {"name": ls}},
                              new={"name": ls})], P_LS_NAME))
        # remove_locator_set
        keep = var["ls_keep"]
        out.append(("lisp_remove_ls", v,
                    f"Remove the locator-set {ls} from the LISP "
                    f"process. Change nothing else.",
                    _lisp_state({"domain-id": d,
                                 "locator-set": [{"name": keep},
                                                 {"name": ls}]}),
                    _lisp_state({"domain-id": d,
                                 "locator-set": [{"name": keep}]}),
                    [V4._edit(P_LS, "remove_entry", P_LS,
                              {"name": ls}, {P_LS: {"name": ls}},
                              old={"name": ls})], P_LS_NAME))
        # add_remote_locator_set
        rname, raddr = var["rls"]
        rentry = {"name": rname,
                  "ipv4-address": [{"address": raddr}]}
        out.append(("lisp_add_rls", v,
                    f"Add the remote locator set {rname} with "
                    f"IPv4 address {raddr} to the LISP process. "
                    f"Change nothing else.",
                    _lisp_state({"domain-id": d}),
                    _lisp_state({"domain-id": d,
                                 "remote-locator-set": [rentry]}),
                    [V4._edit(P_RLS, "add_entry", P_RLS,
                              {"name": rname},
                              {P_RLS: {"name": rname}},
                              new=rentry)], P_RLS_ADDR))
        # set_encap
        old, new = var["enc"]
        out.append(("lisp_set_encap", v,
                    f"Set the LISP ipv4 service encapsulation "
                    f"from {old} to {new}. Change nothing else.",
                    _lisp_state({"domain-id": d,
                                 "service": {"ipv4":
                                             {"encapsulation":
                                              old}}}),
                    _lisp_state({"domain-id": d,
                                 "service": {"ipv4":
                                             {"encapsulation":
                                              new}}}),
                    [V4._edit(P_ENC4, "set", P_LISP, {}, {},
                              old=old, new=new)], P_ENC4))
        # add_instance (pre-existing entry in-state, so the
        # instance-container intermediate exists for the applier)
        inst = var["inst"]
        inst_existing = var["inst_existing"]
        out.append(("lisp_add_inst", v,
                    f"Add the LISP instance with instance-id "
                    f"{inst}. Change nothing else.",
                    _lisp_state({"domain-id": d,
                                 "instance-container":
                                 {"instance-list":
                                  [{"instance-id":
                                    inst_existing}]}}),
                    _lisp_state({"domain-id": d,
                                 "instance-container":
                                 {"instance-list":
                                  [{"instance-id": inst_existing},
                                   {"instance-id": inst}]}}),
                    [V4._edit(P_INST, "add_entry", P_INST,
                              {"instance-id": inst},
                              {P_INST: {"instance-id": inst}},
                              new={"instance-id": inst})],
                    P_INST_ID))
        # unset_domain
        out.append(("lisp_unset_domain", v,
                    f"Remove the LISP domain-id setting "
                    f"(currently {d}) so it returns to its "
                    f"default. Change nothing else.",
                    _lisp_state({"domain-id": d,
                                 "multihoming-id": 7}),
                    _lisp_state({"multihoming-id": 7}),
                    [V4._edit(P_DOMAIN, "unset", P_LISP, {}, {},
                              old=d)], P_DOMAIN))
        # set_passive_open (locator-set present — must satisfied)
        out.append(("lisp_set_po", v,
                    f"Configure the LISP map-server passive-open "
                    f"session for locator-set {ls}. Change "
                    f"nothing else.",
                    _lisp_state({"domain-id": d,
                                 "locator-set": [{"name": ls}]}),
                    _lisp_state({"domain-id": d,
                                 "locator-set": [{"name": ls}],
                                 "map-server": {"session":
                                                {"passive-open":
                                                 ls}}}),
                    [V4._edit(P_PO, "set", P_LISP, {}, {},
                              new=ls)], P_PO))
        # add_lisplist (pre-existing entry in-state)
        llid, existing = var["llid"], var["ll_existing"]
        out.append(("lisp_add_ll", v,
                    f"Add the LISP list entry with id {llid}. "
                    f"Change nothing else.",
                    _router_state({"domain-id": d},
                                  [{"lisp": existing}]),
                    _router_state({"domain-id": d},
                                  [{"lisp": existing},
                                   {"lisp": llid}]),
                    [V4._edit(P_LL, "add_entry", P_LL,
                              {"lisp": llid}, {P_LL: {"lisp": llid}},
                              new={"lisp": llid})], P_LL_ID))
    return out


TRAIN_VARIANTS = [
    {"domain": 100, "domain_new": 101, "mtu": (1500, 1400),
     "cache": (5000, 6000), "period": 60, "pdt": (60, 120),
     "ls": LS_CORE, "ls_keep": LS_EDGE,
     "rls": (RLS_CORE, "10.2.2.2"), "enc": ("lisp", "vxlan"),
     "inst": 100, "inst_existing": 50, "llid": 1000, "ll_existing": 999},
    {"domain": 200, "domain_new": 201, "mtu": (1400, 9000),
     "cache": (6000, 1), "period": 300, "pdt": (120, 3),
     "ls": LS_EDGE, "ls_keep": LS_CORE,
     "rls": (RLS_EDGE, "10.2.2.3"), "enc": ("vxlan", "lisp"),
     "inst": 200, "inst_existing": 50, "llid": 2000, "ll_existing": 999},
    {"domain": 300, "domain_new": 301, "mtu": (9000, 304),
     "cache": (1, 100000), "period": 5, "pdt": (3, 1440),
     "ls": LS_CORE, "ls_keep": LS_EDGE,
     "rls": (RLS_CORE, "10.2.2.4"), "enc": ("lisp", "vxlan"),
     "inst": 300, "inst_existing": 50, "llid": 3000, "ll_existing": 999},
    {"domain": 400, "domain_new": 401, "mtu": (304, 10000),
     "cache": (100000, 99999), "period": 900, "pdt": (1440, 60),
     "ls": LS_EDGE, "ls_keep": LS_CORE,
     "rls": (RLS_EDGE, "10.2.2.5"), "enc": ("vxlan", "lisp"),
     "inst": 400, "inst_existing": 50, "llid": 4000, "ll_existing": 999},
]

HOLDOUT_VARIANTS = [
    {"domain": 9900, "domain_new": 9901, "mtu": (500, 9000),
     "cache": (77777, 88888), "period": 77, "pdt": (999, 111),
     "ls": LS_HO, "ls_keep": LS_HO_KEEP,
     "rls": (RLS_HO, "10.99.0.2"), "enc": ("lisp", "vxlan"),
     "inst": 4242, "inst_existing": 8887, "llid": 4242, "ll_existing": 8888},
]


# ------------------------------------------------------------ batches
def gen_iv(force: bool = False) -> dict:
    if not batch_guard("iv_lisp", force):
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    records = []
    for cls, label, state, intended, violated, node, path in \
            _lisp_iv_cases_train():
        rid = f"V24-IV-{len(records) + 1:04d}"
        records.append(_iv_rec24(
            rid, cls, label, state, intended, violated, node, path,
            facts, revs, f"iv24:{cls}", "iv24",
            "template_instance_v24"))
    kept, drops = V4.validate4(records, "iv24")
    kept, n_dedup = dedupe(kept, all_prompts(
        exclude=PARTS / "iv_lisp.jsonl"))
    assert_train_clean(kept, "iv_lisp")
    assign_splits(kept, quota=12)
    write_part("iv_lisp", kept)
    return report("iv_lisp", {
        "generated": len(records), "yangson_drops": drops,
        "deduped": n_dedup, "final": len(kept),
        "verdicts": dict(Counter(
            r["fact"]["intended_verdict"] for r in kept)),
        "splits": dict(Counter(r["split"] for r in kept))})


def gen_srte(force: bool = False) -> dict:
    if not batch_guard("srte_lisp", force):
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    records = []
    for template, variant, sentence, before, after, edits, edited in \
            _lisp_scenarios(TRAIN_VARIANTS):
        sr, te = _srte_pair24(
            f"V24-SR-{len(records) + 1:04d}",
            f"V24-TE-{len(records) + 2:04d}",
            template, variant, sentence, before, after, edits,
            edited, facts, revs, "srte24",
            "template_instance_v24", "scen24")
        records += [sr, te]
    kept, drops = V4.validate4(records, "srte24",
                               applier=V4.apply_edit)
    kept, n_dedup = dedupe(kept, all_prompts(
        exclude=PARTS / "srte_lisp.jsonl"))
    assert_train_clean(kept, "srte_lisp")
    assign_splits(kept, quota=10)
    write_part("srte_lisp", kept)
    return report("srte_lisp", {
        "generated": len(records), "yangson_drops": drops,
        "deduped": n_dedup, "final": len(kept),
        "families": dict(Counter(r["family"] for r in kept)),
        "splits": dict(Counter(r["split"] for r in kept))})


# ------------------------------------------------------------ holdout-v24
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
        rid = f"V24-HIV-{len(iv_recs) + 1:03d}"
        r = _iv_rec24(rid, cls, label, state, intended, violated,
                      node, path, facts, revs, f"hiv24:{cls}",
                      "iv24_holdout", "template_instance_v24_holdout")
        r["split"] = "held_out_v24"
        iv_recs.append(r)
    iv_kept, iv_drops = V4.validate4(iv_recs, "iv24_holdout")

    srte_recs = []
    for template, variant, sentence, before, after, edits, edited in \
            _lisp_scenarios(HOLDOUT_VARIANTS):
        sr, te = _srte_pair24(
            f"V24-HSR-{len(srte_recs) + 1:03d}",
            f"V24-HTE-{len(srte_recs) + 2:03d}",
            template, variant, sentence, before, after, edits,
            edited, facts, revs, "srte24_holdout",
            "template_instance_v24_holdout", "hscen24")
        for r in (sr, te):
            r["split"] = "held_out_v24"
        srte_recs += [sr, te]
    srte_kept, srte_drops = V4.validate4(
        srte_recs, "srte24_holdout", applier=V4.apply_edit)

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
PART_NAMES = ("iv_lisp", "srte_lisp")


def gen_finalize() -> dict:
    import subprocess
    parts = {}
    for name in PART_NAMES:
        p = PARTS / f"{name}.jsonl"
        if not p.exists():
            raise SystemExit(f"missing part file {p}")
        parts[name] = load_jsonl(p)
    all_v24 = [r for name in PART_NAMES for r in parts[name]]
    ids = [r["id"] for r in all_v24]
    if len(ids) != len(set(ids)):
        raise SystemExit("duplicate record ids across v24 parts")
    train_add = sorted((r for r in all_v24 if r["split"] == "train"),
                       key=lambda r: r["id"])
    dev_add = sorted((r for r in all_v24 if r["split"] == "dev"),
                     key=lambda r: r["id"])
    for fname, recs in (("train_v24_additions.jsonl", train_add),
                        ("dev_v24_additions.jsonl", dev_add)):
        (CORPUS / fname).write_text(
            "".join(json.dumps(r) + "\n" for r in recs))
    holdout = load_jsonl(HOLDOUT_FILE)

    def coverage(files, out_name):
        cov_out = Path(f"/tmp/v24cov/{out_name}")
        cov_out.parent.mkdir(parents=True, exist_ok=True)
        cmd = [sys.executable, str(HERE / "v3_coverage.py"),
               "--cache", str(V4.COV_CACHE),
               "--files"] + [str(f) for f in files] + \
              ["--out", str(cov_out)]
        subprocess.run(cmd, check=True, capture_output=True,
                       text=True)
        return json.loads(cov_out.read_text())

    base_files = [CORPUS / "train_v3_combined.jsonl"]
    for n in range(4, 24):
        base_files += [CORPUS / f"train_v{n}_additions.jsonl",
                       CORPUS / f"dev_v{n}_additions.jsonl"]
    before = coverage(base_files, "before24.json")
    after = coverage(base_files + [CORPUS / "train_v24_additions.jsonl",
                                   CORPUS / "dev_v24_additions.jsonl"],
                     "after24.json")
    addendum = {
        "corpus": "v24 additions (tranche 22, DEPTH, IV + SR/TE, "
                  "router LISP only; train/dev only; benchmark v1, "
                  "corpora v1-v23 and holdouts v3-v23 frozen, "
                  "untouched; no new combined file — the v3 "
                  "combined train remains the checkpoint)",
        "generator": "gen_corpus_v24.py",
        "plan": "yang-learn/CORPUS_V24_PLAN.md",
        "build_log": "yang-learn/corpus/BUILD_V24_LOG.md",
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
        "held_out_v24": {
            "total": len(holdout),
            "by_family": dict(Counter(
                r["family"] for r in holdout)),
            "file": "holdout_v24.jsonl",
            "overlap": "zero prompts shared with any v1-v24 "
                       "train/dev file, holdout-v3..v23 or "
                       "benchmark v1 (gated in-generator; "
                       "independently verified by "
                       "verify_v24_holdout.py)"},
        "coverage_strict": {
            "rule": "v3_coverage.py direct-evidence accounting",
            "denominator_raw": 154052,
            "denominator_normalized": 68248,
            "before_v24_raw": before["covered_strict_count"],
            "before_v24_normalized":
                before["covered_strict_normalized"],
            "with_v24_additions_raw": after["covered_strict_count"],
            "with_v24_additions_normalized":
                after["covered_strict_normalized"],
            "goal_raw_50pct": 77026},
        "tokens": {
            "note": "not computed in this build (same as v4-v23): "
                    "the Qwen tokenizer file used for v3 counts no "
                    "longer exists on this VM; record counts and "
                    "coverage are the reported metrics"},
        "validation": "verdicts via yangson against the scoped "
                      "library (unmodified) for every IV/SR/TE "
                      "record; SR/TE additionally apply-checked "
                      "with the v4 transparent-path applier; every "
                      "batch independently verified by fresh "
                      "checker code (verify_v24_holdout.py, "
                      "verify_v24_iv.py, verify_v24_srte.py); all "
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
            "RS was also skipped in v24: LISP RS profiles need "
            "new declarative predicate design (plan §3)."]}
    (CORPUS / "manifest_v24_addendum.json").write_text(
        json.dumps(addendum, indent=1))
    return report("finalize", {
        "train_additions": len(train_add),
        "dev_additions": len(dev_add),
        "holdout_v24": len(holdout),
        "coverage_before": [before["covered_strict_count"],
                            before["covered_strict_normalized"]],
        "coverage_after": [after["covered_strict_count"],
                           after["covered_strict_normalized"]]})


BATCHES = {"holdout": gen_holdout, "iv_lisp": gen_iv,
           "srte_lisp": gen_srte}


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
