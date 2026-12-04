#!/usr/bin/env python3
"""Corpus v47 generator — DEPTH tranche 45 (IV + SR/TE, policy
rest-of-tree).

Plan: yang-learn/CORPUS_V47_PLAN.md. Corpus v1–v46 files are
FROZEN: this file never writes to any earlier corpus file. New
artifacts only: corpus/parts_v47/*.jsonl, corpus/instances_v47/,
corpus/holdout_v47.jsonl, corpus/train_v47_additions.jsonl,
corpus/dev_v47_additions.jsonl, corpus/manifest_v47_addendum.json.

Facts ONLY from pyang (wide load, via gen_corpus_v4.wide_facts);
verdicts ONLY from yangson against the scoped library
(scoped-library.json, unmodified — blocker B1 stands: BGP/RIP are
PM-only). Intended labels yangson disagrees with are DROPPED,
never relabeled. Holdout-v47 reservations (plan §2) are fixed in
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
PARTS = CORPUS / "parts_v47"
INST = CORPUS / "instances_v47"
HOLDOUT_FILE = CORPUS / "holdout_v47.jsonl"
ROOT = V4.ROOT
MODEL = V4.MODEL
V4.INST = INST  # validate4 writes instance files under instances_v47

load_jsonl = V4.load_jsonl


def prior_files() -> list[Path]:
    files = [p for p in sorted(CORPUS.glob("*.jsonl"))
             if "_v47_" not in p.name and p.name != "holdout_v47.jsonl"]
    for d in sorted(CORPUS.glob("parts_v*")):
        if d.name != "parts_v47":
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
# Plan §2: train names are the v26 TRAIN names; holdout names are
# NEW HOLDOUT47 names — never in any train record.
CM_CORE, CM_EDGE = "CM-CORE", "CM-EDGE"
PM_CORE, PM_EDGE = "PM-CORE", "PM-EDGE"
CM_HO, PM_HO = "CM-HOLDOUT47", "PM-HOLDOUT47"
HOLDOUT_MARKERS = ("HOLDOUT47",)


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
P_PM = "/native/policy/policy-map"
P_EV = P_PM + "/event"
P_CN = P_EV + "/class-number"
P_AN = P_CN + "/action-number"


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


def _ev_pm(name, ev_entry) -> dict:
    return _pm_state({"name": name, "type": "control",
                      "event": [ev_entry]})


def _cn(ctx) -> int:
    return ctx.get("cn", 10)


def _an_pm(name, an, cn=10) -> dict:
    return _ev_pm(name, {
        "event-type": "session-started",
        "class-number": [{"number": cn, "class": "always",
                          "action-number": [an]}]})


# ------------------------------------------------------------ IV records
_TRANSP_INDEX: dict = {}


def _src_for(path, facts, revs):
    if not _TRANSP_INDEX:
        for full, f in facts.items():
            _TRANSP_INDEX.setdefault(f["transp"], full)
    full = _TRANSP_INDEX.get(path)
    if full is not None:
        return {"modules": V4.src_modules([full], facts, revs)}
    return {"modules": V4.src_modules_any([path], revs)}


def _iv_rec47(rid, cls, label, state, intended, violated, expected_node,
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
                 "instance_file": (f"instances_v47/{inst_subdir}/"
                                   f"{rid}-inst.json"),
                 "path": path},
        "source": _src_for(path, facts, revs),
        "validation": None,
        "_instance": state}


# ------------------------------------------------------------ IV builders
# Each builder takes (value, ctx) and returns a full state.
def _m(match):
    return lambda v, ctx: _cm_state(_cm(ctx["cm"], match=match(v)))


def _nm(nomatch):
    def build(v, ctx):
        e = _cm(ctx["cm"])
        e["no-match"] = nomatch(v)
        return _cm_state(e)
    return build


def _using(an_extra):
    return {"number": 1, "authenticate": {"using": an_extra}}


B_AUTHFAIL = _m(lambda v: {"authorization-failure": [v]})
B_AMP_GT = _m(lambda v: {"authorizing-method-priority":
                         {"greater-than": [v]}})
B_AMP_LT = _m(lambda v: {"authorizing-method-priority":
                         {"less-than": [v]}})
B_CMP_EQ = _m(lambda v: {"current-method-priority": {"equal": [v]}})
B_CMP_GT = _m(lambda v: {"current-method-priority":
                         {"greater-than": [v]}})
B_CMP_LT = _m(lambda v: {"current-method-priority":
                         {"less-than": [v]}})
B_AG_LIST = _m(lambda v: {"access-group": {"index_list": [v]}})
B_AG_IN = _m(lambda v: {"access-group": {"input": {"index": v}}})
B_AG_OUT = _m(lambda v: {"access-group": {"output": {"index": v}}})
B_DMAC = _m(lambda v: {"destination-address": {"mac": [v]}})
B_USER = _m(lambda v: {"identity": {"source": {"user": [v]}}})
B_UGROUP = _m(lambda v: {"identity": {"source": {"user-group": [v]}}})
B_IPDSCP = _m(lambda v: {"ip": {"dscp": [v]}})
B_IPPREC = _m(lambda v: {"ip": {"precedence": [v]}})
B_RTP1 = _m(lambda v: {"ip": {"rtp": [{"port1": v[0],
                                       "port2": v[1]}]}})
B_RTP2 = B_RTP1
B_IPV6 = _m(lambda v: {"ipv6-address-list": [v]})
B_JOTD = _m(lambda v: {"join-time-of-day": [
    {"start-time": v[0], "end-time": v[1]}]})
B_MACLIST = _m(lambda v: {"mac-address-list": [v]})
B_OUI = _m(lambda v: {"oui-list": [v]})
B_MPLS = _m(lambda v: {"mpls": {"experimental": {"topmost": [v]}}})
B_PKTMAX = _m(lambda v: {"packet": {"length": {"max": v}}})
B_PKTMIN = _m(lambda v: {"packet": {"length": {"min": v}}})
B_PAK = _m(lambda v: {"packet-tag": {"packet-tag": [
    {"pak-type": v[0], "pak-value": v[1], "pak-mask": v[2]}]}})
B_PORTTYPE = _m(lambda v: {"port-type-list": [v]})
B_VLANIN = _m(lambda v: {"vlan": {"inner": [v]}})
B_NMSGT = _nm(lambda v: {"sgt-name": [v]})
B_NMSESS = _nm(lambda v: {"session-type-name": [v]})
B_NMEAP = _nm(lambda v: {"eap-type": [v]})


def _b_evtype(v, ctx):
    return _ev_pm(ctx["pm"], {
        "event-type": v,
        "class-number": [{"number": _cn(ctx), "class": "always"}]})


def _b_evmt(v, ctx):
    return _ev_pm(ctx["pm"], {
        "event-type": "session-started", "match-type": v,
        "class-number": [{"number": _cn(ctx), "class": "always"}]})


B_EVTYPE = _b_evtype
B_EVMT = _b_evmt
B_ANNUM = lambda v, ctx: _an_pm(ctx["pm"], {"number": v}, _cn(ctx))  # noqa: E731
B_ANRETRIES = lambda v, ctx: _an_pm(ctx["pm"], _using(  # noqa: E731
    {"method": "dot1x", "retries": v}), _cn(ctx))
B_ANRTIME = lambda v, ctx: _an_pm(ctx["pm"], _using(  # noqa: E731
    {"method": "dot1x", "retry-time": v}), _cn(ctx))
B_ANPRIO = lambda v, ctx: _an_pm(ctx["pm"], _using(  # noqa: E731
    {"method": "dot1x", "priority": v}), _cn(ctx))
B_ANMETHOD = lambda v, ctx: _an_pm(ctx["pm"], _using(  # noqa: E731
    {"method": v}), _cn(ctx))
B_ANRESTART = lambda v, ctx: _an_pm(ctx["pm"], {  # noqa: E731
    "number": 1, "authentication-restart": v}, _cn(ctx))
B_ANSETTIMER = lambda v, ctx: _an_pm(ctx["pm"], {  # noqa: E731
    "number": 1, "set-timer": {"value": v}}, _cn(ctx))
B_ANSETDOM = lambda v, ctx: _an_pm(ctx["pm"], {  # noqa: E731
    "number": 1, "set-domain": v}, _cn(ctx))
B_ANTERM = lambda v, ctx: _an_pm(ctx["pm"], {  # noqa: E731
    "number": 1, "terminate-config": v}, _cn(ctx))


def _comp_cm(state):
    state[ROOT]["policy"][CMQ][0]["description"] = "round-b companion"
    return state


def _comp_pm(state):
    state[ROOT]["policy"][PMQ][0]["description"] = "round-b companion"
    return state


# (cls, builder, transp path, node, noun, type_text,
#  train_bad, train_valid, holdout_bad, holdout_valid, comp)
SPECS = [
    ("policy47_cm_authfail_enum", B_AUTHFAIL,
     P_CM + "/match/authorization-failure", "/authorization-failure[",
     "class-map match/authorization-failure",
     "enumeration {domain-change-failed, linksec-failed, "
     "tunnel-return}",
     ("bogus",), ("linksec-failed", "domain-change-failed"),
     ("not-real",), ("tunnel-return",), _comp_cm),
    ("policy47_cm_amp_gt_range", B_AMP_GT,
     P_CM + "/match/authorizing-method-priority/greater-than",
     "/greater-than[",
     "class-map match/authorizing-method-priority/greater-than",
     "uint8 range 1..254",
     (0, 255), (1, 254, 100), (256,), (42,), _comp_cm),
    ("policy47_cm_amp_lt_range", B_AMP_LT,
     P_CM + "/match/authorizing-method-priority/less-than",
     "/less-than[",
     "class-map match/authorizing-method-priority/less-than",
     "uint8 range 1..254",
     (0, 255), (1, 254, 100), (256,), (42,), _comp_cm),
    ("policy47_cm_cmp_eq_range", B_CMP_EQ,
     P_CM + "/match/current-method-priority/equal", "/equal[",
     "class-map match/current-method-priority/equal",
     "uint8 range 1..254",
     (0, 255), (1, 254, 100), (256,), (42,), _comp_cm),
    ("policy47_cm_cmp_gt_range", B_CMP_GT,
     P_CM + "/match/current-method-priority/greater-than",
     "/greater-than[",
     "class-map match/current-method-priority/greater-than",
     "uint8 range 1..254",
     (0, 255), (1, 254, 100), (256,), (42,), _comp_cm),
    ("policy47_cm_cmp_lt_range", B_CMP_LT,
     P_CM + "/match/current-method-priority/less-than",
     "/less-than[",
     "class-map match/current-method-priority/less-than",
     "uint8 range 1..254",
     (0, 255), (1, 254, 100), (256,), (42,), _comp_cm),
    ("policy47_cm_ag_indexlist_union", B_AG_LIST,
     P_CM + "/match/access-group/index_list", "/index_list/",
     "class-map match/access-group/index_list",
     "union of uint16 range 1..199 and uint16 range 1300..2699",
     (200, 1200), (150, 1500, 1, 2699), (300,), (175,), _comp_cm),
    ("policy47_cm_ag_input_index_range", B_AG_IN,
     P_CM + "/match/access-group/input/index", "/input/index}",
     "class-map match/access-group/input/index",
     "uint32 range 1..2799",
     (0, 2800), (1, 2799, 100), (2801,), (777,), _comp_cm),
    ("policy47_cm_ag_output_index_range", B_AG_OUT,
     P_CM + "/match/access-group/output/index", "/output/index}",
     "class-map match/access-group/output/index",
     "uint32 range 1..2799",
     (0, 2800), (1, 2799, 100), (2801,), (777,), _comp_cm),
    ("policy47_cm_destmac_pattern", B_DMAC,
     P_CM + "/match/destination-address/mac", "/mac[",
     "class-map match/destination-address/mac",
     "yang:mac-address pattern",
     ("not-a-mac", "00:11:22:33:44"),
     ("00:11:22:33:44:55", "aa:bb:cc:dd:ee:ff"),
     ("zz:11:22:33:44:55",), ("00:99:22:33:44:55",), _comp_cm),
    ("policy47_cm_user_length", B_USER,
     P_CM + "/match/identity/source/user", "/user[",
     "class-map match/identity/source/user",
     "string length 1..255",
     ("x" * 256,), ("alice", "bob"),
     ("h" * 256,), ("holdout-user",), _comp_cm),
    ("policy47_cm_usergroup_length", B_UGROUP,
     P_CM + "/match/identity/source/user-group", "/user-group",
     "class-map match/identity/source/user-group",
     "string length 1..255",
     ("y" * 256,), ("admins", "ops"),
     ("h" * 256,), ("holdout-group",), _comp_cm),
    ("policy47_cm_ip_dscp_union", B_IPDSCP,
     P_CM + "/match/ip/dscp", "/dscp/",
     "class-map match/ip/dscp",
     "union of uint8 range 0..63 and the dscp enumeration",
     (64,), (46, 63, 0, "af11"), (65,), (34,), _comp_cm),
    ("policy47_cm_ip_precedence_union", B_IPPREC,
     P_CM + "/match/ip/precedence", "/precedence/",
     "class-map match/ip/precedence",
     "union of uint8 range 0..7 and the precedence enumeration",
     (8,), (0, 7, 5), (9,), (3,), _comp_cm),
    ("policy47_cm_rtp_port1_range", B_RTP1,
     P_CM + "/match/ip/rtp/port1", "/port1}",
     "class-map match/ip/rtp/port1", "uint16 range 2000..65535",
     ((1999, 2000), (70000, 2000)), ((2000, 2001), (65535, 0)),
     ((1500, 3000),), ((3000, 4000),), _comp_cm),
    ("policy47_cm_rtp_port2_range", B_RTP2,
     P_CM + "/match/ip/rtp/port2", "/port2}",
     "class-map match/ip/rtp/port2", "uint16 range 0..16383",
     ((2000, 16384),), ((2000, 16383), (2000, 0)),
     ((3000, 20000),), ((3000, 4000),), _comp_cm),
    ("policy47_cm_ipv6list_pattern", B_IPV6,
     P_CM + "/match/ipv6-address-list", "/ipv6-address-list[",
     "class-map match/ipv6-address-list",
     "inet:ipv6-address pattern",
     ("not-an-ipv6",), ("2001:db8::1", "fe80::1"),
     ("gggg::1",), ("2001:db8::99",), _comp_cm),
    ("policy47_cm_jotd_start_pattern", B_JOTD,
     P_CM + "/match/join-time-of-day/start-time", "/start-time}",
     "class-map match/join-time-of-day/start-time",
     "ios hhmm pattern (HH:MM)",
     (("25:00", "23:59"),), (("12:30", "23:59"), ("00:00", "12:00")),
     (("99:99", "23:59"),), (("06:15", "23:59"),), _comp_cm),
    ("policy47_cm_jotd_end_pattern", B_JOTD,
     P_CM + "/match/join-time-of-day/end-time", "/end-time}",
     "class-map match/join-time-of-day/end-time",
     "ios hhmm pattern (HH:MM)",
     (("12:30", "99:99"),), (("12:30", "23:59"), ("00:00", "12:00")),
     (("12:30", "88:88"),), (("06:15", "22:45"),), _comp_cm),
    ("policy47_cm_maclist_pattern", B_MACLIST,
     P_CM + "/match/mac-address-list", "/mac-address-list[",
     "class-map match/mac-address-list",
     "cisco-mac-address pattern (dotted form)",
     ("not-a-mac",), ("0011.2233.4455", "aabb.ccdd.eeff"),
     ("not-a-mac-address",), ("0099.2233.4455",), _comp_cm),
    ("policy47_cm_oui_pattern", B_OUI,
     P_CM + "/match/oui-list", "/oui-list[",
     "class-map match/oui-list",
     "cisco-mac-address pattern (dotted form)",
     ("not-an-oui",), ("0011.2233.4455", "aabb.ccdd.eeff"),
     ("bad-oui",), ("0099.2233.4455",), _comp_cm),
    ("policy47_cm_mpls_topmost_range", B_MPLS,
     P_CM + "/match/mpls/experimental/topmost", "/topmost[",
     "class-map match/mpls/experimental/topmost",
     "uint8 range 0..7",
     (8,), (0, 7, 5), (9,), (3,), _comp_cm),
    ("policy47_cm_pkt_len_max_range", B_PKTMAX,
     P_CM + "/match/packet/length/max", "/length/max}",
     "class-map match/packet/length/max", "uint16 range 1..2000",
     (0, 2001), (1, 2000, 500), (2002,), (777,), _comp_cm),
    ("policy47_cm_pkt_len_min_range", B_PKTMIN,
     P_CM + "/match/packet/length/min", "/length/min}",
     "class-map match/packet/length/min", "uint16 range 1..2000",
     (0, 2001), (1, 2000, 100), (2002,), (777,), _comp_cm),
    ("policy47_cm_pak_type_range", B_PAK,
     P_CM + "/match/packet-tag/packet-tag/pak-type", "/pak-type",
     "class-map match/packet-tag/pak-type", "uint8 range 1..8",
     ((9, 100, 255), (0, 100, 255)), ((8, 100, 255), (1, 100, 255)),
     ((10, 100, 255),), ((7, 100, 255),), _comp_cm),
    ("policy47_cm_pak_value_range", B_PAK,
     P_CM + "/match/packet-tag/packet-tag/pak-value", "/pak-value",
     "class-map match/packet-tag/pak-value",
     "uint32 range 0..65535",
     ((4, -1, 255), (4, 65536, 255)), ((4, 100, 255), (4, 0, 255)),
     ((4, 70000, 255),), ((4, 777, 255),), _comp_cm),
    ("policy47_cm_pak_mask_range", B_PAK,
     P_CM + "/match/packet-tag/packet-tag/pak-mask", "/pak-mask",
     "class-map match/packet-tag/pak-mask",
     "uint32 range 0..65535",
     ((4, 100, 65536), (4, 100, -1)), ((4, 100, 255), (4, 100, 0)),
     ((4, 100, 70000),), ((4, 100, 777),), _comp_cm),
    ("policy47_cm_porttype_enum", B_PORTTYPE,
     P_CM + "/match/port-type-list", "/port-type-list[",
     "class-map match/port-type-list",
     "enumeration {dot11-port, l2-port, l3-port}",
     ("bogus",), ("l3-port", "l2-port"),
     ("fake-port",), ("dot11-port",), _comp_cm),
    ("policy47_cm_vlan_inner_union", B_VLANIN,
     P_CM + "/match/vlan/inner", "/inner/",
     "class-map match/vlan/inner",
     "union of uint16 range 1..4094 and string",
     (0, 4095), (1, 4094, 100), (4096,), (300,), _comp_cm),
    ("policy47_cm_nm_sgt_range", B_NMSGT,
     P_CM + "/no-match/sgt-name", "/sgt-name[",
     "class-map no-match/sgt-name", "uint16 range 2..65519",
     (1, 65520), (2, 65519, 100), (65521,), (31337,), _comp_cm),
    ("policy47_cm_nm_session_enum", B_NMSESS,
     P_CM + "/no-match/session-type-name", "/session-type-name[",
     "class-map no-match/session-type-name",
     "enumeration {wired, wireless}",
     ("satellite",), ("wired", "wireless"),
     ("5g",), ("wireless",), _comp_cm),
    ("policy47_cm_nm_eap_enum", B_NMEAP,
     P_CM + "/no-match/eap-type", "/eap-type[",
     "class-map no-match/eap-type",
     "enumeration {fast, gtc, leap, md5, mschapv2, peap, tls}",
     ("bogus",), ("peap", "tls"),
     ("eap-fast",), ("leap",), _comp_cm),
    ("policy47_pm_event_type_enum", B_EVTYPE,
     P_EV + "/event-type", "/event-type}",
     "policy-map event/event-type",
     "enumeration {aaa-available, absolute-timeout, agent-found, "
     "authentication-failure, authentication-success, "
     "authorization-failure, authorization-success, identity-update, "
     "inactivity-timeout, remote-authentication-failure, "
     "remote-authentication-success, session-disconnected, "
     "session-started, tag-added, tag-removed, template-activated, "
     "template-activation-failed, template-deactivated, "
     "template-deactivation-failed, timer-expiry, violation, "
     "remote-update}",
     ("bogus-event",), ("session-started", "violation"),
     ("fake-event",), ("timer-expiry",), _comp_pm),
    ("policy47_pm_event_matchtype_enum", B_EVMT,
     P_EV + "/match-type", "/match-type}",
     "policy-map event/match-type",
     "enumeration {match-all, match-first}",
     ("bogus",), ("match-all", "match-first"),
     ("match-none",), ("match-first",), _comp_pm),
    ("policy47_pm_an_number_range", B_ANNUM,
     P_AN + "/number", "/number}",
     "policy-map event action-number/number",
     "uint8 range 1..254",
     (0, 255), (1, 254, 100), (256,), (42,), _comp_pm),
    ("policy47_pm_an_retries_range", B_ANRETRIES,
     P_AN + "/authenticate/using/retries", "/retries}",
     "policy-map event action-number/authenticate/retries",
     "uint8 range 1..5",
     (0, 6), (1, 5, 3), (7,), (2,), _comp_pm),
    ("policy47_pm_an_retrytime_range", B_ANRTIME,
     P_AN + "/authenticate/using/retry-time", "/retry-time}",
     "policy-map event action-number/authenticate/retry-time",
     "uint16 range 0..65535",
     (-1, 65536), (0, 65535, 100), (70000,), (777,), _comp_pm),
    ("policy47_pm_an_priority_range", B_ANPRIO,
     P_AN + "/authenticate/using/priority", "/priority}",
     "policy-map event action-number/authenticate/priority",
     "uint8 range 1..254",
     (0, 255), (1, 254, 100), (256,), (42,), _comp_pm),
    ("policy47_pm_an_method_enum", B_ANMETHOD,
     P_AN + "/authenticate/using/method", "/method}",
     "policy-map event action-number/authenticate/method",
     "enumeration {dot1x, mab, webauth}",
     ("bogus",), ("dot1x", "mab"),
     ("fake",), ("webauth",), _comp_pm),
    ("policy47_pm_an_restart_range", B_ANRESTART,
     P_AN + "/authentication-restart", "/authentication-restart}",
     "policy-map event action-number/authentication-restart",
     "uint16 range 1..65535",
     (0, 65536), (1, 65535, 100), (70000,), (777,), _comp_pm),
    ("policy47_pm_an_settimer_range", B_ANSETTIMER,
     P_AN + "/set-timer/value", "/value}",
     "policy-map event action-number/set-timer/value",
     "uint16 range 0..65535",
     (-1, 65536), (0, 65535, 100), (70000,), (777,), _comp_pm),
    ("policy47_pm_an_setdomain_enum", B_ANSETDOM,
     P_AN + "/set-domain", "/set-domain}",
     "policy-map event action-number/set-domain",
     "enumeration {data, voice, switch}",
     ("bogus",), ("data", "voice"),
     ("fake",), ("switch",), _comp_pm),
    ("policy47_pm_an_termcfg_enum", B_ANTERM,
     P_AN + "/terminate-config", "/terminate-config}",
     "policy-map event action-number/terminate-config",
     "enumeration {dot1x, mab, webauth}",
     ("bogus",), ("dot1x", "mab"),
     ("fake",), ("webauth",), _comp_pm),
]
SPEC_BY_CLS = {s[0]: s for s in SPECS}
TRAIN_CTX = {"cm": CM_CORE, "pm": PM_CORE}
HOLDOUT_CTX = {"cm": CM_HO, "pm": PM_HO}


def _fmt(v) -> str:
    if isinstance(v, tuple):
        return "(" + ", ".join(str(x) for x in v) + ")"
    return str(v)


def _range_cases(spec, bad_values, valid_values, ctx, companion=None):
    cls, build, path, node, noun, ttext = spec[:6]
    comp = spec[10]
    cases = []
    for bad in bad_values:
        state = build(bad, ctx)
        if companion:
            state = comp(state)
        cases.append((cls, f"policy with {noun} {_fmt(bad)}", state,
                      "invalid",
                      f"policy {noun} is {ttext}; {_fmt(bad)} is "
                      f"outside the constraint", node, path))
    for good in valid_values:
        cases.append((cls, f"policy with {noun} {_fmt(good)}",
                      build(good, ctx), "valid", None, node, path))
    return cases


def _policy_iv_cases_train():
    cases = []
    for spec in SPECS:
        bad, valid = spec[6], spec[7]
        cases += _range_cases(spec, bad, valid[:2], TRAIN_CTX)
        cases += _range_cases(spec, bad, valid[2:], TRAIN_CTX,
                              companion=True)
    return cases


def _policy_iv_cases_holdout():
    cases = []
    for spec in SPECS:
        cases += _range_cases(spec, spec[8], spec[9], HOLDOUT_CTX)
    return cases


# ---------------------------------------------------------------- SR/TE
def _srte_pair47(sr_id, te_id, template, variant, sentence, before,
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
                 "before_file": (f"instances_v47/{inst_subdir}/"
                                 f"{sr_id}-before.json"),
                 "after_file": (f"instances_v47/{inst_subdir}/"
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
                 "before_file": (f"instances_v47/{inst_subdir}/"
                                 f"{te_id}-before.json"),
                 "after_file": (f"instances_v47/{inst_subdir}/"
                                f"{te_id}-after.json")},
        "source": src, "validation": None,
        "_before": before, "_after": after}
    return sr, te


# SR/TE scenario pools: (cls, [values]) — variant i uses pool[i]
# (old / added / removed) and pool[i+1] (new) for set scenarios.
# Leaf-list classes carry [v] in states/edits; scalar classes v.
LISTY = {
    "policy47_cm_authfail_enum", "policy47_cm_amp_gt_range",
    "policy47_cm_amp_lt_range", "policy47_cm_cmp_eq_range",
    "policy47_cm_cmp_gt_range", "policy47_cm_cmp_lt_range",
    "policy47_cm_ag_indexlist_union", "policy47_cm_destmac_pattern",
    "policy47_cm_ip_dscp_union", "policy47_cm_ip_precedence_union",
    "policy47_cm_ipv6list_pattern", "policy47_cm_maclist_pattern",
    "policy47_cm_oui_pattern", "policy47_cm_mpls_topmost_range",
    "policy47_cm_porttype_enum", "policy47_cm_vlan_inner_union",
    "policy47_cm_nm_sgt_range", "policy47_cm_nm_session_enum",
    "policy47_cm_nm_eap_enum", "policy47_cm_user_length",
    "policy47_cm_usergroup_length",
}
SET_POOLS = [
    ("policy47_cm_authfail_enum",
     ["linksec-failed", "domain-change-failed", "tunnel-return",
      "linksec-failed", "domain-change-failed"]),
    ("policy47_cm_amp_gt_range", [100, 200, 1, 254, 42]),
    ("policy47_cm_cmp_eq_range", [100, 200, 1, 254, 42]),
    ("policy47_cm_destmac_pattern",
     ["00:11:22:33:44:55", "aa:bb:cc:dd:ee:ff",
      "11:22:33:44:55:66", "22:33:44:55:66:77",
      "00:11:22:33:44:55"]),
    ("policy47_cm_ip_dscp_union", [46, 34, 0, 63, 10]),
    ("policy47_cm_maclist_pattern",
     ["0011.2233.4455", "aabb.ccdd.eeff", "1122.3344.5566",
      "2233.4455.6677", "0011.2233.4455"]),
    ("policy47_cm_mpls_topmost_range", [5, 3, 0, 7, 1]),
    ("policy47_cm_pkt_len_max_range", [500, 1000, 1, 2000, 250]),
    ("policy47_cm_pkt_len_min_range", [100, 500, 1, 2000, 50]),
    ("policy47_cm_porttype_enum",
     ["l3-port", "l2-port", "dot11-port", "l3-port", "l2-port"]),
    ("policy47_cm_vlan_inner_union", [100, 200, 1, 4094, 300]),
    ("policy47_cm_nm_sgt_range", [100, 1000, 2, 65519, 500]),
    ("policy47_cm_ag_input_index_range", [100, 200, 1, 2799, 777]),
    ("policy47_pm_event_matchtype_enum",
     ["match-all", "match-first", "match-all", "match-first",
      "match-all"]),
    ("policy47_pm_an_retries_range", [3, 2, 1, 5, 4]),
    ("policy47_pm_an_settimer_range", [100, 200, 0, 65535, 300]),
]
ADD_POOLS = [
    ("policy47_cm_amp_lt_range", [100, 200, 1, 254, 42]),
    ("policy47_cm_ipv6list_pattern",
     ["2001:db8::1", "fe80::1", "2001:db8::2", "fe80::2",
      "2001:db8::3"]),
    ("policy47_cm_oui_pattern",
     ["0011.2233.4455", "aabb.ccdd.eeff", "1122.3344.5566",
      "2233.4455.6677", "0011.2233.4455"]),
    ("policy47_cm_pkt_len_max_range", [600, 1100, 2, 1999, 350]),
    ("policy47_cm_nm_eap_enum",
     ["peap", "tls", "leap", "md5", "fast"]),
    ("policy47_pm_event_matchtype_enum",
     ["match-first", "match-all", "match-first", "match-all",
      "match-first"]),
]
UNSET_POOLS = [
    ("policy47_cm_cmp_lt_range", [100, 200, 1, 254, 42]),
    ("policy47_cm_pkt_len_min_range", [150, 550, 2, 1999, 60]),
    ("policy47_cm_vlan_inner_union", [150, 250, 2, 4000, 350]),
    ("policy47_pm_event_matchtype_enum",
     ["match-first", "match-all", "match-first", "match-all",
      "match-first"]),
]

HO_SET = [
    ("policy47_cm_authfail_enum", "tunnel-return", "linksec-failed"),
    ("policy47_cm_mpls_topmost_range", 3, 6),
    ("policy47_cm_pkt_len_max_range", 777, 888),
    ("policy47_cm_maclist_pattern", "0099.2233.4455",
     "0011.2233.4455"),
    ("policy47_pm_event_matchtype_enum", "match-first", "match-all"),
    ("policy47_pm_an_retries_range", 2, 4),
]
HO_ADD = [
    ("policy47_cm_amp_lt_range", 42),
    ("policy47_cm_porttype_enum", "dot11-port"),
    ("policy47_cm_ip_dscp_union", 34),
    ("policy47_cm_pkt_len_max_range", 999),
]
HO_UNSET = [
    ("policy47_cm_cmp_lt_range", 42),
    ("policy47_cm_vlan_inner_union", 300),
    ("policy47_cm_destmac_pattern", "00:99:22:33:44:55"),
    ("policy47_pm_event_matchtype_enum", "match-first"),
]


def _unset_after(cls, ctx):
    """After-state for an unset: the leaf is gone but its parent
    containers remain (possibly empty) — the v45 _nest precedent."""
    if cls == "policy47_cm_cmp_lt_range":
        return _cm_state(_cm(ctx["cm"], match={
            "current-method-priority": {}}))
    if cls == "policy47_cm_pkt_len_min_range":
        return _cm_state(_cm(ctx["cm"], match={
            "packet": {"length": {}}}))
    if cls == "policy47_cm_vlan_inner_union":
        return _cm_state(_cm(ctx["cm"], match={"vlan": {}}))
    if cls == "policy47_cm_destmac_pattern":
        return _cm_state(_cm(ctx["cm"], match={
            "destination-address": {}}))
    if cls == "policy47_pm_event_matchtype_enum":
        return _ev_pm(ctx["pm"], {
            "event-type": "session-started",
            "class-number": [{"number": _cn(ctx),
                              "class": "always"}]})
    raise ValueError(cls)

VARIANT_CTXS = [
    {"cm": CM_CORE, "pm": PM_CORE},
    {"cm": CM_EDGE, "pm": PM_EDGE},
    {"cm": CM_CORE, "pm": PM_CORE, "cn": 20},
    {"cm": CM_EDGE, "pm": PM_EDGE, "cn": 30},
]


def _wrap(cls, v):
    return [v] if cls in LISTY else v


def _scenarios_for(ctx, idx_pairs, add_vals, unset_vals, variant):
    out = []
    for cls, old, new in idx_pairs:
        spec = SPEC_BY_CLS[cls]
        build, path, noun = spec[1], spec[2], spec[4]
        before = build(old, ctx)
        after = build(new, ctx)
        if path.startswith(P_PM):
            keys = {P_PM: {"name": ctx["pm"]}}
            if "/class-number/" in path:
                keys[P_EV] = {"event-type": "session-started"}
                keys[P_CN] = {"number": _cn(ctx)}
                keys[P_AN] = {"number": 1}
                target_list, target_key = P_AN, {"number": 1}
            else:
                keys[P_EV] = {"event-type": "session-started"}
                target_list, target_key = P_EV, \
                    {"event-type": "session-started"}
        else:
            keys = {P_CM: {"name": ctx["cm"]}}
            target_list, target_key = P_CM, {"name": ctx["cm"]}
        out.append((f"pol47_set_{cls.split('_', 2)[2]}", variant,
                    f"Set the {noun} from {_fmt(old)} to "
                    f"{_fmt(new)}. Change nothing else.",
                    before, after,
                    [V4._edit(path, "set", target_list, target_key,
                              keys, old=_wrap(cls, old),
                              new=_wrap(cls, new))], path))
    for cls, new in add_vals:
        spec = SPEC_BY_CLS[cls]
        build, path, noun = spec[1], spec[2], spec[4]
        if path.startswith(P_PM):
            before = _ev_pm(ctx["pm"], {
                "event-type": "session-started",
                "class-number": [{"number": _cn(ctx),
                                  "class": "always"}]})
            keys = {P_PM: {"name": ctx["pm"]},
                    P_EV: {"event-type": "session-started"}}
            target_list, target_key = P_EV, \
                {"event-type": "session-started"}
        else:
            before = _cm_state(_cm(ctx["cm"]))
            keys = {P_CM: {"name": ctx["cm"]}}
            target_list, target_key = P_CM, {"name": ctx["cm"]}
        after = build(new, ctx)
        out.append((f"pol47_add_{cls.split('_', 2)[2]}", variant,
                    f"Configure the {noun} to {_fmt(new)}. "
                    f"Change nothing else.",
                    before, after,
                    [V4._edit(path, "set", target_list, target_key,
                              keys, new=_wrap(cls, new))], path))
    for cls, old in unset_vals:
        spec = SPEC_BY_CLS[cls]
        build, path, noun = spec[1], spec[2], spec[4]
        before = build(old, ctx)
        after = _unset_after(cls, ctx)
        if path.startswith(P_PM):
            keys = {P_PM: {"name": ctx["pm"]},
                    P_EV: {"event-type": "session-started"}}
            target_list, target_key = P_EV, \
                {"event-type": "session-started"}
        else:
            keys = {P_CM: {"name": ctx["cm"]}}
            target_list, target_key = P_CM, {"name": ctx["cm"]}
        out.append((f"pol47_unset_{cls.split('_', 2)[2]}", variant,
                    f"Remove the {noun} setting (currently "
                    f"{_fmt(old)}) so it returns to its default. "
                    f"Change nothing else.",
                    before, after,
                    [V4._edit(path, "unset", target_list, target_key,
                              keys, old=_wrap(cls, old))], path))
    return out


def _train_scenarios():
    out = []
    for v in range(4):
        pairs = [(cls, pool[v], pool[v + 1])
                 for cls, pool in SET_POOLS]
        adds = [(cls, pool[v]) for cls, pool in ADD_POOLS]
        unsets = [(cls, pool[v]) for cls, pool in UNSET_POOLS]
        out += _scenarios_for(VARIANT_CTXS[v], pairs, adds, unsets, v)
    return out


def _holdout_scenarios():
    return _scenarios_for(HOLDOUT_CTX, HO_SET, HO_ADD, HO_UNSET, 0)


# ------------------------------------------------------------ batches
def gen_iv(force: bool = False) -> dict:
    if not batch_guard("iv_policy_rest", force):
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    records = []
    for cls, label, state, intended, violated, node, path in \
            _policy_iv_cases_train():
        rid = f"V47-IV-{len(records) + 1:04d}"
        records.append(_iv_rec47(
            rid, cls, label, state, intended, violated, node, path,
            facts, revs, f"iv47:{cls}", "iv47",
            "template_instance_v47"))
    kept, drops = V4.validate4(records, "iv47")
    kept, n_dedup = dedupe(kept, all_prompts(
        exclude=PARTS / "iv_policy_rest.jsonl"))
    assert_train_clean(kept, "iv_policy_rest")
    assign_splits(kept, quota=16)
    write_part("iv_policy_rest", kept)
    return report("iv_policy_rest", {
        "generated": len(records), "yangson_drops": drops,
        "deduped": n_dedup, "final": len(kept),
        "verdicts": dict(Counter(
            r["fact"]["intended_verdict"] for r in kept)),
        "splits": dict(Counter(r["split"] for r in kept))})


def gen_srte(force: bool = False) -> dict:
    if not batch_guard("srte_policy_rest", force):
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    records = []
    for template, variant, sentence, before, after, edits, edited in \
            _train_scenarios():
        sr, te = _srte_pair47(
            f"V47-SR-{len(records) + 1:04d}",
            f"V47-TE-{len(records) + 2:04d}",
            template, variant, sentence, before, after, edits,
            edited, facts, revs, "srte47",
            "template_instance_v47", "scen47")
        records += [sr, te]
    kept, drops = V4.validate4(records, "srte47",
                               applier=V4.apply_edit)
    kept, n_dedup = dedupe(kept, all_prompts(
        exclude=PARTS / "srte_policy_rest.jsonl"))
    assert_train_clean(kept, "srte_policy_rest")
    assign_splits(kept, quota=10)
    write_part("srte_policy_rest", kept)
    return report("srte_policy_rest", {
        "generated": len(records), "yangson_drops": drops,
        "deduped": n_dedup, "final": len(kept),
        "families": dict(Counter(r["family"] for r in kept)),
        "splits": dict(Counter(r["split"] for r in kept))})


# ------------------------------------------------------------ holdout-v47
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
        rid = f"V47-HIV-{len(iv_recs) + 1:03d}"
        r = _iv_rec47(rid, cls, label, state, intended, violated,
                      node, path, facts, revs, f"hiv47:{cls}",
                      "iv47_holdout", "template_instance_v47_holdout")
        r["split"] = "held_out_v47"
        iv_recs.append(r)
    iv_kept, iv_drops = V4.validate4(iv_recs, "iv47_holdout")

    srte_recs = []
    for template, variant, sentence, before, after, edits, edited in \
            _holdout_scenarios():
        sr, te = _srte_pair47(
            f"V47-HSR-{len(srte_recs) + 1:03d}",
            f"V47-HTE-{len(srte_recs) + 2:03d}",
            template, variant, sentence, before, after, edits,
            edited, facts, revs, "srte47_holdout",
            "template_instance_v47_holdout", "hscen47")
        for r in (sr, te):
            r["split"] = "held_out_v47"
        srte_recs += [sr, te]
    srte_kept, srte_drops = V4.validate4(
        srte_recs, "srte47_holdout", applier=V4.apply_edit)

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
PART_NAMES = ("iv_policy_rest", "srte_policy_rest")


def gen_finalize() -> dict:
    import subprocess
    parts = {}
    for name in PART_NAMES:
        p = PARTS / f"{name}.jsonl"
        if not p.exists():
            raise SystemExit(f"missing part file {p}")
        parts[name] = load_jsonl(p)
    all_v47 = [r for name in PART_NAMES for r in parts[name]]
    ids = [r["id"] for r in all_v47]
    if len(ids) != len(set(ids)):
        raise SystemExit("duplicate record ids across v47 parts")
    train_add = sorted((r for r in all_v47 if r["split"] == "train"),
                       key=lambda r: r["id"])
    dev_add = sorted((r for r in all_v47 if r["split"] == "dev"),
                     key=lambda r: r["id"])
    for fname, recs in (("train_v47_additions.jsonl", train_add),
                        ("dev_v47_additions.jsonl", dev_add)):
        (CORPUS / fname).write_text(
            "".join(json.dumps(r) + "\n" for r in recs))
    holdout = load_jsonl(HOLDOUT_FILE)

    def coverage(files, out_name):
        cov_out = Path(f"/tmp/v47cov/{out_name}")
        cov_out.parent.mkdir(parents=True, exist_ok=True)
        cmd = [sys.executable, str(HERE / "v3_coverage.py"),
               "--cache", str(V4.COV_CACHE),
               "--files"] + [str(f) for f in files] + \
              ["--out", str(cov_out)]
        subprocess.run(cmd, check=True, capture_output=True,
                       text=True)
        return json.loads(cov_out.read_text())

    base_files = [CORPUS / "train_v3_combined.jsonl"]
    for n in range(4, 47):
        base_files += [CORPUS / f"train_v{n}_additions.jsonl",
                       CORPUS / f"dev_v{n}_additions.jsonl"]
    before = coverage(base_files, "before47.json")
    after = coverage(base_files + [CORPUS / "train_v47_additions.jsonl",
                                   CORPUS / "dev_v47_additions.jsonl"],
                     "after47.json")
    addendum = {
        "corpus": "v47 additions (tranche 45, DEPTH, IV + SR/TE, "
                  "policy rest-of-tree only; train/dev only; "
                  "benchmark v1, corpora v1-v46 and holdouts "
                  "v3-v46 frozen, untouched; no new combined file "
                  "— the v3 combined train remains the checkpoint)",
        "generator": "gen_corpus_v47.py",
        "plan": "yang-learn/CORPUS_V47_PLAN.md",
        "build_log": "yang-learn/corpus/BUILD_V47_LOG.md",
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
        "held_out_v47": {
            "total": len(holdout),
            "by_family": dict(Counter(
                r["family"] for r in holdout)),
            "file": "holdout_v47.jsonl",
            "overlap": "zero prompts shared with any v1-v47 "
                       "train/dev file, holdout-v3..v46 or "
                       "benchmark v1 (gated in-generator; "
                       "independently verified by "
                       "verify_v47_holdout.py)"},
        "coverage_strict": {
            "rule": "v3_coverage.py direct-evidence accounting",
            "denominator_raw": 154052,
            "denominator_normalized": 68248,
            "before_v47_raw": before["covered_strict_count"],
            "before_v47_normalized":
                before["covered_strict_normalized"],
            "with_v47_additions_raw": after["covered_strict_count"],
            "with_v47_additions_normalized":
                after["covered_strict_normalized"],
            "goal_raw_50pct": 77026},
        "tokens": {
            "note": "not computed in this build (same as v4-v46): "
                    "the Qwen tokenizer file used for v3 counts no "
                    "longer exists on this VM; record counts and "
                    "coverage are the reported metrics"},
        "validation": "verdicts via yangson against the scoped "
                      "library (unmodified) for every IV/SR/TE "
                      "record; SR/TE additionally apply-checked "
                      "with the v4 transparent-path applier; every "
                      "batch independently verified by fresh "
                      "checker code (verify_v47_holdout.py, "
                      "verify_v47_iv.py, verify_v47_srte.py); all "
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
            "RS was also skipped in v47: policy rest-of-tree RS "
            "profiles are deferred to v48 (plan §5)."]}
    (CORPUS / "manifest_v47_addendum.json").write_text(
        json.dumps(addendum, indent=1))
    return report("finalize", {
        "train_additions": len(train_add),
        "dev_additions": len(dev_add),
        "holdout_v47": len(holdout),
        "coverage_before": [before["covered_strict_count"],
                            before["covered_strict_normalized"]],
        "coverage_after": [after["covered_strict_count"],
                           after["covered_strict_normalized"]]})


BATCHES = {"holdout": gen_holdout, "iv_policy_rest": gen_iv,
           "srte_policy_rest": gen_srte}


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
