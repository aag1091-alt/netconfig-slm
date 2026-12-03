#!/usr/bin/env python3
"""Corpus v26 generator — DEPTH tranche 24 (IV + SR/TE, policy).

Plan: yang-learn/CORPUS_V26_PLAN.md. Corpus v1–v25 files are FROZEN:
this file never writes to any earlier corpus file. New artifacts
only: corpus/parts_v26/*.jsonl, corpus/instances_v26/,
corpus/holdout_v26.jsonl, corpus/train_v26_additions.jsonl,
corpus/dev_v26_additions.jsonl, corpus/manifest_v26_addendum.json.

Facts ONLY from pyang (wide load, via gen_corpus_v4.wide_facts);
verdicts ONLY from yangson against the scoped library
(scoped-library.json, unmodified — blocker B1 stands: BGP/RIP are
PM-only). Intended labels yangson disagrees with are DROPPED, never
relabeled. Holdout-v26 reservations (plan §2) are fixed in this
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
PARTS = CORPUS / "parts_v26"
INST = CORPUS / "instances_v26"
HOLDOUT_FILE = CORPUS / "holdout_v26.jsonl"
ROOT = V4.ROOT
MODEL = V4.MODEL
V4.INST = INST  # validate4 writes instance files under instances_v26

load_jsonl = V4.load_jsonl


def prior_files() -> list[Path]:
    files = [p for p in sorted(CORPUS.glob("*.jsonl"))
             if "_v26_" not in p.name and p.name != "holdout_v26.jsonl"]
    for d in sorted(CORPUS.glob("parts_v*")):
        if d.name != "parts_v26":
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
# Plan §2: train names vs holdout names are disjoint; the holdout
# marker never appears in any train/dev record.
CM_CORE, CM_EDGE = "CM-CORE", "CM-EDGE"
PM_CORE, PM_EDGE = "PM-CORE", "PM-EDGE"
TRAIN_NAMES = (CM_CORE, CM_EDGE, PM_CORE, PM_EDGE)
CM_HO, CM_HO_KEEP, CM_HO_TGT = "CM-HOLDOUT", "CM-HOLDOUT-KEEP", \
    "CM-HOLDOUT-TARGET"
PM_HO, PM_HO_KEEP = "PM-HOLDOUT", "PM-HOLDOUT-KEEP"
HOLDOUT_MARKERS = ("HOLDOUT",)


def assert_train_clean(records, where: str) -> None:
    for r in records:
        blob = r["prompt"] + r["completion"]
        for marker in HOLDOUT_MARKERS:
            if marker in blob:
                raise SystemExit(
                    f"{where}: record {r['id']} uses holdout "
                    f"marker {marker}")


# ------------------------------------------------------------ policy states
CMQ = "Cisco-IOS-XE-policy:class-map"
PMQ = "Cisco-IOS-XE-policy:policy-map"
P_CM = "/native/policy/class-map"
P_CM_NAME = P_CM + "/name"
P_PREMATCH = P_CM + "/prematch"
P_CM_TYPE = P_CM + "/type"
P_CM_PROTO = P_CM + "/protocol"
P_CM_DESC = P_CM + "/description"
P_COS = P_CM + "/match/cos"
P_DSCP = P_CM + "/match/dscp"
P_PREC = P_CM + "/match/precedence"
P_FRDLCI = P_CM + "/match/fr-dlci"
P_QOSG = P_CM + "/match/qos-group"
P_TC = P_CM + "/match/traffic-class"
P_DC = P_CM + "/match/discard-class"
P_AGIDX = P_CM + "/match/access-group/index"
P_SGT = P_CM + "/match/sgt-name"
P_EFP = P_CM + "/match/service/efp"
P_EAP = P_CM + "/match/eap-type"
P_DAY = P_CM + "/match/day"
P_IPLIST = P_CM + "/match/ip-address-list"
P_MAC = P_CM + "/match/source-address/mac"
P_CMREF = P_CM + "/match/class-map"
P_AMP = P_CM + "/match/authorizing-method-priority/equal"
P_VLAN = P_CM + "/match/vlan/value"
P_SESS = P_CM + "/match/session-type-name"
P_CLIENT = P_CM + "/match/client-type-list"
P_PM = "/native/policy/policy-map"
P_PM_TYPE = P_PM + "/type"
P_PM_PROTO = P_PM + "/protocol"
P_PM_DESC = P_PM + "/description"
P_PM_OPT = P_PM + "/optimized"
P_PM_CLASS = P_PM + "/class"
P_PM_CLASS_NAME = P_PM_CLASS + "/name"
P_AL = P_PM_CLASS + "/action-list"
P_AL_TYPE = P_AL + "/action-type"
P_BITS_T = P_AL + "/bandwidth/bits"
P_BITS_F = (P_AL + "/action-param/bandwidth-case/bandwidth/bits")
P_PCT_T = P_AL + "/bandwidth/percent"
P_PCT_F = (P_AL + "/action-param/bandwidth-case/bandwidth/percent")
P_PLEVEL_T = P_AL + "/priority/level"
P_PLEVEL_F = (P_AL + "/action-param/priority-case/priority/level")
P_PPCT_T = P_AL + "/priority/percent"
P_PPCT_F = (P_AL + "/action-param/priority-case/priority/"
            "priority-type/percent/percent")
P_PBURST_T = P_AL + "/priority/burst"
P_PBURST_F = (P_AL + "/action-param/priority-case/priority/burst")
P_FQQL_T = P_AL + "/fair-queue/queue-limit"
P_FQQL_F = (P_AL + "/action-param/fair-queue-case/fair-queue/"
            "queue-limit")
P_TRUST_T = P_AL + "/trust"
P_TRUST_F = P_AL + "/action-param/trust-case/trust"
P_EVNUM = P_PM + "/event/class-number/number"
P_EVEXEC = P_PM + "/event/class-number/execution-type"


def _pretty(state) -> str:
    return json.dumps(state, indent=1)


def _policy_state(cm_entries=None, pm_entries=None) -> dict:
    pol = {}
    if cm_entries is not None:
        pol[CMQ] = cm_entries
    if pm_entries is not None:
        pol[PMQ] = pm_entries
    return {ROOT: {"policy": pol}}


def _cm_state(entry) -> dict:
    return _policy_state(cm_entries=[entry])


def _pm_state(entry) -> dict:
    return _policy_state(pm_entries=[entry])


def _cm(name, match=None, **kw) -> dict:
    e = {"name": name, "prematch": "match-all"}
    e.update(kw)
    if match is not None:
        e["match"] = match
    return e


def _pm_class_pm(name, cls_name, al) -> dict:
    return {"name": name, "class": [
        {"name": cls_name, "action-list": [al]}]}


# ------------------------------------------------------------ IV records
def _src_for(path, facts, revs):
    if path in facts:
        return {"modules": V4.src_modules([path], facts, revs)}
    return {"modules": V4.src_modules_any([path], revs)}


def _iv_rec26(rid, cls, label, state, intended, violated, expected_node,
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
                 "instance_file": (f"instances_v26/{inst_subdir}/"
                                   f"{rid}-inst.json"),
                 "path": path},
        "source": _src_for(path, facts, revs),
        "validation": None,
        "_instance": state}


# Range classes probed GO in plan §1. Builders take (value, ctx) and
# return a full state; ctx carries the domain's class-map / policy-map
# names. (cls, builder, path, node, noun, type_text,
#  train_bad, train_valid, holdout_bad, holdout_valid, comp)
def _b_cos(v, ctx):
    return _cm_state(_cm(ctx["cm"], match={"cos": [v]}))


def _b_dscp(v, ctx):
    return _cm_state(_cm(ctx["cm"], match={"dscp": [v]}))


def _b_prec(v, ctx):
    return _cm_state(_cm(ctx["cm"], match={"precedence": [v]}))


def _b_frdlci(v, ctx):
    return _cm_state(_cm(ctx["cm"], match={"fr-dlci": [v]}))


def _b_qosg(v, ctx):
    return _cm_state(_cm(ctx["cm"], match={"qos-group": [v]}))


def _b_tc(v, ctx):
    return _cm_state(_cm(ctx["cm"], match={"traffic-class": [v]}))


def _b_dc(v, ctx):
    return _cm_state(_cm(ctx["cm"], match={"discard-class": [v]}))


def _b_agidx(v, ctx):
    return _cm_state(_cm(ctx["cm"],
                         match={"access-group": {"index": v}}))


def _b_sgt(v, ctx):
    return _cm_state(_cm(ctx["cm"], match={"sgt-name": [v]}))


def _b_efp(v, ctx):
    return _cm_state(_cm(ctx["cm"], match={"service": [{"efp": v}]}))


def _b_amp(v, ctx):
    return _cm_state(_cm(ctx["cm"], match={
        "authorizing-method-priority": {"equal": [v]}}))


def _b_vlan(v, ctx):
    return _cm_state(_cm(ctx["cm"], match={"vlan": {"value": [v]}}))


def _b_bits(v, ctx):
    return _pm_state(_pm_class_pm(ctx["pm"], ctx["cm"], {
        "action-type": "bandwidth", "bandwidth": {"bits": v}}))


def _b_bpct(v, ctx):
    return _pm_state(_pm_class_pm(ctx["pm"], ctx["cm"], {
        "action-type": "bandwidth", "bandwidth": {"percent": v}}))


def _b_plevel(v, ctx):
    return _pm_state(_pm_class_pm(ctx["pm"], ctx["cm"], {
        "action-type": "priority", "priority": {"level": v}}))


def _b_ppct(v, ctx):
    return _pm_state(_pm_class_pm(ctx["pm"], ctx["cm"], {
        "action-type": "priority", "priority": {"percent": v}}))


def _b_pburst(v, ctx):
    return _pm_state(_pm_class_pm(ctx["pm"], ctx["cm"], {
        "action-type": "priority", "priority": {"burst": v}}))


def _b_fqql(v, ctx):
    return _pm_state(_pm_class_pm(ctx["pm"], ctx["cm"], {
        "action-type": "fair-queue", "fair-queue": {"queue-limit": v}}))


def _b_evnum(v, ctx):
    return _pm_state({"name": ctx["pm"], "type": "control", "event": [
        {"event-type": ctx.get("evt", "session-started"),
         "class-number": [{"number": v, "class": "always"}]}]})


def _comp_cm(state):
    state[ROOT]["policy"][CMQ][0]["description"] = "round-b companion"
    return state


def _comp_pm(state):
    state[ROOT]["policy"][PMQ][0]["description"] = "round-b companion"
    return state


RANGE_SPECS = [
    ("policy_cm_cos_range", _b_cos, P_COS, "/cos[",
     "class-map match/cos", "uint8 range 0..7",
     (8,), (0, 7, 5), (9,), (3,), _comp_cm),
    ("policy_cm_dscp_range", _b_dscp, P_DSCP, "/dscp/",
     "class-map match/dscp",
     "union of uint8 range 0..63 and the dscp enumeration",
     (64,), (46, 63, 0, "af11"), (65,), (34,), _comp_cm),
    ("policy_cm_precedence_range", _b_prec, P_PREC, "/precedence/",
     "class-map match/precedence",
     "union of uint8 range 0..7 and the precedence enumeration",
     (8,), (0, 7, 5), (9,), (3,), _comp_cm),
    ("policy_cm_frdlci_range", _b_frdlci, P_FRDLCI, "/fr-dlci[",
     "class-map match/fr-dlci", "uint16 range 16..1007",
     (15, 1008), (16, 1007, 100, 500), (14,), (200,), _comp_cm),
    ("policy_cm_qosgroup_range", _b_qosg, P_QOSG, "/qos-group[",
     "class-map match/qos-group", "uint16 range 0..99",
     (100,), (0, 99, 50), (101,), (42,), _comp_cm),
    ("policy_cm_trafficclass_range", _b_tc, P_TC, "/traffic-class[",
     "class-map match/traffic-class", "uint8 range 1..7",
     (0, 8), (1, 7, 4), (9,), (2,), _comp_cm),
    ("policy_cm_discardclass_range", _b_dc, P_DC, "/discard-class[",
     "class-map match/discard-class", "uint8 range 0..7",
     (8,), (0, 7, 3), (9,), (5,), _comp_cm),
    ("policy_cm_agindex_range", _b_agidx, P_AGIDX, "/index}",
     "class-map match/access-group/index", "uint32 range 1..2799",
     (0, 2800), (1, 2799, 100, 2000), (2801,), (777,), _comp_cm),
    ("policy_cm_sgt_range", _b_sgt, P_SGT, "/sgt-name[",
     "class-map match/sgt-name", "uint16 range 2..65519",
     (1, 65520), (2, 65519, 100, 1000), (65521,), (31337,),
     _comp_cm),
    ("policy_cm_efp_range", _b_efp, P_EFP, "/efp}",
     "class-map match/service/efp", "uint16 range 1..4000",
     (0, 4001), (1, 4000, 100, 2000), (4002,), (777,), _comp_cm),
    ("policy_cm_amp_equal_range", _b_amp, P_AMP, "/equal[",
     "class-map match/authorizing-method-priority/equal",
     "uint8 range 1..254",
     (0, 255), (1, 254, 100, 200), (256,), (42,), _comp_cm),
    ("policy_cm_vlan_value_range", _b_vlan, P_VLAN, "/value/",
     "class-map match/vlan/value",
     "union of uint16 range 1..4094 and string",
     (0, 4095), (1, 4094, 100, 200), (4096,), (300,), _comp_cm),
    ("policy_pm_bits_range", _b_bits, P_BITS_F, "/bits}",
     "policy-map bandwidth/bits", "uint32 range 100..40000000",
     (99, 40000001), (100, 40000000, 8000, 16000), (50,),
     (200000, 300000), _comp_pm),
    ("policy_pm_bw_percent_range", _b_bpct, P_PCT_F, "/percent}",
     "policy-map bandwidth/percent", "uint8 range 1..100",
     (0, 101), (1, 100, 50, 75), (102,), (33,), _comp_pm),
    ("policy_pm_prio_level_range", _b_plevel, P_PLEVEL_F, "/level}",
     "policy-map priority/level", "uint8 range 1..2",
     (0, 3), (1, 2), (4,), (2,), _comp_pm),
    ("policy_pm_prio_percent_range", _b_ppct, P_PPCT_F, "/percent}",
     "policy-map priority/percent", "uint16 range 1..100",
     (0, 101), (1, 100, 50, 75), (102,), (33,), _comp_pm),
    ("policy_pm_prio_burst_range", _b_pburst, P_PBURST_F, "/burst}",
     "policy-map priority/burst", "uint32 range 32..2000000",
     (31, 2000001), (32, 2000000, 2000, 64000), (30,), (5000,),
     _comp_pm),
    ("policy_pm_fq_queuelimit_range", _b_fqql, P_FQQL_F,
     "/queue-limit}", "policy-map fair-queue/queue-limit",
     "uint16 range 1..32768",
     (0, 32769), (1, 32768, 100, 1000), (32770,), (777,),
     _comp_pm),
    ("policy_pm_event_number_range", _b_evnum, P_EVNUM, "/number}",
     "policy-map event/class-number/number", "uint8 range 1..254",
     (0, 255), (1, 254, 100, 200), (0,), (42,), _comp_pm),
]
TRAIN_CTX = {"cm": CM_CORE, "pm": PM_CORE}
HOLDOUT_CTX = {"cm": CM_HO, "pm": PM_HO, "evt": "timer-expiry"}


def _range_cases(spec, bad_values, valid_values, ctx, companion=None):
    cls, build, path, node, noun, ttext = spec[:6]
    comp = spec[10]
    cases = []
    for bad in bad_values:
        state = build(bad, ctx)
        if companion:
            state = comp(state)
        cases.append((cls, f"policy with {noun} {bad}", state,
                      "invalid",
                      f"policy {noun} is {ttext}; {bad} is outside "
                      f"the range", node, path))
    for good in valid_values:
        cases.append((cls, f"policy with {noun} {good}",
                      build(good, ctx), "valid", None, node, path))
    return cases


def _special_cases_train():
    cases = []

    def add(cls, label, state, intended, violated, node, path):
        cases.append((cls, label, state, intended,
                      violated, node, path))

    # prematch mandatory (missing mandatory leaf)
    for name in (CM_CORE, CM_EDGE):
        add("policy_cm_prematch_mandatory",
            f"class-map {name} with no prematch",
            _cm_state({"name": name}), "invalid",
            "class-map prematch is mandatory; the class-map "
            "entry has no prematch leaf", "expected 'prematch'",
            P_PREMATCH)
        add("policy_cm_prematch_mandatory",
            f"class-map {name} with prematch match-all",
            _cm_state({"name": name, "prematch": "match-all"}),
            "valid", None, "expected 'prematch'", P_PREMATCH)
    # prematch enumeration
    for name, bad in ((CM_CORE, "match-some"), (CM_EDGE, "match-first")):
        add("policy_cm_prematch_enum",
            f"class-map {name} with prematch {bad}",
            _cm_state({"name": name, "prematch": bad}), "invalid",
            "class-map prematch is an enumeration {match-all, "
            f"match-any, match-none}}; '{bad}' is not a member",
            "/prematch}", P_PREMATCH)
    for name, good in ((CM_CORE, "match-any"), (CM_EDGE, "match-none")):
        add("policy_cm_prematch_enum",
            f"class-map {name} with prematch {good}",
            _cm_state({"name": name, "prematch": good}), "valid",
            None, "/prematch}", P_PREMATCH)
    # class-map type enumeration
    for name, bad in ((CM_CORE, "bogus"), (CM_EDGE, "qos")):
        add("policy_cm_type_enum",
            f"class-map {name} with type {bad}",
            _cm_state(_cm(name, type=bad)), "invalid",
            "class-map type is an enumeration {access-control, "
            "appnav, control, inspect, multicast-flows, stack, "
            f"traffic, site-manager, ngsw-qos}}; '{bad}' is not "
            f"a member", "/type}", P_CM_TYPE)
    for name, good in ((CM_CORE, "traffic"), (CM_EDGE, "inspect")):
        add("policy_cm_type_enum",
            f"class-map {name} with type {good}",
            _cm_state(_cm(name, type=good)), "valid", None,
            "/type}", P_CM_TYPE)
    # class-map protocol enumeration
    for name, bad in ((CM_CORE, "ftp"), (CM_EDGE, "gopher")):
        add("policy_cm_protocol_enum",
            f"class-map {name} with protocol {bad}",
            _cm_state(_cm(name, protocol=bad)), "invalid",
            "class-map protocol is an enumeration {aol, edonkey, "
            "fasttrack, gnutella, http, imap, kazaa2, msnmsgr, "
            f"pop3, smtp, sunrpc, ymsgr}}; '{bad}' is not a member",
            "/protocol}", P_CM_PROTO)
    for name, good in ((CM_CORE, "http"), (CM_EDGE, "smtp")):
        add("policy_cm_protocol_enum",
            f"class-map {name} with protocol {good}",
            _cm_state(_cm(name, protocol=good)), "valid", None,
            "/protocol}", P_CM_PROTO)
    # class-map name length 1..205
    for ch in ("N", "M"):
        add("policy_cm_name_length",
            f"class-map with a {206}-character name",
            _cm_state({"name": ch * 206, "prematch": "match-all"}),
            "invalid",
            "class-map name is a string of length 1..205; a "
            "206-character name is too long", "/name}", P_CM_NAME)
        add("policy_cm_name_length",
            f"class-map with a {205}-character name",
            _cm_state({"name": ch * 205, "prematch": "match-all"}),
            "valid", None, "/name}", P_CM_NAME)
    # class-map description length 1..200
    for name, ch in ((CM_CORE, "x"), (CM_EDGE, "y")):
        add("policy_cm_desc_length",
            f"class-map {name} with a 201-character description",
            _cm_state(_cm(name, description=ch * 201)), "invalid",
            "class-map description is a string of length 1..200; "
            "a 201-character description is too long",
            "/description}", P_CM_DESC)
    add("policy_cm_desc_length",
        f"class-map {CM_CORE} with a 200-character description",
        _cm_state(_cm(CM_CORE, description="x" * 200)), "valid",
        None, "/description}", P_CM_DESC)
    add("policy_cm_desc_length",
        f"class-map {CM_EDGE} with a short description",
        _cm_state(_cm(CM_EDGE, description="short description")),
        "valid", None, "/description}", P_CM_DESC)
    # match eap-type enumeration (leaf-list)
    for name, bad in ((CM_CORE, "bogus"), (CM_EDGE, "eap-fast")):
        add("policy_cm_eap_enum",
            f"class-map {name} matching eap-type {bad}",
            _cm_state(_cm(name, match={"eap-type": [bad]})),
            "invalid",
            "class-map match/eap-type is an enumeration {fast, "
            f"gtc, leap, md5, mschapv2, peap, tls}}; '{bad}' is "
            f"not a member", "/eap-type[", P_EAP)
    add("policy_cm_eap_enum",
        f"class-map {CM_CORE} matching eap-type peap",
        _cm_state(_cm(CM_CORE, match={"eap-type": ["peap"]})),
        "valid", None, "/eap-type[", P_EAP)
    add("policy_cm_eap_enum",
        f"class-map {CM_EDGE} matching eap-type tls and md5",
        _cm_state(_cm(CM_EDGE, match={"eap-type": ["tls", "md5"]})),
        "valid", None, "/eap-type[", P_EAP)
    # match day enumeration (leaf-list)
    for name, bad in ((CM_CORE, "Funday"), (CM_EDGE, "Someday")):
        add("policy_cm_day_enum",
            f"class-map {name} matching day {bad}",
            _cm_state(_cm(name, match={"day": [bad]})), "invalid",
            "class-map match/day is an enumeration {Daily, Fri, "
            "Mon, Sat, Sun, Thurs, Tue, Wed, Weekdays, Weekends}; "
            f"'{bad}' is not a member", "/day[", P_DAY)
    add("policy_cm_day_enum",
        f"class-map {CM_CORE} matching day Mon",
        _cm_state(_cm(CM_CORE, match={"day": ["Mon"]})), "valid",
        None, "/day[", P_DAY)
    add("policy_cm_day_enum",
        f"class-map {CM_EDGE} matching day Weekdays",
        _cm_state(_cm(CM_EDGE, match={"day": ["Weekdays"]})),
        "valid", None, "/day[", P_DAY)
    # match ip-address-list pattern (leaf-list)
    for name, bad in ((CM_CORE, "999.1.1.1"), (CM_EDGE, "10.256.1.1")):
        add("policy_cm_iplist_pattern",
            f"class-map {name} matching ip-address {bad}",
            _cm_state(_cm(name, match={"ip-address-list": [bad]})),
            "invalid",
            "class-map match/ip-address-list entries must be "
            f"inet:ipv4-address values; '{bad}' does not match "
            f"the pattern", "/ip-address-list[", P_IPLIST)
    add("policy_cm_iplist_pattern",
        f"class-map {CM_CORE} matching ip-address 10.1.1.1",
        _cm_state(_cm(CM_CORE, match={"ip-address-list":
                                      ["10.1.1.1"]})), "valid",
        None, "/ip-address-list[", P_IPLIST)
    add("policy_cm_iplist_pattern",
        f"class-map {CM_EDGE} matching ip-address 192.168.1.1",
        _cm_state(_cm(CM_EDGE, match={"ip-address-list":
                                      ["192.168.1.1"]})), "valid",
        None, "/ip-address-list[", P_IPLIST)
    # match source-address mac pattern (leaf-list)
    for name, bad in ((CM_CORE, "not-a-mac"),
                      (CM_EDGE, "00:11:22:33:44")):
        add("policy_cm_mac_pattern",
            f"class-map {name} matching source MAC {bad}",
            _cm_state(_cm(name, match={"source-address":
                                       {"mac": [bad]}})), "invalid",
            "class-map match/source-address/mac entries must be "
            f"yang:mac-address values; '{bad}' does not match "
            f"the pattern", "/mac[", P_MAC)
    add("policy_cm_mac_pattern",
        f"class-map {CM_CORE} matching source MAC "
        f"00:11:22:33:44:55",
        _cm_state(_cm(CM_CORE, match={"source-address": {
            "mac": ["00:11:22:33:44:55"]}})), "valid", None,
        "/mac[", P_MAC)
    add("policy_cm_mac_pattern",
        f"class-map {CM_EDGE} matching source MAC "
        f"aa:bb:cc:dd:ee:ff",
        _cm_state(_cm(CM_EDGE, match={"source-address": {
            "mac": ["aa:bb:cc:dd:ee:ff"]}})), "valid", None,
        "/mac[", P_MAC)
    # match class-map leafref
    for name, bad in ((CM_CORE, "NOPE-CM"), (CM_EDGE, "MISSING-CM")):
        add("policy_cm_classmap_leafref",
            f"class-map {name} matching unconfigured class-map "
            f"{bad}",
            _cm_state(_cm(name, match={"class-map": [bad]})),
            "invalid",
            "class-map match/class-map is a leafref to a "
            "configured class-map (instance-required); no "
            f"class-map named {bad} is configured", "/class-map[",
            P_CMREF)
    add("policy_cm_classmap_leafref",
        f"class-map {CM_EDGE} matching configured class-map "
        f"{CM_CORE}",
        _policy_state(cm_entries=[
            _cm(CM_CORE, prematch="match-any"),
            _cm(CM_EDGE, match={"class-map": [CM_CORE]})]), "valid",
        None, "/class-map[", P_CMREF)
    add("policy_cm_classmap_leafref",
        f"class-map {CM_CORE} matching configured class-map "
        f"{CM_EDGE}",
        _policy_state(cm_entries=[
            _cm(CM_EDGE, prematch="match-any"),
            _cm(CM_CORE, match={"class-map": [CM_EDGE]})]), "valid",
        None, "/class-map[", P_CMREF)
    # match session-type-name enumeration (leaf-list)
    for name, bad in ((CM_CORE, "satellite"), (CM_EDGE, "5g")):
        add("policy_cm_session_enum",
            f"class-map {name} matching session-type {bad}",
            _cm_state(_cm(name, match={"session-type-name": [bad]})),
            "invalid",
            "class-map match/session-type-name is an enumeration "
            f"{{wired, wireless}}; '{bad}' is not a member",
            "/session-type-name[", P_SESS)
    add("policy_cm_session_enum",
        f"class-map {CM_CORE} matching session-type wired",
        _cm_state(_cm(CM_CORE, match={"session-type-name":
                                      ["wired"]})), "valid", None,
        "/session-type-name[", P_SESS)
    add("policy_cm_session_enum",
        f"class-map {CM_EDGE} matching session-type wireless",
        _cm_state(_cm(CM_EDGE, match={"session-type-name":
                                      ["wireless"]})), "valid",
        None, "/session-type-name[", P_SESS)
    # match client-type-list enumeration (leaf-list)
    for name, bad in ((CM_CORE, "hologram"), (CM_EDGE, "robot")):
        add("policy_cm_client_enum",
            f"class-map {name} matching client-type {bad}",
            _cm_state(_cm(name, match={"client-type-list": [bad]})),
            "invalid",
            "class-map match/client-type-list is an enumeration "
            f"{{data, switch, video, voice}}; '{bad}' is not a "
            f"member", "/client-type-list[", P_CLIENT)
    add("policy_cm_client_enum",
        f"class-map {CM_CORE} matching client-type voice",
        _cm_state(_cm(CM_CORE, match={"client-type-list":
                                      ["voice"]})), "valid", None,
        "/client-type-list[", P_CLIENT)
    add("policy_cm_client_enum",
        f"class-map {CM_EDGE} matching client-type data",
        _cm_state(_cm(CM_EDGE, match={"client-type-list":
                                      ["data"]})), "valid", None,
        "/client-type-list[", P_CLIENT)
    # policy-map type enumeration
    for name, bad in ((PM_CORE, "bogus"), (PM_EDGE, "qos")):
        add("policy_pm_type_enum",
            f"policy-map {name} with type {bad}",
            _pm_state({"name": name, "type": bad}), "invalid",
            "policy-map type is an enumeration {access-control, "
            "appnav, inspect, control, epbr, packet-service, "
            "performance-monitor, service, service-chain, "
            f"umbrella, queueing, ngsw-qos}}; '{bad}' is not a "
            f"member", "/type}", P_PM_TYPE)
    for name, good in ((PM_CORE, "queueing"),
                       (PM_EDGE, "packet-service")):
        add("policy_pm_type_enum",
            f"policy-map {name} with type {good}",
            _pm_state({"name": name, "type": good}), "valid", None,
            "/type}", P_PM_TYPE)
    # policy-map protocol enumeration
    for name, bad in ((PM_CORE, "ftp"), (PM_EDGE, "gopher")):
        add("policy_pm_protocol_enum",
            f"policy-map {name} with protocol {bad}",
            _pm_state({"name": name, "protocol": bad}), "invalid",
            "policy-map protocol is an enumeration {avc, http, "
            f"im, imap, p2p, pop3, smtp, sunrpc}}; '{bad}' is not "
            f"a member", "/protocol}", P_PM_PROTO)
    for name, good in ((PM_CORE, "http"), (PM_EDGE, "smtp")):
        add("policy_pm_protocol_enum",
            f"policy-map {name} with protocol {good}",
            _pm_state({"name": name, "protocol": good}), "valid",
            None, "/protocol}", P_PM_PROTO)
    # policy-map description length 1..200
    for name, ch in ((PM_CORE, "x"), (PM_EDGE, "y")):
        add("policy_pm_desc_length",
            f"policy-map {name} with a 201-character description",
            _pm_state({"name": name, "description": ch * 201}),
            "invalid",
            "policy-map description is a string of length "
            "1..200; a 201-character description is too long",
            "/description}", P_PM_DESC)
    add("policy_pm_desc_length",
        f"policy-map {PM_CORE} with a 200-character description",
        _pm_state({"name": PM_CORE, "description": "x" * 200}),
        "valid", None, "/description}", P_PM_DESC)
    add("policy_pm_desc_length",
        f"policy-map {PM_EDGE} with a short description",
        _pm_state({"name": PM_EDGE, "description": "short text"}),
        "valid", None, "/description}", P_PM_DESC)
    # policy-map optimized must (type must be inspect)
    for name, t in ((PM_CORE, "queueing"), (PM_EDGE, "appnav")):
        add("policy_pm_optimized_must",
            f"policy-map {name} with optimized and type {t}",
            _pm_state({"name": name, "type": t,
                       "optimized": [None]}), "invalid",
            "policy-map optimized is allowed only when the "
            "policy-map type is inspect (must condition); the "
            f"type is {t}", "/optimized}", P_PM_OPT)
    for name in (PM_CORE, PM_EDGE):
        add("policy_pm_optimized_must",
            f"policy-map {name} with optimized and type inspect",
            _pm_state({"name": name, "type": "inspect",
                       "optimized": [None]}), "valid", None,
            "/optimized}", P_PM_OPT)
    # action-list action-type enumeration
    for pm, cm, bad in ((PM_CORE, CM_CORE, "bogus"),
                        (PM_EDGE, CM_EDGE, "shape-average")):
        add("policy_pm_actiontype_enum",
            f"policy-map {pm} class with action-type {bad}",
            _pm_state(_pm_class_pm(pm, cm, {"action-type": bad})),
            "invalid",
            "policy-map action-list/action-type is the "
            "policy-action-type enumeration {bandwidth, "
            "compression, drop, estimate, fair-queue, forward, "
            "netflow-sampler, police, priority, queue-limit, "
            f"set, shape, trust, ...}}; '{bad}' is not a member",
            "/action-type}", P_AL_TYPE)
    add("policy_pm_actiontype_enum",
        f"policy-map {PM_CORE} class with action-type bandwidth",
        _pm_state(_pm_class_pm(PM_CORE, CM_CORE, {
            "action-type": "bandwidth",
            "bandwidth": {"percent": 50}})), "valid", None,
        "/action-type}", P_AL_TYPE)
    add("policy_pm_actiontype_enum",
        f"policy-map {PM_EDGE} class with action-type priority",
        _pm_state(_pm_class_pm(PM_EDGE, CM_EDGE, {
            "action-type": "priority",
            "priority": {"level": 1}})), "valid", None,
        "/action-type}", P_AL_TYPE)
    # action-list trust enumeration
    for pm, cm, bad in ((PM_CORE, CM_CORE, "bogus"),
                        (PM_EDGE, CM_EDGE, "mpls")):
        add("policy_pm_trust_enum",
            f"policy-map {pm} class with trust {bad}",
            _pm_state(_pm_class_pm(pm, cm, {
                "action-type": "trust", "trust": bad})), "invalid",
            "policy-map action-list/trust is an enumeration "
            f"{{cos, dscp, ip-precedence}}; '{bad}' is not a "
            f"member", "/trust}", P_TRUST_F)
    add("policy_pm_trust_enum",
        f"policy-map {PM_CORE} class with trust dscp",
        _pm_state(_pm_class_pm(PM_CORE, CM_CORE, {
            "action-type": "trust", "trust": "dscp"})), "valid",
        None, "/trust}", P_TRUST_F)
    add("policy_pm_trust_enum",
        f"policy-map {PM_EDGE} class with trust cos",
        _pm_state(_pm_class_pm(PM_EDGE, CM_EDGE, {
            "action-type": "trust", "trust": "cos"})), "valid",
        None, "/trust}", P_TRUST_F)
    # event class-number execution-type enumeration
    for pm, bad in ((PM_CORE, "do-sometimes"), (PM_EDGE, "do-never")):
        add("policy_pm_event_exectype_enum",
            f"policy-map {pm} event with execution-type {bad}",
            _pm_state({"name": pm, "type": "control", "event": [
                {"event-type": "session-started", "class-number": [
                    {"number": 10, "class": "always",
                     "execution-type": bad}]}]}), "invalid",
            "policy-map event/class-number/execution-type is an "
            "enumeration {do-all, do-until-failure, "
            f"do-until-success}}; '{bad}' is not a member",
            "/execution-type}", P_EVEXEC)
    for pm, good in ((PM_CORE, "do-all"),
                     (PM_EDGE, "do-until-success")):
        add("policy_pm_event_exectype_enum",
            f"policy-map {pm} event with execution-type {good}",
            _pm_state({"name": pm, "type": "control", "event": [
                {"event-type": "session-started", "class-number": [
                    {"number": 10, "class": "always",
                     "execution-type": good}]}]}), "valid", None,
            "/execution-type}", P_EVEXEC)
    return cases


def _special_cases_holdout():
    cases = []

    def add(cls, label, state, intended, violated, node, path):
        cases.append((cls, label, state, intended,
                      violated, node, path))

    add("policy_cm_prematch_mandatory",
        "class-map CM-HOLDOUT with no prematch (holdout)",
        _cm_state({"name": CM_HO}), "invalid",
        "class-map prematch is mandatory; the class-map entry "
        "has no prematch leaf", "expected 'prematch'", P_PREMATCH)
    add("policy_cm_prematch_mandatory",
        "class-map CM-HOLDOUT with prematch match-any (holdout)",
        _cm_state({"name": CM_HO, "prematch": "match-any"}),
        "valid", None, "expected 'prematch'", P_PREMATCH)
    add("policy_cm_prematch_enum",
        "class-map CM-HOLDOUT with prematch match-some (holdout)",
        _cm_state({"name": CM_HO, "prematch": "match-some"}),
        "invalid",
        "class-map prematch is an enumeration {match-all, "
        "match-any, match-none}; 'match-some' is not a member",
        "/prematch}", P_PREMATCH)
    add("policy_cm_type_enum",
        "class-map CM-HOLDOUT with type bogus (holdout)",
        _cm_state(_cm(CM_HO, type="bogus")), "invalid",
        "class-map type is an enumeration {access-control, "
        "appnav, control, inspect, multicast-flows, stack, "
        "traffic, site-manager, ngsw-qos}; 'bogus' is not a "
        "member", "/type}", P_CM_TYPE)
    add("policy_cm_type_enum",
        "class-map CM-HOLDOUT with type control (holdout)",
        _cm_state(_cm(CM_HO, type="control")), "valid", None,
        "/type}", P_CM_TYPE)
    add("policy_cm_protocol_enum",
        "class-map CM-HOLDOUT with protocol ftp (holdout)",
        _cm_state(_cm(CM_HO, protocol="ftp")), "invalid",
        "class-map protocol is an enumeration {aol, edonkey, "
        "fasttrack, gnutella, http, imap, kazaa2, msnmsgr, "
        "pop3, smtp, sunrpc, ymsgr}; 'ftp' is not a member",
        "/protocol}", P_CM_PROTO)
    add("policy_cm_protocol_enum",
        "class-map CM-HOLDOUT with protocol pop3 (holdout)",
        _cm_state(_cm(CM_HO, protocol="pop3")), "valid", None,
        "/protocol}", P_CM_PROTO)
    add("policy_cm_name_length",
        "class-map with a 206-character H name (holdout)",
        _cm_state({"name": "H" * 206, "prematch": "match-all"}),
        "invalid",
        "class-map name is a string of length 1..205; a "
        "206-character name is too long", "/name}", P_CM_NAME)
    add("policy_cm_name_length",
        "class-map with a 205-character H name (holdout)",
        _cm_state({"name": "H" * 205, "prematch": "match-all"}),
        "valid", None, "/name}", P_CM_NAME)
    add("policy_cm_desc_length",
        "class-map CM-HOLDOUT with a 201-character description "
        "(holdout)",
        _cm_state(_cm(CM_HO, description="z" * 201)), "invalid",
        "class-map description is a string of length 1..200; a "
        "201-character description is too long", "/description}",
        P_CM_DESC)
    add("policy_cm_desc_length",
        "class-map CM-HOLDOUT with a holdout description",
        _cm_state(_cm(CM_HO, description="holdout description")),
        "valid", None, "/description}", P_CM_DESC)
    add("policy_cm_eap_enum",
        "class-map CM-HOLDOUT matching eap-type bogus (holdout)",
        _cm_state(_cm(CM_HO, match={"eap-type": ["bogus"]})),
        "invalid",
        "class-map match/eap-type is an enumeration {fast, gtc, "
        "leap, md5, mschapv2, peap, tls}; 'bogus' is not a member",
        "/eap-type[", P_EAP)
    add("policy_cm_eap_enum",
        "class-map CM-HOLDOUT matching eap-type leap (holdout)",
        _cm_state(_cm(CM_HO, match={"eap-type": ["leap"]})),
        "valid", None, "/eap-type[", P_EAP)
    add("policy_cm_day_enum",
        "class-map CM-HOLDOUT matching day Funday (holdout)",
        _cm_state(_cm(CM_HO, match={"day": ["Funday"]})), "invalid",
        "class-map match/day is an enumeration {Daily, Fri, Mon, "
        "Sat, Sun, Thurs, Tue, Wed, Weekdays, Weekends}; 'Funday' "
        "is not a member", "/day[", P_DAY)
    add("policy_cm_day_enum",
        "class-map CM-HOLDOUT matching day Fri (holdout)",
        _cm_state(_cm(CM_HO, match={"day": ["Fri"]})), "valid",
        None, "/day[", P_DAY)
    add("policy_cm_iplist_pattern",
        "class-map CM-HOLDOUT matching ip-address 999.99.0.1 "
        "(holdout)",
        _cm_state(_cm(CM_HO, match={"ip-address-list":
                                    ["999.99.0.1"]})), "invalid",
        "class-map match/ip-address-list entries must be "
        "inet:ipv4-address values; '999.99.0.1' does not match "
        "the pattern", "/ip-address-list[", P_IPLIST)
    add("policy_cm_iplist_pattern",
        "class-map CM-HOLDOUT matching ip-address 10.99.0.1 "
        "(holdout)",
        _cm_state(_cm(CM_HO, match={"ip-address-list":
                                    ["10.99.0.1"]})), "valid",
        None, "/ip-address-list[", P_IPLIST)
    add("policy_cm_mac_pattern",
        "class-map CM-HOLDOUT matching source MAC not-a-mac "
        "(holdout)",
        _cm_state(_cm(CM_HO, match={"source-address": {
            "mac": ["not-a-mac"]}})), "invalid",
        "class-map match/source-address/mac entries must be "
        "yang:mac-address values; 'not-a-mac' does not match the "
        "pattern", "/mac[", P_MAC)
    add("policy_cm_mac_pattern",
        "class-map CM-HOLDOUT matching source MAC "
        "00:99:22:33:44:55 (holdout)",
        _cm_state(_cm(CM_HO, match={"source-address": {
            "mac": ["00:99:22:33:44:55"]}})), "valid", None,
        "/mac[", P_MAC)
    add("policy_cm_classmap_leafref",
        "class-map CM-HOLDOUT matching unconfigured class-map "
        "NOPE-HOLDOUT (holdout)",
        _cm_state(_cm(CM_HO, match={"class-map": ["NOPE-HOLDOUT"]})),
        "invalid",
        "class-map match/class-map is a leafref to a configured "
        "class-map (instance-required); no class-map named "
        "NOPE-HOLDOUT is configured", "/class-map[", P_CMREF)
    add("policy_cm_classmap_leafref",
        "class-map CM-HOLDOUT matching configured class-map "
        "CM-HOLDOUT-TARGET (holdout)",
        _policy_state(cm_entries=[
            _cm(CM_HO_TGT, prematch="match-any"),
            _cm(CM_HO, match={"class-map": [CM_HO_TGT]})]), "valid",
        None, "/class-map[", P_CMREF)
    add("policy_cm_session_enum",
        "class-map CM-HOLDOUT matching session-type satellite "
        "(holdout)",
        _cm_state(_cm(CM_HO, match={"session-type-name":
                                    ["satellite"]})), "invalid",
        "class-map match/session-type-name is an enumeration "
        "{wired, wireless}; 'satellite' is not a member",
        "/session-type-name[", P_SESS)
    add("policy_cm_session_enum",
        "class-map CM-HOLDOUT matching session-type wireless "
        "(holdout)",
        _cm_state(_cm(CM_HO, match={"session-type-name":
                                    ["wireless"]})), "valid", None,
        "/session-type-name[", P_SESS)
    add("policy_cm_client_enum",
        "class-map CM-HOLDOUT matching client-type hologram "
        "(holdout)",
        _cm_state(_cm(CM_HO, match={"client-type-list":
                                    ["hologram"]})), "invalid",
        "class-map match/client-type-list is an enumeration "
        "{data, switch, video, voice}; 'hologram' is not a member",
        "/client-type-list[", P_CLIENT)
    add("policy_cm_client_enum",
        "class-map CM-HOLDOUT matching client-type video "
        "(holdout)",
        _cm_state(_cm(CM_HO, match={"client-type-list": ["video"]})),
        "valid", None, "/client-type-list[", P_CLIENT)
    add("policy_pm_type_enum",
        "policy-map PM-HOLDOUT with type bogus (holdout)",
        _pm_state({"name": PM_HO, "type": "bogus"}), "invalid",
        "policy-map type is an enumeration {access-control, "
        "appnav, inspect, control, epbr, packet-service, "
        "performance-monitor, service, service-chain, umbrella, "
        "queueing, ngsw-qos}; 'bogus' is not a member", "/type}",
        P_PM_TYPE)
    add("policy_pm_type_enum",
        "policy-map PM-HOLDOUT with type service (holdout)",
        _pm_state({"name": PM_HO, "type": "service"}), "valid",
        None, "/type}", P_PM_TYPE)
    add("policy_pm_protocol_enum",
        "policy-map PM-HOLDOUT with protocol ftp (holdout)",
        _pm_state({"name": PM_HO, "protocol": "ftp"}), "invalid",
        "policy-map protocol is an enumeration {avc, http, im, "
        "imap, p2p, pop3, smtp, sunrpc}; 'ftp' is not a member",
        "/protocol}", P_PM_PROTO)
    add("policy_pm_protocol_enum",
        "policy-map PM-HOLDOUT with protocol imap (holdout)",
        _pm_state({"name": PM_HO, "protocol": "imap"}), "valid",
        None, "/protocol}", P_PM_PROTO)
    add("policy_pm_desc_length",
        "policy-map PM-HOLDOUT with a 201-character description "
        "(holdout)",
        _pm_state({"name": PM_HO, "description": "z" * 201}),
        "invalid",
        "policy-map description is a string of length 1..200; a "
        "201-character description is too long", "/description}",
        P_PM_DESC)
    add("policy_pm_desc_length",
        "policy-map PM-HOLDOUT with a holdout description",
        _pm_state({"name": PM_HO,
                   "description": "holdout pm description"}),
        "valid", None, "/description}", P_PM_DESC)
    add("policy_pm_optimized_must",
        "policy-map PM-HOLDOUT with optimized and type queueing "
        "(holdout)",
        _pm_state({"name": PM_HO, "type": "queueing",
                   "optimized": [None]}), "invalid",
        "policy-map optimized is allowed only when the "
        "policy-map type is inspect (must condition); the type "
        "is queueing", "/optimized}", P_PM_OPT)
    add("policy_pm_optimized_must",
        "policy-map PM-HOLDOUT with optimized and type inspect "
        "(holdout)",
        _pm_state({"name": PM_HO, "type": "inspect",
                   "optimized": [None]}), "valid", None,
        "/optimized}", P_PM_OPT)
    add("policy_pm_actiontype_enum",
        "policy-map PM-HOLDOUT class with action-type bogus "
        "(holdout)",
        _pm_state(_pm_class_pm(PM_HO, CM_HO, {"action-type": "bogus"})),
        "invalid",
        "policy-map action-list/action-type is the "
        "policy-action-type enumeration {bandwidth, compression, "
        "drop, estimate, fair-queue, forward, netflow-sampler, "
        "police, priority, queue-limit, set, shape, trust, ...}; "
        "'bogus' is not a member", "/action-type}", P_AL_TYPE)
    add("policy_pm_actiontype_enum",
        "policy-map PM-HOLDOUT class with action-type bandwidth "
        "(holdout)",
        _pm_state(_pm_class_pm(PM_HO, CM_HO, {
            "action-type": "bandwidth",
            "bandwidth": {"percent": 33}})), "valid", None,
        "/action-type}", P_AL_TYPE)
    add("policy_pm_trust_enum",
        "policy-map PM-HOLDOUT class with trust bogus (holdout)",
        _pm_state(_pm_class_pm(PM_HO, CM_HO, {
            "action-type": "trust", "trust": "bogus"})), "invalid",
        "policy-map action-list/trust is an enumeration {cos, "
        "dscp, ip-precedence}; 'bogus' is not a member", "/trust}",
        P_TRUST_F)
    add("policy_pm_trust_enum",
        "policy-map PM-HOLDOUT class with trust ip-precedence "
        "(holdout)",
        _pm_state(_pm_class_pm(PM_HO, CM_HO, {
            "action-type": "trust", "trust": "ip-precedence"})),
        "valid", None, "/trust}", P_TRUST_F)
    add("policy_pm_event_exectype_enum",
        "policy-map PM-HOLDOUT event with execution-type "
        "do-sometimes (holdout)",
        _pm_state({"name": PM_HO, "type": "control", "event": [
            {"event-type": "timer-expiry", "class-number": [
                {"number": 42, "class": "always",
                 "execution-type": "do-sometimes"}]}]}), "invalid",
        "policy-map event/class-number/execution-type is an "
        "enumeration {do-all, do-until-failure, do-until-success}; "
        "'do-sometimes' is not a member", "/execution-type}",
        P_EVEXEC)
    add("policy_pm_event_exectype_enum",
        "policy-map PM-HOLDOUT event with execution-type "
        "do-until-failure (holdout)",
        _pm_state({"name": PM_HO, "type": "control", "event": [
            {"event-type": "timer-expiry", "class-number": [
                {"number": 42, "class": "always",
                 "execution-type": "do-until-failure"}]}]}), "valid",
        None, "/execution-type}", P_EVEXEC)
    return cases


def _policy_iv_cases_train():
    cases = []
    for spec in RANGE_SPECS:
        bad, valid = spec[6], spec[7]
        # round A: boundary bads + boundary valids
        cases += _range_cases(spec, bad, valid[:2], TRAIN_CTX)
        # round B: bads again with a companion leaf (distinct
        # prompts), remaining valids plain
        cases += _range_cases(spec, bad, valid[2:], TRAIN_CTX,
                              companion=True)
    cases += _special_cases_train()
    return cases


def _policy_iv_cases_holdout():
    cases = []
    for spec in RANGE_SPECS:
        cases += _range_cases(spec, spec[8], spec[9], HOLDOUT_CTX)
    cases += _special_cases_holdout()
    return cases


# ---------------------------------------------------------------- SR/TE
def _srte_pair26(sr_id, te_id, template, variant, sentence, before,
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
                 "before_file": (f"instances_v26/{inst_subdir}/"
                                 f"{sr_id}-before.json"),
                 "after_file": (f"instances_v26/{inst_subdir}/"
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
                 "before_file": (f"instances_v26/{inst_subdir}/"
                                 f"{te_id}-before.json"),
                 "after_file": (f"instances_v26/{inst_subdir}/"
                                f"{te_id}-after.json")},
        "source": src, "validation": None,
        "_before": before, "_after": after}
    return sr, te


def _policy_scenarios(variants):
    """(template, variant, sentence, before, after, edits, edited)

    Each variant: dict with keys cm, cm_keep, pm, pm_keep, cos
    (old,new), dscp (old,new), prematch (old,new), desc (old,new),
    pmtype (old,new), bits (old,new), pct (old,new), trust
    (old,new), new_cm, new_pm."""
    out = []
    for v, var in enumerate(variants):
        cm, cmk = var["cm"], var["cm_keep"]
        pm, pmk = var["pm"], var["pm_keep"]
        cmk_e = {P_CM: {"name": cm}}
        pmk_e = {P_PM: {"name": pm}}
        # set_cos
        old, new = var["cos"]
        out.append(("pol_set_cos", v,
                    f"Set the match cos of class-map {cm} from "
                    f"{old} to {new}. Change nothing else.",
                    _cm_state(_cm(cm, match={"cos": [old]})),
                    _cm_state(_cm(cm, match={"cos": [new]})),
                    [V4._edit(P_COS, "set", P_CM, {"name": cm},
                              cmk_e, old=[old], new=[new])], P_COS))
        # set_dscp
        old, new = var["dscp"]
        out.append(("pol_set_dscp", v,
                    f"Set the match dscp of class-map {cm} from "
                    f"{old} to {new}. Change nothing else.",
                    _cm_state(_cm(cm, match={"dscp": [old]})),
                    _cm_state(_cm(cm, match={"dscp": [new]})),
                    [V4._edit(P_DSCP, "set", P_CM, {"name": cm},
                              cmk_e, old=[old], new=[new])], P_DSCP))
        # set_prematch
        old, new = var["prematch"]
        out.append(("pol_set_prematch", v,
                    f"Set the prematch of class-map {cm} from {old} "
                    f"to {new}. Change nothing else.",
                    _cm_state({"name": cm, "prematch": old}),
                    _cm_state({"name": cm, "prematch": new}),
                    [V4._edit(P_PREMATCH, "set", P_CM, {"name": cm},
                              cmk_e, old=old, new=new)], P_PREMATCH))
        # set_cm_desc
        old, new = var["desc"]
        out.append(("pol_set_cm_desc", v,
                    f"Set the description of class-map {cm} from "
                    f"'{old}' to '{new}'. Change nothing else.",
                    _cm_state(_cm(cm, description=old)),
                    _cm_state(_cm(cm, description=new)),
                    [V4._edit(P_CM_DESC, "set", P_CM, {"name": cm},
                              cmk_e, old=old, new=new)], P_CM_DESC))
        # add_cm (pre-existing entry in-state)
        ncm = var["new_cm"]
        new_entry = {"name": ncm, "prematch": "match-any"}
        out.append(("pol_add_cm", v,
                    f"Add the class-map {ncm} with prematch "
                    f"match-any. Change nothing else.",
                    _policy_state(cm_entries=[_cm(cmk)]),
                    _policy_state(cm_entries=[_cm(cmk), new_entry]),
                    [V4._edit(P_CM, "add_entry", P_CM,
                              {"name": ncm}, {P_CM: {"name": ncm}},
                              new=new_entry)], P_PREMATCH))
        # remove_cm (removed entry carries the variant's cos so
        # v0/v2 and v1/v3 prompts stay distinct — the plain entry
        # repeats across those variant pairs)
        rm_cm_entry = _cm(cm, match={"cos": [var["cos"][0]]})
        out.append(("pol_remove_cm", v,
                    f"Remove the class-map {cm}. Change nothing "
                    f"else.",
                    _policy_state(cm_entries=[_cm(cmk), rm_cm_entry]),
                    _policy_state(cm_entries=[_cm(cmk)]),
                    [V4._edit(P_CM, "remove_entry", P_CM,
                              {"name": cm}, {P_CM: {"name": cm}},
                              old=rm_cm_entry)], P_PREMATCH))
        # set_pm_type
        old, new = var["pmtype"]
        out.append(("pol_set_pm_type", v,
                    f"Set the type of policy-map {pm} from {old} "
                    f"to {new}. Change nothing else.",
                    _pm_state({"name": pm, "type": old}),
                    _pm_state({"name": pm, "type": new}),
                    [V4._edit(P_PM_TYPE, "set", P_PM, {"name": pm},
                              pmk_e, old=old, new=new)], P_PM_TYPE))
        # set_bw_bits
        old, new = var["bits"]

        def bw_pm(bits_v):
            return {"name": pm, "class": [{"name": cm,
                    "action-list": [{"action-type": "bandwidth",
                                     "bandwidth": {"bits": bits_v}}]}]}

        al_keys = {P_PM: {"name": pm}, P_PM_CLASS: {"name": cm},
                   P_AL: {"action-type": "bandwidth"}}
        out.append(("pol_set_bw_bits", v,
                    f"Set the bandwidth bits of policy-map {pm} "
                    f"class {cm} from {old} to {new}. Change "
                    f"nothing else.",
                    _pm_state(bw_pm(old)), _pm_state(bw_pm(new)),
                    [V4._edit(P_BITS_T, "set", P_AL,
                              {"action-type": "bandwidth"}, al_keys,
                              old=old, new=new)], P_BITS_F))
        # set_bw_percent
        old, new = var["pct"]

        def bp_pm(pct_v):
            return {"name": pm, "class": [{"name": cm,
                    "action-list": [{"action-type": "bandwidth",
                                     "bandwidth":
                                     {"percent": pct_v}}]}]}

        out.append(("pol_set_bw_percent", v,
                    f"Set the bandwidth percent of policy-map {pm} "
                    f"class {cm} from {old} to {new}. Change "
                    f"nothing else.",
                    _pm_state(bp_pm(old)), _pm_state(bp_pm(new)),
                    [V4._edit(P_PCT_T, "set", P_AL,
                              {"action-type": "bandwidth"}, al_keys,
                              old=old, new=new)], P_PCT_F))
        # add_pm_class (pre-existing class entry in-state)
        out.append(("pol_add_pm_class", v,
                    f"Add the class {ncm} to policy-map {pm}. "
                    f"Change nothing else.",
                    _pm_state({"name": pm,
                               "class": [{"name": cmk}]}),
                    _pm_state({"name": pm,
                               "class": [{"name": cmk},
                                         {"name": ncm}]}),
                    [V4._edit(P_PM_CLASS, "add_entry", P_PM_CLASS,
                              {"name": ncm},
                              {P_PM: {"name": pm},
                               P_PM_CLASS: {"name": ncm}},
                              new={"name": ncm})], P_PM_CLASS_NAME))
        # remove_pm_class (removed entry carries the variant's
        # trust action, same distinctness reason as remove_cm)
        rm_cls_entry = {"name": cm, "action-list": [
            {"action-type": "trust", "trust": var["trust"][0]}]}
        out.append(("pol_remove_pm_class", v,
                    f"Remove the class {cm} from policy-map {pm}. "
                    f"Change nothing else.",
                    _pm_state({"name": pm,
                               "class": [{"name": cmk},
                                         rm_cls_entry]}),
                    _pm_state({"name": pm,
                               "class": [{"name": cmk}]}),
                    [V4._edit(P_PM_CLASS, "remove_entry", P_PM_CLASS,
                              {"name": cm},
                              {P_PM: {"name": pm},
                               P_PM_CLASS: {"name": cm}},
                              old=rm_cls_entry)], P_PM_CLASS_NAME))
        # add_pm (pre-existing entry in-state)
        npm = var["new_pm"]
        new_pm_entry = {"name": npm, "type": "queueing"}
        out.append(("pol_add_pm", v,
                    f"Add the policy-map {npm} with type queueing. "
                    f"Change nothing else.",
                    _policy_state(pm_entries=[{"name": pmk}]),
                    _policy_state(pm_entries=[{"name": pmk},
                                              new_pm_entry]),
                    [V4._edit(P_PM, "add_entry", P_PM,
                              {"name": npm}, {P_PM: {"name": npm}},
                              new=new_pm_entry)], P_PM_TYPE))
        # set_trust
        old, new = var["trust"]

        def tr_pm(tr_v):
            return {"name": pm, "class": [{"name": cm,
                    "action-list": [{"action-type": "trust",
                                     "trust": tr_v}]}]}

        tr_keys = {P_PM: {"name": pm}, P_PM_CLASS: {"name": cm},
                   P_AL: {"action-type": "trust"}}
        out.append(("pol_set_trust", v,
                    f"Set the trust of policy-map {pm} class {cm} "
                    f"from {old} to {new}. Change nothing else.",
                    _pm_state(tr_pm(old)), _pm_state(tr_pm(new)),
                    [V4._edit(P_TRUST_T, "set", P_AL,
                              {"action-type": "trust"}, tr_keys,
                              old=old, new=new)], P_TRUST_F))
    return out


TRAIN_VARIANTS = [
    {"cm": CM_CORE, "cm_keep": CM_EDGE, "pm": PM_CORE,
     "pm_keep": PM_EDGE, "cos": (5, 3), "dscp": (46, 34),
     "prematch": ("match-all", "match-any"),
     "desc": ("core class", "edge class"),
     "pmtype": ("queueing", "packet-service"),
     "bits": (8000, 16000), "pct": (50, 75),
     "trust": ("dscp", "cos"), "new_cm": "CM-NEW-A",
     "new_pm": "PM-NEW-A"},
    {"cm": CM_EDGE, "cm_keep": CM_CORE, "pm": PM_EDGE,
     "pm_keep": PM_CORE, "cos": (0, 7), "dscp": (0, 63),
     "prematch": ("match-any", "match-none"),
     "desc": ("edge class", "core class"),
     "pmtype": ("packet-service", "queueing"),
     "bits": (16000, 100), "pct": (75, 1),
     "trust": ("cos", "ip-precedence"), "new_cm": "CM-NEW-B",
     "new_pm": "PM-NEW-B"},
    {"cm": CM_CORE, "cm_keep": CM_EDGE, "pm": PM_CORE,
     "pm_keep": PM_EDGE, "cos": (7, 0), "dscp": (63, 0),
     "prematch": ("match-none", "match-all"),
     "desc": ("core class", "core class v2"),
     "pmtype": ("queueing", "inspect"),
     "bits": (100, 40000000), "pct": (1, 100),
     "trust": ("ip-precedence", "dscp"), "new_cm": "CM-NEW-C",
     "new_pm": "PM-NEW-C"},
    {"cm": CM_EDGE, "cm_keep": CM_CORE, "pm": PM_EDGE,
     "pm_keep": PM_CORE, "cos": (3, 5), "dscp": (34, 46),
     "prematch": ("match-all", "match-none"),
     "desc": ("edge class", "edge class v2"),
     "pmtype": ("inspect", "queueing"),
     "bits": (40000000, 8000), "pct": (100, 50),
     "trust": ("dscp", "ip-precedence"), "new_cm": "CM-NEW-D",
     "new_pm": "PM-NEW-D"},
]

HOLDOUT_VARIANTS = [
    {"cm": CM_HO, "cm_keep": CM_HO_KEEP, "pm": PM_HO,
     "pm_keep": PM_HO_KEEP, "cos": (1, 6), "dscp": (10, 20),
     "prematch": ("match-all", "match-any"),
     "desc": ("holdout class", "holdout class v2"),
     "pmtype": ("queueing", "packet-service"),
     "bits": (200000, 300000), "pct": (33, 66),
     "trust": ("dscp", "cos"), "new_cm": "CM-HOLDOUT-NEW",
     "new_pm": "PM-HOLDOUT-NEW"},
]


# ------------------------------------------------------------ batches
def gen_iv(force: bool = False) -> dict:
    if not batch_guard("iv_policy", force):
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    records = []
    for cls, label, state, intended, violated, node, path in \
            _policy_iv_cases_train():
        rid = f"V26-IV-{len(records) + 1:04d}"
        records.append(_iv_rec26(
            rid, cls, label, state, intended, violated, node, path,
            facts, revs, f"iv26:{cls}", "iv26",
            "template_instance_v26"))
    kept, drops = V4.validate4(records, "iv26")
    kept, n_dedup = dedupe(kept, all_prompts(
        exclude=PARTS / "iv_policy.jsonl"))
    assert_train_clean(kept, "iv_policy")
    assign_splits(kept, quota=12)
    write_part("iv_policy", kept)
    return report("iv_policy", {
        "generated": len(records), "yangson_drops": drops,
        "deduped": n_dedup, "final": len(kept),
        "verdicts": dict(Counter(
            r["fact"]["intended_verdict"] for r in kept)),
        "splits": dict(Counter(r["split"] for r in kept))})


def gen_srte(force: bool = False) -> dict:
    if not batch_guard("srte_policy", force):
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    records = []
    for template, variant, sentence, before, after, edits, edited in \
            _policy_scenarios(TRAIN_VARIANTS):
        sr, te = _srte_pair26(
            f"V26-SR-{len(records) + 1:04d}",
            f"V26-TE-{len(records) + 2:04d}",
            template, variant, sentence, before, after, edits,
            edited, facts, revs, "srte26",
            "template_instance_v26", "scen26")
        records += [sr, te]
    kept, drops = V4.validate4(records, "srte26",
                               applier=V4.apply_edit)
    kept, n_dedup = dedupe(kept, all_prompts(
        exclude=PARTS / "srte_policy.jsonl"))
    assert_train_clean(kept, "srte_policy")
    assign_splits(kept, quota=10)
    write_part("srte_policy", kept)
    return report("srte_policy", {
        "generated": len(records), "yangson_drops": drops,
        "deduped": n_dedup, "final": len(kept),
        "families": dict(Counter(r["family"] for r in kept)),
        "splits": dict(Counter(r["split"] for r in kept))})


# ------------------------------------------------------------ holdout-v26
def gen_holdout(force: bool = False) -> dict:
    if HOLDOUT_FILE.exists() and not force:
        print(f"holdout: file exists "
              f"({len(load_jsonl(HOLDOUT_FILE))} records) — skipping")
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    out: list[dict] = []

    iv_recs = []
    for cls, label, state, intended, violated, node, path in \
            _policy_iv_cases_holdout():
        rid = f"V26-HIV-{len(iv_recs) + 1:03d}"
        r = _iv_rec26(rid, cls, label, state, intended, violated,
                      node, path, facts, revs, f"hiv26:{cls}",
                      "iv26_holdout", "template_instance_v26_holdout")
        r["split"] = "held_out_v26"
        iv_recs.append(r)
    iv_kept, iv_drops = V4.validate4(iv_recs, "iv26_holdout")

    srte_recs = []
    for template, variant, sentence, before, after, edits, edited in \
            _policy_scenarios(HOLDOUT_VARIANTS):
        sr, te = _srte_pair26(
            f"V26-HSR-{len(srte_recs) + 1:03d}",
            f"V26-HTE-{len(srte_recs) + 2:03d}",
            template, variant, sentence, before, after, edits,
            edited, facts, revs, "srte26_holdout",
            "template_instance_v26_holdout", "hscen26")
        for r in (sr, te):
            r["split"] = "held_out_v26"
        srte_recs += [sr, te]
    srte_kept, srte_drops = V4.validate4(
        srte_recs, "srte26_holdout", applier=V4.apply_edit)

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
PART_NAMES = ("iv_policy", "srte_policy")


def gen_finalize() -> dict:
    import subprocess
    parts = {}
    for name in PART_NAMES:
        p = PARTS / f"{name}.jsonl"
        if not p.exists():
            raise SystemExit(f"missing part file {p}")
        parts[name] = load_jsonl(p)
    all_v26 = [r for name in PART_NAMES for r in parts[name]]
    ids = [r["id"] for r in all_v26]
    if len(ids) != len(set(ids)):
        raise SystemExit("duplicate record ids across v26 parts")
    train_add = sorted((r for r in all_v26 if r["split"] == "train"),
                       key=lambda r: r["id"])
    dev_add = sorted((r for r in all_v26 if r["split"] == "dev"),
                     key=lambda r: r["id"])
    for fname, recs in (("train_v26_additions.jsonl", train_add),
                        ("dev_v26_additions.jsonl", dev_add)):
        (CORPUS / fname).write_text(
            "".join(json.dumps(r) + "\n" for r in recs))
    holdout = load_jsonl(HOLDOUT_FILE)

    def coverage(files, out_name):
        cov_out = Path(f"/tmp/v26cov/{out_name}")
        cov_out.parent.mkdir(parents=True, exist_ok=True)
        cmd = [sys.executable, str(HERE / "v3_coverage.py"),
               "--cache", str(V4.COV_CACHE),
               "--files"] + [str(f) for f in files] + \
              ["--out", str(cov_out)]
        subprocess.run(cmd, check=True, capture_output=True,
                       text=True)
        return json.loads(cov_out.read_text())

    base_files = [CORPUS / "train_v3_combined.jsonl"]
    for n in range(4, 26):
        base_files += [CORPUS / f"train_v{n}_additions.jsonl",
                       CORPUS / f"dev_v{n}_additions.jsonl"]
    before = coverage(base_files, "before26.json")
    after = coverage(base_files + [CORPUS / "train_v26_additions.jsonl",
                                   CORPUS / "dev_v26_additions.jsonl"],
                     "after26.json")
    addendum = {
        "corpus": "v26 additions (tranche 24, DEPTH, IV + SR/TE, "
                  "policy only; train/dev only; benchmark v1, "
                  "corpora v1-v25 and holdouts v3-v25 frozen, "
                  "untouched; no new combined file — the v3 "
                  "combined train remains the checkpoint)",
        "generator": "gen_corpus_v26.py",
        "plan": "yang-learn/CORPUS_V26_PLAN.md",
        "build_log": "yang-learn/corpus/BUILD_V26_LOG.md",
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
        "held_out_v26": {
            "total": len(holdout),
            "by_family": dict(Counter(
                r["family"] for r in holdout)),
            "file": "holdout_v26.jsonl",
            "overlap": "zero prompts shared with any v1-v26 "
                       "train/dev file, holdout-v3..v25 or "
                       "benchmark v1 (gated in-generator; "
                       "independently verified by "
                       "verify_v26_holdout.py)"},
        "coverage_strict": {
            "rule": "v3_coverage.py direct-evidence accounting",
            "denominator_raw": 154052,
            "denominator_normalized": 68248,
            "before_v26_raw": before["covered_strict_count"],
            "before_v26_normalized":
                before["covered_strict_normalized"],
            "with_v26_additions_raw": after["covered_strict_count"],
            "with_v26_additions_normalized":
                after["covered_strict_normalized"],
            "goal_raw_50pct": 77026},
        "tokens": {
            "note": "not computed in this build (same as v4-v25): "
                    "the Qwen tokenizer file used for v3 counts no "
                    "longer exists on this VM; record counts and "
                    "coverage are the reported metrics"},
        "validation": "verdicts via yangson against the scoped "
                      "library (unmodified) for every IV/SR/TE "
                      "record; SR/TE additionally apply-checked "
                      "with the v4 transparent-path applier; every "
                      "batch independently verified by fresh "
                      "checker code (verify_v26_holdout.py, "
                      "verify_v26_iv.py, verify_v26_srte.py); all "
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
            "RS was also skipped in v26: policy RS profiles need "
            "new declarative predicate design (plan §3)."]}
    (CORPUS / "manifest_v26_addendum.json").write_text(
        json.dumps(addendum, indent=1))
    return report("finalize", {
        "train_additions": len(train_add),
        "dev_additions": len(dev_add),
        "holdout_v26": len(holdout),
        "coverage_before": [before["covered_strict_count"],
                            before["covered_strict_normalized"]],
        "coverage_after": [after["covered_strict_count"],
                           after["covered_strict_normalized"]]})


BATCHES = {"holdout": gen_holdout, "iv_policy": gen_iv,
           "srte_policy": gen_srte}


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
