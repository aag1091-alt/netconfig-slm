#!/usr/bin/env python3
"""Corpus v28 generator — DEPTH tranche 26 (IV + SR/TE, crypto).

Plan: yang-learn/CORPUS_V28_PLAN.md. Corpus v1–v27 files are FROZEN:
this file never writes to any earlier corpus file. New artifacts
only: corpus/parts_v28/*.jsonl, corpus/instances_v28/,
corpus/holdout_v28.jsonl, corpus/train_v28_additions.jsonl,
corpus/dev_v28_additions.jsonl, corpus/manifest_v28_addendum.json.

Facts ONLY from pyang (wide load, via gen_corpus_v4.wide_facts);
verdicts ONLY from yangson against the scoped library
(scoped-library.json, unmodified — blocker B1 stands: BGP/RIP are
PM-only). Intended labels yangson disagrees with are DROPPED, never
relabeled. Holdout-v28 reservations (plan §2) are fixed in this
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
PARTS = CORPUS / "parts_v28"
INST = CORPUS / "instances_v28"
HOLDOUT_FILE = CORPUS / "holdout_v28.jsonl"
ROOT = V4.ROOT
MODEL = V4.MODEL
V4.INST = INST  # validate4 writes instance files under instances_v28

load_jsonl = V4.load_jsonl


def prior_files() -> list[Path]:
    files = [p for p in sorted(CORPUS.glob("*.jsonl"))
             if "_v28_" not in p.name and p.name != "holdout_v28.jsonl"]
    for d in sorted(CORPUS.glob("parts_v*")):
        if d.name != "parts_v28":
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
POL_CORE, POL_EDGE = "POL-CORE", "POL-EDGE"
TRAIN_NAMES = (POL_CORE, POL_EDGE)
POL_HO, POL_HO_KEEP = "POL-HOLDOUT", "POL-HOLDOUT-KEEP"
HOLDOUT_MARKERS = ("HOLDOUT",)


def assert_train_clean(records, where: str) -> None:
    for r in records:
        blob = r["prompt"] + r["completion"]
        for marker in HOLDOUT_MARKERS:
            if marker in blob:
                raise SystemExit(
                    f"{where}: record {r['id']} uses holdout "
                    f"marker {marker}")


# ------------------------------------------------------------ crypto states
CQ_CALL = "Cisco-IOS-XE-crypto:call"
CQ_IKE = "Cisco-IOS-XE-crypto:ikev2"

P_CALL = "/native/crypto/call"
P_LIM = P_CALL + "/admission/limit"
P_IKE_SA = P_LIM + "/ike/sa"
P_IKE_INNEG = P_LIM + "/ike/in-negotiation-sa"
P_IPSEC_SA = P_LIM + "/ipsec/sa"
P_ALL_INNEG = P_LIM + "/all/in-negotiation-sa"
P_IKE = "/native/crypto/ikev2"
P_CL = P_IKE + "/cluster-options"
P_HOLDTIME = P_CL + "/holdtime"
P_CLPORT = P_CL + "/port"
P_M_OL = P_CL + "/master/overload-limit"
P_M_WC = P_CL + "/master/weight/crypto-load"
P_M_WS = P_CL + "/master/weight/system-load"
P_P_OL = P_CL + "/primary/overload-limit"
P_P_WC = P_CL + "/primary/weight/crypto-load"
P_P_WS = P_CL + "/primary/weight/system-load"
P_S_HELLO = P_CL + "/secondary/hello"
P_S_UPDATE = P_CL + "/secondary/update"
P_S_PRIO = P_CL + "/secondary/priority"
P_S_MAXSESS = P_CL + "/secondary/max-session"
P_S_LOADNORM = P_CL + "/secondary/load-normalization"
P_SL_HELLO = P_CL + "/slave/hello"
P_SL_UPDATE = P_CL + "/slave/update"
P_SL_PRIO = P_CL + "/slave/priority"
P_SL_MAXSESS = P_CL + "/slave/max-session"
P_COOKIE = P_IKE + "/cookie-challenge"
P_DPDC = P_IKE + "/dpd-container"
P_DPD = P_DPDC + "/dpd"
P_DPDQ = P_DPDC + "/dpd-query"
P_RETRY = P_DPDC + "/retry-interval"
P_FRAG = P_IKE + "/fragmentation"
P_FRAGMTU = P_FRAG + "/mtu"
P_NAT = P_IKE + "/nat"
P_NATKEEP = P_NAT + "/keepalive"
P_REDIR_GW = P_IKE + "/redirect/gateway"
P_REDIR_MAX = P_IKE + "/redirect/client/max-redirects"
P_DIAGERR = P_IKE + "/diagnose/error"
P_AUTH = P_IKE + "/authorization"
P_POLICY = P_AUTH + "/policy"
P_POLNAME = P_POLICY + "/policy-name"
P_SESS = P_POLICY + "/session-lifetime"
P_DHCP_TO = P_POLICY + "/dhcp/timeout"
P_V6PREFIX = P_POLICY + "/ipv6/prefix"
P_CFGVER = P_POLICY + "/configuration/version"
P_CFGURL = P_POLICY + "/configuration/url"
P_FLOWLIMIT = P_POLICY + "/ipsec/flow-limit"
P_MOBPORT = P_POLICY + "/mobileopt-serv/port-number"
P_RDIST = P_POLICY + "/route/accept/any-option/distance"
P_DNSP = P_POLICY + "/dns/primary"
P_DNSS = P_POLICY + "/dns/secondary"
P_WINSP = P_POLICY + "/wins/primary"
P_NETMASK = P_POLICY + "/netmask"
P_V6DNSP = P_POLICY + "/ipv6/dns/primary"
P_V6DNSS = P_POLICY + "/ipv6/dns/secondary"
P_WINSS = P_POLICY + "/wins/secondary"


def _pretty(state) -> str:
    return json.dumps(state, indent=1)


def _call_state(limit) -> dict:
    return {ROOT: {"crypto": {CQ_CALL: {
        "admission": {"limit": limit}}}}}


def _ike_state(inner) -> dict:
    return {ROOT: {"crypto": {CQ_IKE: inner}}}


def _cl_state(inner) -> dict:
    return _ike_state({"cluster-options": inner})


def _pol_state(entries) -> dict:
    return _ike_state({"authorization": {"policy": entries}})


def _pol1(entry) -> dict:
    return _pol_state([entry])


# ------------------------------------------------------------ IV records
def _src_for(path, facts, revs):
    if path in facts:
        return {"modules": V4.src_modules([path], facts, revs)}
    return {"modules": V4.src_modules_any([path], revs)}


def _iv_rec28(rid, cls, label, state, intended, violated, expected_node,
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
                 "instance_file": (f"instances_v28/{inst_subdir}/"
                                   f"{rid}-inst.json"),
                 "path": path},
        "source": _src_for(path, facts, revs),
        "validation": None,
        "_instance": state}


# Range classes probed GO in plan §1. Builders take (value, ctx) and
# return a full state; ctx carries the domain's policy name.
# (cls, builder, path, node, noun, type_text,
#  train_bad, train_valid, holdout_bad, holdout_valid, comp)
def _b_ike_sa(v, ctx):
    return _call_state({"ike": {"sa": v}})


def _b_ike_inneg(v, ctx):
    return _call_state({"ike": {"in-negotiation-sa": v}})


def _b_ipsec_sa(v, ctx):
    return _call_state({"ipsec": {"sa": v}})


def _b_all_inneg(v, ctx):
    return _call_state({"all": {"in-negotiation-sa": v}})


def _b_holdtime(v, ctx):
    return _cl_state({"holdtime": v})


def _b_clport(v, ctx):
    return _cl_state({"port": v})


def _b_m_ol(v, ctx):
    return _cl_state({"master": {"overload-limit": v}})


def _b_m_wc(v, ctx):
    return _cl_state({"master": {"weight": {"crypto-load": v}}})


def _b_m_ws(v, ctx):
    return _cl_state({"master": {"weight": {"system-load": v}}})


def _b_p_ol(v, ctx):
    return _cl_state({"primary": {"overload-limit": v}})


def _b_p_wc(v, ctx):
    return _cl_state({"primary": {"weight": {"crypto-load": v}}})


def _b_p_ws(v, ctx):
    return _cl_state({"primary": {"weight": {"system-load": v}}})


def _b_s_hello(v, ctx):
    return _cl_state({"secondary": {"hello": v}})


def _b_s_update(v, ctx):
    return _cl_state({"secondary": {"update": v}})


def _b_s_prio(v, ctx):
    return _cl_state({"secondary": {"priority": v}})


def _b_s_maxsess(v, ctx):
    return _cl_state({"secondary": {"max-session": v}})


def _b_s_loadnorm(v, ctx):
    return _cl_state({"secondary": {"load-normalization": v}})


def _b_sl_hello(v, ctx):
    return _cl_state({"slave": {"hello": v}})


def _b_sl_update(v, ctx):
    return _cl_state({"slave": {"update": v}})


def _b_sl_prio(v, ctx):
    return _cl_state({"slave": {"priority": v}})


def _b_sl_maxsess(v, ctx):
    return _cl_state({"slave": {"max-session": v}})


def _b_cookie(v, ctx):
    return _ike_state({"cookie-challenge": v})


def _b_dpd(v, ctx):
    return _ike_state({"dpd-container": {"dpd": v}})


def _b_retry(v, ctx):
    return _ike_state({"dpd-container": {"retry-interval": v}})


def _b_fragmtu(v, ctx):
    return _ike_state({"fragmentation": {"mtu": v}})


def _b_natkeep(v, ctx):
    return _ike_state({"nat": {"keepalive": v}})


def _b_redirmax(v, ctx):
    return _ike_state({"redirect": {"client": {"max-redirects": v}}})


def _b_diagerr(v, ctx):
    return _ike_state({"diagnose": {"error": v}})


def _b_sess(v, ctx):
    return _pol1({"policy-name": ctx["pol"], "session-lifetime": v})


def _b_dhcp_to(v, ctx):
    return _pol1({"policy-name": ctx["pol"], "dhcp": {"timeout": v}})


def _b_v6prefix(v, ctx):
    return _pol1({"policy-name": ctx["pol"], "ipv6": {"prefix": v}})


def _b_cfgver(v, ctx):
    return _pol1({"policy-name": ctx["pol"],
                  "configuration": {"version": v}})


def _b_flowlimit(v, ctx):
    return _pol1({"policy-name": ctx["pol"],
                  "ipsec": {"flow-limit": v}})


def _b_mobport(v, ctx):
    return _pol1({"policy-name": ctx["pol"],
                  "mobileopt-serv": {"port-number": v}})


def _b_rdist(v, ctx):
    return _pol1({"policy-name": ctx["pol"], "route": {
        "accept": {"any-option": {"distance": v}}}})


def _comp_call_ipsec(state):
    lim = state[ROOT]["crypto"][CQ_CALL]["admission"]["limit"]
    lim.setdefault("ipsec", {})["sa"] = 777
    return state


def _comp_call_ike(state):
    lim = state[ROOT]["crypto"][CQ_CALL]["admission"]["limit"]
    lim.setdefault("ike", {})["sa"] = 777
    return state


def _comp_cookie7(state):
    state[ROOT]["crypto"][CQ_IKE]["cookie-challenge"] = 7
    return state


def _comp_frag(state):
    state[ROOT]["crypto"][CQ_IKE]["fragmentation"] = {"mtu": 576}
    return state


def _comp_banner(state):
    entry = state[ROOT]["crypto"][CQ_IKE]["authorization"]["policy"][0]
    entry["banner"] = "round-b companion"
    return state


RANGE_SPECS = [
    ("crypto_call_ike_sa_range", _b_ike_sa, P_IKE_SA, "/sa}",
     "call admission limit ike sa", "uint32 range 0..99999",
     (-1, 100000), (0, 99999, 100, 5000), (100001,), (4242,),
     _comp_call_ipsec),
    ("crypto_call_ike_inneg_range", _b_ike_inneg, P_IKE_INNEG,
     "/in-negotiation-sa}", "call admission limit ike "
     "in-negotiation-sa", "uint32 range 10..99999",
     (9, 100000), (10, 99999, 500, 2000), (8,), (4242,),
     _comp_call_ipsec),
    ("crypto_call_ipsec_sa_range", _b_ipsec_sa, P_IPSEC_SA, "/sa}",
     "call admission limit ipsec sa", "uint32 range 0..99999",
     (-1, 100000), (0, 99999, 200, 6000), (100001,), (4242,),
     _comp_call_ike),
    ("crypto_call_all_inneg_range", _b_all_inneg, P_ALL_INNEG,
     "/in-negotiation-sa}", "call admission limit all "
     "in-negotiation-sa", "uint32 range 10..99999",
     (9, 100000), (10, 99999, 300, 3000), (8,), (4242,),
     _comp_call_ipsec),
    ("crypto_cluster_holdtime_range", _b_holdtime, P_HOLDTIME,
     "/holdtime}", "ikev2 cluster-options holdtime",
     "uint32 range 100..120000",
     (99, 120001), (100, 120000, 5000, 60000), (98,), (4242,),
     _comp_cookie7),
    ("crypto_cluster_port_range", _b_clport, P_CLPORT, "/port}",
     "ikev2 cluster-options port", "uint32 range 1..65535",
     (0, 65536), (1, 65535, 4500, 8443), (65537,), (4242,),
     _comp_cookie7),
    ("crypto_cluster_master_ol_range", _b_m_ol, P_M_OL,
     "/overload-limit}", "ikev2 cluster-options master "
     "overload-limit", "uint8 range 50..99",
     (49, 100), (50, 99, 75, 60), (48,), (66,), _comp_cookie7),
    ("crypto_cluster_master_wc_range", _b_m_wc, P_M_WC,
     "/crypto-load}", "ikev2 cluster-options master weight "
     "crypto-load", "uint8 range 0..100",
     (101,), (0, 100, 50, 25), (102,), (42,), _comp_cookie7),
    ("crypto_cluster_master_ws_range", _b_m_ws, P_M_WS,
     "/system-load}", "ikev2 cluster-options master weight "
     "system-load", "uint8 range 0..100",
     (101,), (0, 100, 50, 75), (102,), (43,), _comp_cookie7),
    ("crypto_cluster_primary_ol_range", _b_p_ol, P_P_OL,
     "/overload-limit}", "ikev2 cluster-options primary "
     "overload-limit", "uint8 range 50..99",
     (49, 100), (50, 99, 60, 80), (48,), (67,), _comp_cookie7),
    ("crypto_cluster_primary_wc_range", _b_p_wc, P_P_WC,
     "/crypto-load}", "ikev2 cluster-options primary weight "
     "crypto-load", "uint8 range 0..100",
     (101,), (0, 100, 10, 90), (102,), (44,), _comp_cookie7),
    ("crypto_cluster_primary_ws_range", _b_p_ws, P_P_WS,
     "/system-load}", "ikev2 cluster-options primary weight "
     "system-load", "uint8 range 0..100",
     (101,), (0, 100, 20, 80), (102,), (45,), _comp_cookie7),
    ("crypto_cluster_secondary_hello_range", _b_s_hello, P_S_HELLO,
     "/hello}", "ikev2 cluster-options secondary hello",
     "uint32 range 100..30000",
     (99, 30001), (100, 30000, 1000, 5000), (98,), (4242,),
     _comp_cookie7),
    ("crypto_cluster_secondary_update_range", _b_s_update,
     P_S_UPDATE, "/update}", "ikev2 cluster-options secondary "
     "update", "uint32 range 100..60000",
     (99, 60001), (100, 60000, 5000, 30000), (98,), (4242,),
     _comp_cookie7),
    ("crypto_cluster_secondary_prio_range", _b_s_prio, P_S_PRIO,
     "/priority}", "ikev2 cluster-options secondary priority",
     "uint16 range 1..100",
     (0, 101), (1, 100, 50, 25), (102,), (42,), _comp_cookie7),
    ("crypto_cluster_secondary_maxsess_range", _b_s_maxsess,
     P_S_MAXSESS, "/max-session}", "ikev2 cluster-options "
     "secondary max-session", "uint32 range 1..100000",
     (0, 100001), (1, 100000, 5000, 25000), (100002,), (4242,),
     _comp_cookie7),
    ("crypto_cluster_secondary_loadnorm_range", _b_s_loadnorm,
     P_S_LOADNORM, "/load-normalization}", "ikev2 cluster-options "
     "secondary load-normalization", "uint16 range 1..100",
     (0, 101), (1, 100, 5, 50), (102,), (42,), _comp_cookie7),
    ("crypto_cluster_slave_hello_range", _b_sl_hello, P_SL_HELLO,
     "/hello}", "ikev2 cluster-options slave hello",
     "uint32 range 100..30000",
     (99, 30001), (100, 30000, 2000, 6000), (98,), (4242,),
     _comp_cookie7),
    ("crypto_cluster_slave_update_range", _b_sl_update, P_SL_UPDATE,
     "/update}", "ikev2 cluster-options slave update",
     "uint32 range 100..60000",
     (99, 60001), (100, 60000, 6000, 40000), (98,), (4242,),
     _comp_cookie7),
    ("crypto_cluster_slave_prio_range", _b_sl_prio, P_SL_PRIO,
     "/priority}", "ikev2 cluster-options slave priority",
     "uint16 range 1..100",
     (0, 101), (1, 100, 10, 90), (102,), (43,), _comp_cookie7),
    ("crypto_cluster_slave_maxsess_range", _b_sl_maxsess,
     P_SL_MAXSESS, "/max-session}", "ikev2 cluster-options slave "
     "max-session", "uint32 range 1..100000",
     (0, 100001), (1, 100000, 6000, 30000), (100002,), (4242,),
     _comp_cookie7),
    ("crypto_ikev2_cookie_range", _b_cookie, P_COOKIE,
     "/cookie-challenge}", "ikev2 cookie-challenge",
     "uint16 range 0..1000",
     (1001,), (0, 1000, 100, 500), (1002,), (42,), _comp_frag),
    ("crypto_ikev2_dpd_range", _b_dpd, P_DPD, "/dpd}",
     "ikev2 dpd-container dpd", "uint16 range 10..3600",
     (9, 3601), (10, 3600, 60, 300), (8,), (42,), _comp_cookie7),
    ("crypto_ikev2_dpd_retry_range", _b_retry, P_RETRY,
     "/retry-interval}", "ikev2 dpd-container retry-interval",
     "uint8 range 2..60",
     (1, 61), (2, 60, 10, 30), (62,), (42,), _comp_cookie7),
    ("crypto_ikev2_frag_mtu_range", _b_fragmtu, P_FRAGMTU, "/mtu}",
     "ikev2 fragmentation mtu", "uint16 range 68..1500",
     (67, 1501), (68, 1500, 576, 1400), (66,), (1000,),
     _comp_cookie7),
    ("crypto_ikev2_nat_keepalive_range", _b_natkeep, P_NATKEEP,
     "/keepalive}", "ikev2 nat keepalive", "uint16 range 5..3600",
     (4, 3601), (5, 3600, 60, 300), (3,), (42,), _comp_cookie7),
    ("crypto_ikev2_redirect_max_range", _b_redirmax, P_REDIR_MAX,
     "/max-redirects}", "ikev2 redirect client max-redirects",
     "uint8 range 1..255",
     (0, 256), (1, 255, 10, 100), (257,), (42,), _comp_cookie7),
    ("crypto_ikev2_diagnose_error_range", _b_diagerr, P_DIAGERR,
     "/error}", "ikev2 diagnose error", "uint16 range 1..1000",
     (0, 1001), (1, 1000, 5, 500), (1002,), (42,), _comp_cookie7),
    ("crypto_policy_session_lifetime_range", _b_sess, P_SESS,
     "/session-lifetime}", "ikev2 authorization policy "
     "session-lifetime", "uint64 range 120..25920000",
     ("119", "25920001"), ("120", "25920000", "3600", "7200"),
     ("100",), ("424242",), _comp_banner),
    ("crypto_policy_dhcp_timeout_range", _b_dhcp_to, P_DHCP_TO,
     "/timeout}", "ikev2 authorization policy dhcp timeout",
     "uint8 range 4..30",
     (3, 31), (4, 30, 10, 20), (32,), (17,), _comp_banner),
    ("crypto_policy_ipv6_prefix_range", _b_v6prefix, P_V6PREFIX,
     "/prefix}", "ikev2 authorization policy ipv6 prefix",
     "uint8 range 1..128",
     (0, 129), (1, 128, 64, 48), (130,), (96,), _comp_banner),
    ("crypto_policy_config_version_range", _b_cfgver, P_CFGVER,
     "/version}", "ikev2 authorization policy configuration "
     "version", "uint32 range 1..32767",
     (0, 32768), (1, 32767, 5, 100), (32769,), (4242,),
     _comp_banner),
    ("crypto_policy_flow_limit_range", _b_flowlimit, P_FLOWLIMIT,
     "/flow-limit}", "ikev2 authorization policy ipsec "
     "flow-limit", "uint32 range 0..50000",
     (50001,), (0, 50000, 1000, 25000), (50002,), (4242,),
     _comp_banner),
    ("crypto_policy_mobileopt_port_range", _b_mobport, P_MOBPORT,
     "/port-number}", "ikev2 authorization policy mobileopt-serv "
     "port-number", "uint32 range 1..65535",
     (0, 65536), (1, 65535, 443, 8443), (65537,), (4242,),
     _comp_banner),
    ("crypto_policy_route_distance_range", _b_rdist, P_RDIST,
     "/distance}", "ikev2 authorization policy route accept "
     "distance", "uint16 range 1..255",
     (0, 256), (1, 255, 100, 200), (257,), (42,), _comp_banner),
]
TRAIN_CTX = {"pol": POL_CORE}
HOLDOUT_CTX = {"pol": POL_HO}


def _range_cases(spec, bad_values, valid_values, ctx, companion=None):
    cls, build, path, node, noun, ttext = spec[:6]
    comp = spec[10]
    cases = []
    for bad in bad_values:
        state = build(bad, ctx)
        if companion:
            state = comp(state)
        cases.append((cls, f"crypto with {noun} {bad}", state,
                      "invalid",
                      f"crypto {noun} is {ttext}; {bad} is outside "
                      f"the range", node, path))
    for good in valid_values:
        cases.append((cls, f"crypto with {noun} {good}",
                      build(good, ctx), "valid", None, node, path))
    return cases


def _special_cases_train():
    cases = []

    def add(cls, label, state, intended, violated, node, path):
        cases.append((cls, label, state, intended,
                      violated, node, path))

    # dpd-query enumeration
    for bad in ("bogus", "always"):
        add("crypto_ikev2_dpd_query_enum",
            f"ikev2 with dpd-query {bad}",
            _ike_state({"dpd-container": {"dpd-query": bad}}),
            "invalid",
            "ikev2 dpd-query is an enumeration {on-demand, "
            f"periodic}}; '{bad}' is not a member",
            "/dpd-query}", P_DPDQ)
    for good in ("periodic", "on-demand"):
        add("crypto_ikev2_dpd_query_enum",
            f"ikev2 with dpd-query {good}",
            _ike_state({"dpd-container": {"dpd-query": good}}),
            "valid", None, "/dpd-query}", P_DPDQ)
    # redirect gateway enumeration
    for bad in ("bogus", "both"):
        add("crypto_ikev2_redirect_gateway_enum",
            f"ikev2 with redirect gateway {bad}",
            _ike_state({"redirect": {"gateway": bad}}), "invalid",
            "ikev2 redirect gateway is an enumeration {auth, "
            f"init}}; '{bad}' is not a member",
            "/gateway}", P_REDIR_GW)
    for good in ("auth", "init"):
        add("crypto_ikev2_redirect_gateway_enum",
            f"ikev2 with redirect gateway {good}",
            _ike_state({"redirect": {"gateway": good}}), "valid",
            None, "/gateway}", P_REDIR_GW)
    # configuration url pattern
    for pol, bad in ((POL_CORE, "gopher://example.com/cfg"),
                     (POL_EDGE, "example.com/cfg")):
        add("crypto_policy_config_url_pattern",
            f"authorization policy {pol} with configuration url "
            f"{bad}",
            _pol1({"policy-name": pol,
                   "configuration": {"url": bad}}), "invalid",
            "ikev2 authorization policy configuration url must "
            "start with a known scheme prefix (bootflash:, cns:, "
            "flash:, ftp:, http:, https:, ...); "
            f"'{bad}' does not match the pattern",
            "/url}", P_CFGURL)
    for pol, good in ((POL_CORE, "https://example.com/cfg"),
                      (POL_EDGE, "ftp://example.com/cfg")):
        add("crypto_policy_config_url_pattern",
            f"authorization policy {pol} with configuration url "
            f"{good}",
            _pol1({"policy-name": pol,
                   "configuration": {"url": good}}), "valid", None,
            "/url}", P_CFGURL)
    # dns primary pattern
    for pol, bad in ((POL_CORE, "999.1.1.1"),
                     (POL_EDGE, "10.256.1.1")):
        add("crypto_policy_dns_primary_pattern",
            f"authorization policy {pol} with dns primary {bad}",
            _pol1({"policy-name": pol, "dns": {"primary": bad}}),
            "invalid",
            "ikev2 authorization policy dns primary must be an "
            f"inet:ipv4-address value; '{bad}' does not match "
            f"the pattern", "/primary}", P_DNSP)
    for pol, good in ((POL_CORE, "10.1.1.1"),
                      (POL_EDGE, "192.168.1.1")):
        add("crypto_policy_dns_primary_pattern",
            f"authorization policy {pol} with dns primary {good}",
            _pol1({"policy-name": pol, "dns": {"primary": good}}),
            "valid", None, "/primary}", P_DNSP)
    # dns secondary pattern (primary present)
    for pol, prim, bad in ((POL_CORE, "10.1.1.1", "999.1.1.2"),
                           (POL_EDGE, "192.168.1.1", "10.256.1.2")):
        add("crypto_policy_dns_secondary_pattern",
            f"authorization policy {pol} with dns secondary {bad}",
            _pol1({"policy-name": pol, "dns": {
                "primary": prim, "secondary": bad}}), "invalid",
            "ikev2 authorization policy dns secondary must be "
            f"an inet:ipv4-address value; '{bad}' does not match "
            f"the pattern", "/secondary}", P_DNSS)
    for pol, prim, good in ((POL_CORE, "10.1.1.1", "10.1.1.2"),
                            (POL_EDGE, "192.168.1.1", "192.168.1.2")):
        add("crypto_policy_dns_secondary_pattern",
            f"authorization policy {pol} with dns secondary "
            f"{good}",
            _pol1({"policy-name": pol, "dns": {
                "primary": prim, "secondary": good}}), "valid",
            None, "/secondary}", P_DNSS)
    # wins primary pattern
    for pol, bad in ((POL_CORE, "999.2.2.2"),
                     (POL_EDGE, "10.256.2.2")):
        add("crypto_policy_wins_primary_pattern",
            f"authorization policy {pol} with wins primary {bad}",
            _pol1({"policy-name": pol, "wins": {"primary": bad}}),
            "invalid",
            "ikev2 authorization policy wins primary must be an "
            f"inet:ipv4-address value; '{bad}' does not match "
            f"the pattern", "/primary}", P_WINSP)
    for pol, good in ((POL_CORE, "10.2.2.2"),
                      (POL_EDGE, "192.168.2.2")):
        add("crypto_policy_wins_primary_pattern",
            f"authorization policy {pol} with wins primary {good}",
            _pol1({"policy-name": pol, "wins": {"primary": good}}),
            "valid", None, "/primary}", P_WINSP)
    # netmask pattern
    for pol, bad in ((POL_CORE, "999.255.255.0"),
                     (POL_EDGE, "255.256.255.0")):
        add("crypto_policy_netmask_pattern",
            f"authorization policy {pol} with netmask {bad}",
            _pol1({"policy-name": pol, "netmask": bad}), "invalid",
            "ikev2 authorization policy netmask must be an "
            f"inet:ipv4-address value; '{bad}' does not match "
            f"the pattern", "/netmask}", P_NETMASK)
    for pol, good in ((POL_CORE, "255.255.255.0"),
                      (POL_EDGE, "255.255.0.0")):
        add("crypto_policy_netmask_pattern",
            f"authorization policy {pol} with netmask {good}",
            _pol1({"policy-name": pol, "netmask": good}), "valid",
            None, "/netmask}", P_NETMASK)
    # ipv6 dns primary pattern
    for pol, bad in ((POL_CORE, "999.1.1.1"),
                     (POL_EDGE, "not-an-address")):
        add("crypto_policy_ipv6_dns_primary_pattern",
            f"authorization policy {pol} with ipv6 dns primary "
            f"{bad}",
            _pol1({"policy-name": pol,
                   "ipv6": {"dns": {"primary": bad}}}), "invalid",
            "ikev2 authorization policy ipv6 dns primary must be "
            f"an inet:ipv6-address value; '{bad}' does not match "
            f"the pattern", "/primary}", P_V6DNSP)
    for pol, good in ((POL_CORE, "2001:db8::5"),
                      (POL_EDGE, "2001:db8::6")):
        add("crypto_policy_ipv6_dns_primary_pattern",
            f"authorization policy {pol} with ipv6 dns primary "
            f"{good}",
            _pol1({"policy-name": pol,
                   "ipv6": {"dns": {"primary": good}}}), "valid",
            None, "/primary}", P_V6DNSP)
    # wins secondary when-gate (needs primary)
    for pol, sec in ((POL_CORE, "10.3.3.2"), (POL_EDGE, "10.4.4.2")):
        add("crypto_policy_wins_secondary_when",
            f"authorization policy {pol} with wins secondary "
            f"{sec} and no wins primary",
            _pol1({"policy-name": pol, "wins": {"secondary": sec}}),
            "invalid",
            "ikev2 authorization policy wins secondary is "
            "allowed only when wins primary is present (when "
            "condition); no primary is configured",
            "member-not-allowed: secondary", P_WINSS)
    for pol, prim, sec in ((POL_CORE, "10.3.3.1", "10.3.3.2"),
                           (POL_EDGE, "10.4.4.1", "10.4.4.2")):
        add("crypto_policy_wins_secondary_when",
            f"authorization policy {pol} with wins primary "
            f"{prim} and secondary {sec}",
            _pol1({"policy-name": pol, "wins": {
                "primary": prim, "secondary": sec}}), "valid",
            None, "member-not-allowed: secondary", P_WINSS)
    # ipv6 dns secondary when-gate (needs primary)
    for pol, sec in ((POL_CORE, "2001:db8::12"),
                     (POL_EDGE, "2001:db8::22")):
        add("crypto_policy_ipv6_dns_secondary_when",
            f"authorization policy {pol} with ipv6 dns secondary "
            f"{sec} and no ipv6 dns primary",
            _pol1({"policy-name": pol,
                   "ipv6": {"dns": {"secondary": sec}}}), "invalid",
            "ikev2 authorization policy ipv6 dns secondary is "
            "allowed only when ipv6 dns primary is present "
            "(when condition); no primary is configured",
            "member-not-allowed: secondary", P_V6DNSS)
    for pol, prim, sec in ((POL_CORE, "2001:db8::11", "2001:db8::12"),
                           (POL_EDGE, "2001:db8::21", "2001:db8::22")):
        add("crypto_policy_ipv6_dns_secondary_when",
            f"authorization policy {pol} with ipv6 dns primary "
            f"{prim} and secondary {sec}",
            _pol1({"policy-name": pol, "ipv6": {"dns": {
                "primary": prim, "secondary": sec}}}), "valid",
            None, "member-not-allowed: secondary", P_V6DNSS)
    # duplicate policy-name key
    for extra in ({"dhcp": {"timeout": 10}},
                  {"ipv6": {"prefix": 64}}):
        add("crypto_policy_dup_key",
            f"two authorization policies both named {POL_CORE}",
            _pol_state([{"policy-name": POL_CORE},
                        dict({"policy-name": POL_CORE}, **extra)]),
            "invalid",
            "ikev2 authorization policy is a list keyed by "
            f"policy-name; two entries named {POL_CORE} violate "
            f"key uniqueness", "non-unique-key", P_POLNAME)
    add("crypto_policy_dup_key",
        f"authorization policies {POL_CORE} and {POL_EDGE}",
        _pol_state([{"policy-name": POL_CORE},
                    {"policy-name": POL_EDGE,
                     "dhcp": {"timeout": 10}}]), "valid", None,
        "non-unique-key", P_POLNAME)
    add("crypto_policy_dup_key",
        f"authorization policies {POL_EDGE} and {POL_CORE}",
        _pol_state([{"policy-name": POL_EDGE},
                    {"policy-name": POL_CORE,
                     "ipv6": {"prefix": 64}}]), "valid", None,
        "non-unique-key", P_POLNAME)
    return cases


def _special_cases_holdout():
    cases = []

    def add(cls, label, state, intended, violated, node, path):
        cases.append((cls, label, state, intended,
                      violated, node, path))

    add("crypto_ikev2_dpd_query_enum",
        "ikev2 with dpd-query bogus (holdout)",
        _ike_state({"dpd-container": {"dpd-query": "bogus"}}),
        "invalid",
        "ikev2 dpd-query is an enumeration {on-demand, "
        "periodic}; 'bogus' is not a member", "/dpd-query}", P_DPDQ)
    add("crypto_ikev2_dpd_query_enum",
        "ikev2 with dpd-query on-demand (holdout)",
        _ike_state({"dpd-container": {"dpd-query": "on-demand"}}),
        "valid", None, "/dpd-query}", P_DPDQ)
    add("crypto_ikev2_redirect_gateway_enum",
        "ikev2 with redirect gateway bogus (holdout)",
        _ike_state({"redirect": {"gateway": "bogus"}}), "invalid",
        "ikev2 redirect gateway is an enumeration {auth, init}; "
        "'bogus' is not a member", "/gateway}", P_REDIR_GW)
    add("crypto_ikev2_redirect_gateway_enum",
        "ikev2 with redirect gateway init (holdout)",
        _ike_state({"redirect": {"gateway": "init"}}), "valid",
        None, "/gateway}", P_REDIR_GW)
    add("crypto_policy_config_url_pattern",
        "authorization policy POL-HOLDOUT with configuration url "
        "gopher://example.com/cfg (holdout)",
        _pol1({"policy-name": POL_HO,
               "configuration": {"url": "gopher://example.com/cfg"}}),
        "invalid",
        "ikev2 authorization policy configuration url must start "
        "with a known scheme prefix (bootflash:, cns:, flash:, "
        "ftp:, http:, https:, ...); 'gopher://example.com/cfg' "
        "does not match the pattern", "/url}", P_CFGURL)
    add("crypto_policy_config_url_pattern",
        "authorization policy POL-HOLDOUT with configuration url "
        "https://example.com/holdout (holdout)",
        _pol1({"policy-name": POL_HO, "configuration": {
            "url": "https://example.com/holdout"}}), "valid", None,
        "/url}", P_CFGURL)
    add("crypto_policy_dns_primary_pattern",
        "authorization policy POL-HOLDOUT with dns primary "
        "999.99.0.1 (holdout)",
        _pol1({"policy-name": POL_HO,
               "dns": {"primary": "999.99.0.1"}}), "invalid",
        "ikev2 authorization policy dns primary must be an "
        "inet:ipv4-address value; '999.99.0.1' does not match "
        "the pattern", "/primary}", P_DNSP)
    add("crypto_policy_dns_primary_pattern",
        "authorization policy POL-HOLDOUT with dns primary "
        "10.99.0.1 (holdout)",
        _pol1({"policy-name": POL_HO,
               "dns": {"primary": "10.99.0.1"}}), "valid", None,
        "/primary}", P_DNSP)
    add("crypto_policy_dns_secondary_pattern",
        "authorization policy POL-HOLDOUT with dns secondary "
        "999.99.0.2 (holdout)",
        _pol1({"policy-name": POL_HO, "dns": {
            "primary": "10.99.0.1", "secondary": "999.99.0.2"}}),
        "invalid",
        "ikev2 authorization policy dns secondary must be an "
        "inet:ipv4-address value; '999.99.0.2' does not match "
        "the pattern", "/secondary}", P_DNSS)
    add("crypto_policy_dns_secondary_pattern",
        "authorization policy POL-HOLDOUT with dns secondary "
        "10.99.0.2 (holdout)",
        _pol1({"policy-name": POL_HO, "dns": {
            "primary": "10.99.0.1", "secondary": "10.99.0.2"}}),
        "valid", None, "/secondary}", P_DNSS)
    add("crypto_policy_wins_primary_pattern",
        "authorization policy POL-HOLDOUT with wins primary "
        "999.99.0.1 (holdout)",
        _pol1({"policy-name": POL_HO,
               "wins": {"primary": "999.99.0.1"}}), "invalid",
        "ikev2 authorization policy wins primary must be an "
        "inet:ipv4-address value; '999.99.0.1' does not match "
        "the pattern", "/primary}", P_WINSP)
    add("crypto_policy_wins_primary_pattern",
        "authorization policy POL-HOLDOUT with wins primary "
        "10.99.0.1 (holdout)",
        _pol1({"policy-name": POL_HO,
               "wins": {"primary": "10.99.0.1"}}), "valid", None,
        "/primary}", P_WINSP)
    add("crypto_policy_netmask_pattern",
        "authorization policy POL-HOLDOUT with netmask "
        "999.255.255.0 (holdout)",
        _pol1({"policy-name": POL_HO, "netmask": "999.255.255.0"}),
        "invalid",
        "ikev2 authorization policy netmask must be an "
        "inet:ipv4-address value; '999.255.255.0' does not match "
        "the pattern", "/netmask}", P_NETMASK)
    add("crypto_policy_netmask_pattern",
        "authorization policy POL-HOLDOUT with netmask "
        "255.255.255.128 (holdout)",
        _pol1({"policy-name": POL_HO, "netmask": "255.255.255.128"}),
        "valid", None, "/netmask}", P_NETMASK)
    add("crypto_policy_ipv6_dns_primary_pattern",
        "authorization policy POL-HOLDOUT with ipv6 dns primary "
        "999.1.1.1 (holdout)",
        _pol1({"policy-name": POL_HO,
               "ipv6": {"dns": {"primary": "999.1.1.1"}}}),
        "invalid",
        "ikev2 authorization policy ipv6 dns primary must be an "
        "inet:ipv6-address value; '999.1.1.1' does not match the "
        "pattern", "/primary}", P_V6DNSP)
    add("crypto_policy_ipv6_dns_primary_pattern",
        "authorization policy POL-HOLDOUT with ipv6 dns primary "
        "2001:db8::99 (holdout)",
        _pol1({"policy-name": POL_HO,
               "ipv6": {"dns": {"primary": "2001:db8::99"}}}),
        "valid", None, "/primary}", P_V6DNSP)
    add("crypto_policy_wins_secondary_when",
        "authorization policy POL-HOLDOUT with wins secondary "
        "10.99.0.2 and no wins primary (holdout)",
        _pol1({"policy-name": POL_HO,
               "wins": {"secondary": "10.99.0.2"}}), "invalid",
        "ikev2 authorization policy wins secondary is allowed "
        "only when wins primary is present (when condition); no "
        "primary is configured", "member-not-allowed: secondary",
        P_WINSS)
    add("crypto_policy_wins_secondary_when",
        "authorization policy POL-HOLDOUT with wins primary "
        "10.99.0.1 and secondary 10.99.0.2 (holdout)",
        _pol1({"policy-name": POL_HO, "wins": {
            "primary": "10.99.0.1", "secondary": "10.99.0.2"}}),
        "valid", None, "member-not-allowed: secondary", P_WINSS)
    add("crypto_policy_ipv6_dns_secondary_when",
        "authorization policy POL-HOLDOUT with ipv6 dns "
        "secondary 2001:db8::92 and no ipv6 dns primary "
        "(holdout)",
        _pol1({"policy-name": POL_HO,
               "ipv6": {"dns": {"secondary": "2001:db8::92"}}}),
        "invalid",
        "ikev2 authorization policy ipv6 dns secondary is "
        "allowed only when ipv6 dns primary is present (when "
        "condition); no primary is configured",
        "member-not-allowed: secondary", P_V6DNSS)
    add("crypto_policy_ipv6_dns_secondary_when",
        "authorization policy POL-HOLDOUT with ipv6 dns primary "
        "2001:db8::91 and secondary 2001:db8::92 (holdout)",
        _pol1({"policy-name": POL_HO, "ipv6": {"dns": {
            "primary": "2001:db8::91",
            "secondary": "2001:db8::92"}}}), "valid", None,
        "member-not-allowed: secondary", P_V6DNSS)
    add("crypto_policy_dup_key",
        "two authorization policies both named POL-HOLDOUT "
        "(holdout)",
        _pol_state([{"policy-name": POL_HO},
                    {"policy-name": POL_HO,
                     "dhcp": {"timeout": 17}}]), "invalid",
        "ikev2 authorization policy is a list keyed by "
        "policy-name; two entries named POL-HOLDOUT violate key "
        "uniqueness", "non-unique-key", P_POLNAME)
    add("crypto_policy_dup_key",
        "authorization policies POL-HOLDOUT and "
        "POL-HOLDOUT-KEEP (holdout)",
        _pol_state([{"policy-name": POL_HO},
                    {"policy-name": POL_HO_KEEP,
                     "dhcp": {"timeout": 17}}]), "valid", None,
        "non-unique-key", P_POLNAME)
    return cases


def _crypto_iv_cases_train():
    cases = []
    for spec in RANGE_SPECS:
        bad, valid = spec[6], spec[7]
        cases += _range_cases(spec, bad, valid[:2], TRAIN_CTX)
        cases += _range_cases(spec, bad, valid[2:], TRAIN_CTX,
                              companion=True)
    cases += _special_cases_train()
    return cases


def _crypto_iv_cases_holdout():
    cases = []
    for spec in RANGE_SPECS:
        cases += _range_cases(spec, spec[8], spec[9], HOLDOUT_CTX)
    cases += _special_cases_holdout()
    return cases


# ---------------------------------------------------------------- SR/TE
def _srte_pair28(sr_id, te_id, template, variant, sentence, before,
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
                 "before_file": (f"instances_v28/{inst_subdir}/"
                                 f"{sr_id}-before.json"),
                 "after_file": (f"instances_v28/{inst_subdir}/"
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
                 "before_file": (f"instances_v28/{inst_subdir}/"
                                 f"{te_id}-before.json"),
                 "after_file": (f"instances_v28/{inst_subdir}/"
                                f"{te_id}-after.json")},
        "source": src, "validation": None,
        "_before": before, "_after": after}
    return sr, te


def _crypto_scenarios(variants):
    """(template, variant, sentence, before, after, edits, edited)

    Each variant: dict with keys pol, pol_keep, new_pol, and
    (old, new) pairs ike_sa, holdtime, clport, m_ol, s_hello, dpd,
    dpdq, fragmtu, cookie, natkeep, sess, dhcp_to, v6prefix,
    dnsp."""
    out = []
    for v, var in enumerate(variants):
        pol, polk = var["pol"], var["pol_keep"]
        pol_e = {P_POLICY: {"policy-name": pol}}
        # set_ike_sa
        old, new = var["ike_sa"]
        out.append(("cry_set_ike_sa", v,
                    f"Set the crypto call admission limit ike sa "
                    f"from {old} to {new}. Change nothing else.",
                    _call_state({"ike": {"sa": old}}),
                    _call_state({"ike": {"sa": new}}),
                    [V4._edit(P_IKE_SA, "set",
                              P_LIM + "/ike", {}, {},
                              old=old, new=new)], P_IKE_SA))
        # set_holdtime
        old, new = var["holdtime"]
        out.append(("cry_set_holdtime", v,
                    f"Set the ikev2 cluster-options holdtime from "
                    f"{old} to {new}. Change nothing else.",
                    _cl_state({"holdtime": old}),
                    _cl_state({"holdtime": new}),
                    [V4._edit(P_HOLDTIME, "set", P_CL, {}, {},
                              old=old, new=new)], P_HOLDTIME))
        # set_clport
        old, new = var["clport"]
        out.append(("cry_set_clport", v,
                    f"Set the ikev2 cluster-options port from "
                    f"{old} to {new}. Change nothing else.",
                    _cl_state({"port": old}),
                    _cl_state({"port": new}),
                    [V4._edit(P_CLPORT, "set", P_CL, {}, {},
                              old=old, new=new)], P_CLPORT))
        # set_m_ol
        old, new = var["m_ol"]
        out.append(("cry_set_master_ol", v,
                    f"Set the ikev2 cluster-options master "
                    f"overload-limit from {old} to {new}. Change "
                    f"nothing else.",
                    _cl_state({"master": {"overload-limit": old}}),
                    _cl_state({"master": {"overload-limit": new}}),
                    [V4._edit(P_M_OL, "set", P_CL + "/master", {}, {},
                              old=old, new=new)], P_M_OL))
        # set_s_hello
        old, new = var["s_hello"]
        out.append(("cry_set_secondary_hello", v,
                    f"Set the ikev2 cluster-options secondary "
                    f"hello from {old} to {new}. Change nothing "
                    f"else.",
                    _cl_state({"secondary": {"hello": old}}),
                    _cl_state({"secondary": {"hello": new}}),
                    [V4._edit(P_S_HELLO, "set",
                              P_CL + "/secondary", {}, {},
                              old=old, new=new)], P_S_HELLO))
        # set_dpd
        old, new = var["dpd"]
        out.append(("cry_set_dpd", v,
                    f"Set the ikev2 dpd from {old} to {new}. "
                    f"Change nothing else.",
                    _ike_state({"dpd-container": {"dpd": old}}),
                    _ike_state({"dpd-container": {"dpd": new}}),
                    [V4._edit(P_DPD, "set", P_DPDC, {}, {},
                              old=old, new=new)], P_DPD))
        # set_dpdq (the state also carries the variant's dpd
        # value as a companion: only two dpd-query values exist,
        # so the bare states would repeat across variants — and
        # the v0 pair would collide with the holdout pair)
        old, new = var["dpdq"]
        out.append(("cry_set_dpd_query", v,
                    f"Set the ikev2 dpd-query from {old} to {new}. "
                    f"Change nothing else.",
                    _ike_state({"dpd-container": {
                        "dpd": var["dpd"][0], "dpd-query": old}}),
                    _ike_state({"dpd-container": {
                        "dpd": var["dpd"][0], "dpd-query": new}}),
                    [V4._edit(P_DPDQ, "set", P_DPDC, {}, {},
                              old=old, new=new)], P_DPDQ))
        # set_fragmtu
        old, new = var["fragmtu"]
        out.append(("cry_set_frag_mtu", v,
                    f"Set the ikev2 fragmentation mtu from {old} "
                    f"to {new}. Change nothing else.",
                    _ike_state({"fragmentation": {"mtu": old}}),
                    _ike_state({"fragmentation": {"mtu": new}}),
                    [V4._edit(P_FRAGMTU, "set", P_FRAG, {}, {},
                              old=old, new=new)], P_FRAGMTU))
        # set_cookie
        old, new = var["cookie"]
        out.append(("cry_set_cookie", v,
                    f"Set the ikev2 cookie-challenge from {old} "
                    f"to {new}. Change nothing else.",
                    _ike_state({"cookie-challenge": old}),
                    _ike_state({"cookie-challenge": new}),
                    [V4._edit(P_COOKIE, "set", P_IKE, {}, {},
                              old=old, new=new)], P_COOKIE))
        # set_natkeep
        old, new = var["natkeep"]
        out.append(("cry_set_nat_keepalive", v,
                    f"Set the ikev2 nat keepalive from {old} to "
                    f"{new}. Change nothing else.",
                    _ike_state({"nat": {"keepalive": old}}),
                    _ike_state({"nat": {"keepalive": new}}),
                    [V4._edit(P_NATKEEP, "set", P_NAT, {}, {},
                              old=old, new=new)], P_NATKEEP))
        # set_sess (uint64 string form)
        old, new = var["sess"]
        out.append(("cry_set_session_lifetime", v,
                    f"Set the session-lifetime of ikev2 "
                    f"authorization policy {pol} from {old} to "
                    f"{new}. Change nothing else.",
                    _pol1({"policy-name": pol,
                           "session-lifetime": old}),
                    _pol1({"policy-name": pol,
                           "session-lifetime": new}),
                    [V4._edit(P_SESS, "set", P_POLICY,
                              {"policy-name": pol}, pol_e,
                              old=old, new=new)], P_SESS))
        # set_dhcp_to
        old, new = var["dhcp_to"]
        out.append(("cry_set_dhcp_timeout", v,
                    f"Set the dhcp timeout of ikev2 authorization "
                    f"policy {pol} from {old} to {new}. Change "
                    f"nothing else.",
                    _pol1({"policy-name": pol,
                           "dhcp": {"timeout": old}}),
                    _pol1({"policy-name": pol,
                           "dhcp": {"timeout": new}}),
                    [V4._edit(P_DHCP_TO, "set", P_POLICY,
                              {"policy-name": pol}, pol_e,
                              old=old, new=new)], P_DHCP_TO))
        # set_v6prefix
        old, new = var["v6prefix"]
        out.append(("cry_set_ipv6_prefix", v,
                    f"Set the ipv6 prefix of ikev2 authorization "
                    f"policy {pol} from {old} to {new}. Change "
                    f"nothing else.",
                    _pol1({"policy-name": pol,
                           "ipv6": {"prefix": old}}),
                    _pol1({"policy-name": pol,
                           "ipv6": {"prefix": new}}),
                    [V4._edit(P_V6PREFIX, "set", P_POLICY,
                              {"policy-name": pol}, pol_e,
                              old=old, new=new)], P_V6PREFIX))
        # set_dnsp
        old, new = var["dnsp"]
        out.append(("cry_set_dns_primary", v,
                    f"Set the dns primary of ikev2 authorization "
                    f"policy {pol} from {old} to {new}. Change "
                    f"nothing else.",
                    _pol1({"policy-name": pol,
                           "dns": {"primary": old}}),
                    _pol1({"policy-name": pol,
                           "dns": {"primary": new}}),
                    [V4._edit(P_DNSP, "set", P_POLICY,
                              {"policy-name": pol}, pol_e,
                              old=old, new=new)], P_DNSP))
        # add_policy (pre-existing entry in-state)
        npol = var["new_pol"]
        new_entry = {"policy-name": npol, "dhcp": {"timeout": 15}}
        out.append(("cry_add_policy", v,
                    f"Add the ikev2 authorization policy {npol} "
                    f"with dhcp timeout 15. Change nothing else.",
                    _pol_state([{"policy-name": polk}]),
                    _pol_state([{"policy-name": polk}, new_entry]),
                    [V4._edit(P_POLICY, "add_entry", P_POLICY,
                              {"policy-name": npol},
                              {P_POLICY: {"policy-name": npol}},
                              new=new_entry)], P_DHCP_TO))
        # remove_policy (removed entry carries the variant's dhcp
        # timeout so v0/v2 and v1/v3 prompts stay distinct)
        rm_entry = {"policy-name": pol,
                    "dhcp": {"timeout": var["dhcp_to"][0]}}
        out.append(("cry_remove_policy", v,
                    f"Remove the ikev2 authorization policy "
                    f"{pol}. Change nothing else.",
                    _pol_state([{"policy-name": polk}, rm_entry]),
                    _pol_state([{"policy-name": polk}]),
                    [V4._edit(P_POLICY, "remove_entry", P_POLICY,
                              {"policy-name": pol},
                              {P_POLICY: {"policy-name": pol}},
                              old=rm_entry)], P_DHCP_TO))
        # unset_sess
        out.append(("cry_unset_session_lifetime", v,
                    f"Remove the session-lifetime from ikev2 "
                    f"authorization policy {pol}. Change nothing "
                    f"else.",
                    _pol1({"policy-name": pol,
                           "session-lifetime": var["sess"][0]}),
                    _pol1({"policy-name": pol}),
                    [V4._edit(P_SESS, "unset", P_POLICY,
                              {"policy-name": pol}, pol_e,
                              old=var["sess"][0])], P_SESS))
    return out


TRAIN_VARIANTS = [
    {"pol": POL_CORE, "pol_keep": POL_EDGE, "new_pol": "POL-NEW-A",
     "ike_sa": (100, 5000), "holdtime": (5000, 60000),
     "clport": (4500, 8443), "m_ol": (75, 60),
     "s_hello": (1000, 5000), "dpd": (60, 300),
     "dpdq": ("periodic", "on-demand"), "fragmtu": (576, 1400),
     "cookie": (100, 500), "natkeep": (60, 300),
     "sess": ("3600", "7200"), "dhcp_to": (10, 20),
     "v6prefix": (64, 48), "dnsp": ("10.1.1.1", "10.1.1.9")},
    {"pol": POL_EDGE, "pol_keep": POL_CORE, "new_pol": "POL-NEW-B",
     "ike_sa": (5000, 0), "holdtime": (60000, 100),
     "clport": (8443, 1), "m_ol": (60, 99),
     "s_hello": (5000, 100), "dpd": (300, 10),
     "dpdq": ("on-demand", "periodic"), "fragmtu": (1400, 68),
     "cookie": (500, 0), "natkeep": (300, 5),
     "sess": ("7200", "120"), "dhcp_to": (20, 4),
     "v6prefix": (48, 128), "dnsp": ("10.1.1.9", "192.168.1.1")},
    {"pol": POL_CORE, "pol_keep": POL_EDGE, "new_pol": "POL-NEW-C",
     "ike_sa": (0, 99999), "holdtime": (100, 120000),
     "clport": (1, 65535), "m_ol": (50, 99),
     "s_hello": (100, 30000), "dpd": (10, 3600),
     "dpdq": ("periodic", "on-demand"), "fragmtu": (68, 1500),
     "cookie": (0, 1000), "natkeep": (5, 3600),
     "sess": ("120", "25920000"), "dhcp_to": (4, 30),
     "v6prefix": (1, 128), "dnsp": ("192.168.1.1", "10.2.2.2")},
    {"pol": POL_EDGE, "pol_keep": POL_CORE, "new_pol": "POL-NEW-D",
     "ike_sa": (99999, 100), "holdtime": (120000, 5000),
     "clport": (65535, 4500), "m_ol": (99, 75),
     "s_hello": (30000, 1000), "dpd": (3600, 60),
     "dpdq": ("on-demand", "periodic"), "fragmtu": (1500, 576),
     "cookie": (1000, 100), "natkeep": (3600, 60),
     "sess": ("25920000", "3600"), "dhcp_to": (30, 10),
     "v6prefix": (128, 64), "dnsp": ("10.2.2.2", "10.1.1.1")},
]

HOLDOUT_VARIANTS = [
    {"pol": POL_HO, "pol_keep": POL_HO_KEEP,
     "new_pol": "POL-HOLDOUT-NEW",
     "ike_sa": (4242, 7777), "holdtime": (4242, 8888),
     "clport": (4242, 9999), "m_ol": (66, 77),
     "s_hello": (4242, 7777), "dpd": (42, 142),
     "dpdq": ("periodic", "on-demand"), "fragmtu": (1000, 1200),
     "cookie": (42, 142), "natkeep": (42, 142),
     "sess": ("424242", "777777"), "dhcp_to": (17, 27),
     "v6prefix": (96, 80), "dnsp": ("10.99.0.1", "10.99.0.9")},
]


# ------------------------------------------------------------ batches
def gen_iv(force: bool = False) -> dict:
    if not batch_guard("iv_crypto", force):
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    records = []
    for cls, label, state, intended, violated, node, path in \
            _crypto_iv_cases_train():
        rid = f"V28-IV-{len(records) + 1:04d}"
        records.append(_iv_rec28(
            rid, cls, label, state, intended, violated, node, path,
            facts, revs, f"iv28:{cls}", "iv28",
            "template_instance_v28"))
    kept, drops = V4.validate4(records, "iv28")
    kept, n_dedup = dedupe(kept, all_prompts(
        exclude=PARTS / "iv_crypto.jsonl"))
    assert_train_clean(kept, "iv_crypto")
    assign_splits(kept, quota=12)
    write_part("iv_crypto", kept)
    return report("iv_crypto", {
        "generated": len(records), "yangson_drops": drops,
        "deduped": n_dedup, "final": len(kept),
        "verdicts": dict(Counter(
            r["fact"]["intended_verdict"] for r in kept)),
        "splits": dict(Counter(r["split"] for r in kept))})


def gen_srte(force: bool = False) -> dict:
    if not batch_guard("srte_crypto", force):
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    records = []
    for template, variant, sentence, before, after, edits, edited in \
            _crypto_scenarios(TRAIN_VARIANTS):
        sr, te = _srte_pair28(
            f"V28-SR-{len(records) + 1:04d}",
            f"V28-TE-{len(records) + 2:04d}",
            template, variant, sentence, before, after, edits,
            edited, facts, revs, "srte28",
            "template_instance_v28", "scen28")
        records += [sr, te]
    kept, drops = V4.validate4(records, "srte28",
                               applier=V4.apply_edit)
    kept, n_dedup = dedupe(kept, all_prompts(
        exclude=PARTS / "srte_crypto.jsonl"))
    assert_train_clean(kept, "srte_crypto")
    assign_splits(kept, quota=10)
    write_part("srte_crypto", kept)
    return report("srte_crypto", {
        "generated": len(records), "yangson_drops": drops,
        "deduped": n_dedup, "final": len(kept),
        "families": dict(Counter(r["family"] for r in kept)),
        "splits": dict(Counter(r["split"] for r in kept))})


# ------------------------------------------------------------ holdout-v28
def gen_holdout(force: bool = False) -> dict:
    if HOLDOUT_FILE.exists() and not force:
        print(f"holdout: file exists "
              f"({len(load_jsonl(HOLDOUT_FILE))} records) — skipping")
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    out: list[dict] = []

    iv_recs = []
    for cls, label, state, intended, violated, node, path in \
            _crypto_iv_cases_holdout():
        rid = f"V28-HIV-{len(iv_recs) + 1:03d}"
        r = _iv_rec28(rid, cls, label, state, intended, violated,
                      node, path, facts, revs, f"hiv28:{cls}",
                      "iv28_holdout", "template_instance_v28_holdout")
        r["split"] = "held_out_v28"
        iv_recs.append(r)
    iv_kept, iv_drops = V4.validate4(iv_recs, "iv28_holdout")

    srte_recs = []
    for template, variant, sentence, before, after, edits, edited in \
            _crypto_scenarios(HOLDOUT_VARIANTS):
        sr, te = _srte_pair28(
            f"V28-HSR-{len(srte_recs) + 1:03d}",
            f"V28-HTE-{len(srte_recs) + 2:03d}",
            template, variant, sentence, before, after, edits,
            edited, facts, revs, "srte28_holdout",
            "template_instance_v28_holdout", "hscen28")
        for r in (sr, te):
            r["split"] = "held_out_v28"
        srte_recs += [sr, te]
    srte_kept, srte_drops = V4.validate4(
        srte_recs, "srte28_holdout", applier=V4.apply_edit)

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
PART_NAMES = ("iv_crypto", "srte_crypto")


def gen_finalize() -> dict:
    import subprocess
    parts = {}
    for name in PART_NAMES:
        p = PARTS / f"{name}.jsonl"
        if not p.exists():
            raise SystemExit(f"missing part file {p}")
        parts[name] = load_jsonl(p)
    all_v28 = [r for name in PART_NAMES for r in parts[name]]
    ids = [r["id"] for r in all_v28]
    if len(ids) != len(set(ids)):
        raise SystemExit("duplicate record ids across v28 parts")
    train_add = sorted((r for r in all_v28 if r["split"] == "train"),
                       key=lambda r: r["id"])
    dev_add = sorted((r for r in all_v28 if r["split"] == "dev"),
                     key=lambda r: r["id"])
    for fname, recs in (("train_v28_additions.jsonl", train_add),
                        ("dev_v28_additions.jsonl", dev_add)):
        (CORPUS / fname).write_text(
            "".join(json.dumps(r) + "\n" for r in recs))
    holdout = load_jsonl(HOLDOUT_FILE)

    def coverage(files, out_name):
        cov_out = Path(f"/tmp/v28cov/{out_name}")
        cov_out.parent.mkdir(parents=True, exist_ok=True)
        cmd = [sys.executable, str(HERE / "v3_coverage.py"),
               "--cache", str(V4.COV_CACHE),
               "--files"] + [str(f) for f in files] + \
              ["--out", str(cov_out)]
        subprocess.run(cmd, check=True, capture_output=True,
                       text=True)
        return json.loads(cov_out.read_text())

    base_files = [CORPUS / "train_v3_combined.jsonl"]
    for n in range(4, 28):
        base_files += [CORPUS / f"train_v{n}_additions.jsonl",
                       CORPUS / f"dev_v{n}_additions.jsonl"]
    before = coverage(base_files, "before28.json")
    after = coverage(base_files + [CORPUS / "train_v28_additions.jsonl",
                                   CORPUS / "dev_v28_additions.jsonl"],
                     "after28.json")
    addendum = {
        "corpus": "v28 additions (tranche 26, DEPTH, IV + SR/TE, "
                  "crypto only; train/dev only; benchmark v1, "
                  "corpora v1-v27 and holdouts v3-v27 frozen, "
                  "untouched; no new combined file — the v3 "
                  "combined train remains the checkpoint)",
        "generator": "gen_corpus_v28.py",
        "plan": "yang-learn/CORPUS_V28_PLAN.md",
        "build_log": "yang-learn/corpus/BUILD_V28_LOG.md",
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
        "held_out_v28": {
            "total": len(holdout),
            "by_family": dict(Counter(
                r["family"] for r in holdout)),
            "file": "holdout_v28.jsonl",
            "overlap": "zero prompts shared with any v1-v28 "
                       "train/dev file, holdout-v3..v27 or "
                       "benchmark v1 (gated in-generator; "
                       "independently verified by "
                       "verify_v28_holdout.py)"},
        "coverage_strict": {
            "rule": "v3_coverage.py direct-evidence accounting",
            "denominator_raw": 154052,
            "denominator_normalized": 68248,
            "before_v28_raw": before["covered_strict_count"],
            "before_v28_normalized":
                before["covered_strict_normalized"],
            "with_v28_additions_raw": after["covered_strict_count"],
            "with_v28_additions_normalized":
                after["covered_strict_normalized"],
            "goal_raw_50pct": 77026},
        "tokens": {
            "note": "not computed in this build (same as v4-v27): "
                    "the Qwen tokenizer file used for v3 counts no "
                    "longer exists on this VM; record counts and "
                    "coverage are the reported metrics"},
        "validation": "verdicts via yangson against the scoped "
                      "library (unmodified) for every IV/SR/TE "
                      "record; SR/TE additionally apply-checked "
                      "with the v4 transparent-path applier; every "
                      "batch independently verified by fresh "
                      "checker code (verify_v28_holdout.py, "
                      "verify_v28_iv.py, verify_v28_srte.py); all "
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
            "RS was also skipped in v28: crypto RS profiles need "
            "new declarative predicate design (plan §3)."]}
    (CORPUS / "manifest_v28_addendum.json").write_text(
        json.dumps(addendum, indent=1))
    return report("finalize", {
        "train_additions": len(train_add),
        "dev_additions": len(dev_add),
        "holdout_v28": len(holdout),
        "coverage_before": [before["covered_strict_count"],
                            before["covered_strict_normalized"]],
        "coverage_after": [after["covered_strict_count"],
                           after["covered_strict_normalized"]]})


BATCHES = {"holdout": gen_holdout, "iv_crypto": gen_iv,
           "srte_crypto": gen_srte}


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
