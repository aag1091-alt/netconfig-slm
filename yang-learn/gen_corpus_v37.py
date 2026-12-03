#!/usr/bin/env python3
"""Corpus v37 generator — DEPTH tranche 35 (IV + SR/TE, crypto
rest-of-tree).

Plan: yang-learn/CORPUS_V37_PLAN.md. Corpus v1–v36 files are
FROZEN: this file never writes to any earlier corpus file. New
artifacts only: corpus/parts_v37/*.jsonl, corpus/instances_v37/,
corpus/holdout_v37.jsonl, corpus/train_v37_additions.jsonl,
corpus/dev_v37_additions.jsonl, corpus/manifest_v37_addendum.json.

Facts ONLY from pyang (wide load, via gen_corpus_v4.wide_facts);
verdicts ONLY from yangson against the scoped library
(scoped-library.json, unmodified — blocker B1 stands: BGP/RIP are
PM-only). Intended labels yangson disagrees with are DROPPED,
never relabeled. Holdout-v37 reservations (plan §2) are fixed in
this file's constants and the holdout is generated BEFORE train
parts.

Encoding (plan §1): /native/crypto children are QUALIFIED
Cisco-IOS-XE-crypto: members, descendants unqualified; uint64
values in JSON string form. States are built from the facts'
transparent paths with the cached pyang list-key map.
"""
from __future__ import annotations

import copy
import json
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "coverage"))
import gen_corpus_v4 as V4          # noqa: E402

CORPUS = HERE / "corpus"
PARTS = CORPUS / "parts_v37"
INST = CORPUS / "instances_v37"
HOLDOUT_FILE = CORPUS / "holdout_v37.jsonl"
ROOT = V4.ROOT
MODEL = V4.MODEL
V4.INST = INST  # validate4 writes instance files under instances_v37

load_jsonl = V4.load_jsonl
LK = V4._list_keys()


def prior_files() -> list[Path]:
    files = [p for p in sorted(CORPUS.glob("*.jsonl"))
             if "_v37_" not in p.name and p.name != "holdout_v37.jsonl"]
    for d in sorted(CORPUS.glob("parts_v*")):
        if d.name != "parts_v37":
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
def _names(stem, ho=False):
    return f"{stem}-HOLDOUT" if ho else f"{stem}-CORE"


def make_ctx(i: int = 0, ho: bool = False) -> dict:
    if ho:
        return {"prof": "IPSEC-HOLDOUT", "prof_keep": "IPSEC-HOLDOUT-KEEP",
                "prof_new": "IPSEC-HOLDOUT-NEW",
                "polnum": 99, "grp": "IKEGRP-HOLDOUT",
                "isaprof": "ISAPROF-HOLDOUT",
                "dm": "DMAP-HOLDOUT", "dmseq": 99,
                "dm_keep": "DMAP-HOLDOUT-KEEP", "dm_keepseq": 98,
                "dm_new": "DMAP-HOLDOUT-NEW", "dm_newseq": 97,
                "sslauth": "SSLAUTH-HOLDOUT", "sslprof": "SSLPROF-HOLDOUT",
                "pkisrv": "PKISRV-HOLDOUT", "tp": "TP-HOLDOUT",
                "token": "TOKEN-HOLDOUT", "gdoi": "GDOI-HOLDOUT",
                "map": "MAP-HOLDOUT", "mapseq": 99}
    stems = ("CORE", "EDGE", "CORE", "EDGE")
    s = stems[i]
    return {"prof": f"IPSEC-{s}",
            "prof_keep": f"IPSEC-{'EDGE' if s == 'CORE' else 'CORE'}",
            "prof_new": f"IPSEC-NEW-{'ABCD'[i]}",
            "polnum": (10, 20, 30, 40)[i], "grp": f"IKEGRP-{s}",
            "isaprof": f"ISAPROF-{s}",
            "dm": f"DMAP-{s}", "dmseq": (10, 20, 30, 40)[i],
            "dm_keep": f"DMAP-{'EDGE' if s == 'CORE' else 'CORE'}",
            "dm_keepseq": (20, 10, 40, 30)[i],
            "dm_new": f"DMAP-NEW-{'ABCD'[i]}",
            "dm_newseq": (50, 60, 70, 80)[i],
            "sslauth": f"SSLAUTH-{s}", "sslprof": f"SSLPROF-{s}",
            "pkisrv": f"PKISRV-{s}", "tp": f"TP-{s}",
            "token": f"TOKEN-{s}", "gdoi": f"GDOI-{s}",
            "map": f"MAP-{s}", "mapseq": (10, 20, 30, 40)[i]}


TRAIN_CTX = make_ctx(0)
HOLDOUT_CTX = make_ctx(0, ho=True)
HOLDOUT_MARKERS = ("HOLDOUT",)

# list transp path -> ctx field(s) for its key leaves
LIST_CTX = {
    "/native/crypto/ipsec/profile": {"name": "prof"},
    "/native/crypto/isakmp/policy": {"number": "polnum"},
    "/native/crypto/isakmp/client/configuration/group": {"name": "grp"},
    "/native/crypto/isakmp/profile": {"name": "isaprof"},
    "/native/crypto/dynamic-map": {"name": "dm", "sequence": "dmseq"},
    "/native/crypto/ssl/ssl-authorization/policy": {"name": "sslauth"},
    "/native/crypto/ssl/ssl-profile": {"name": "sslprof"},
    "/native/crypto/pki/server": {"name": "pkisrv"},
    "/native/crypto/pki/trustpoint": {"id": "tp"},
    "/native/crypto/pki/token/token-name": {"name": "token"},
    "/native/crypto/gdoi/group": {"name": "gdoi"},
    "/native/crypto/map/ipv6/map-seq/map": {"name": "map", "seq": "mapseq"},
}


def assert_train_clean(records, where: str) -> None:
    for r in records:
        blob = r["prompt"] + r["completion"]
        for marker in HOLDOUT_MARKERS:
            if marker in blob:
                raise SystemExit(
                    f"{where}: record {r['id']} uses holdout "
                    f"marker {marker}")


# ------------------------------------------------------------ state builder
def _qualify(state: dict) -> dict:
    cry = state[ROOT].get("crypto", {})
    state[ROOT]["crypto"] = {
        ("Cisco-IOS-XE-crypto:" + k if ":" not in k else k): v
        for k, v in cry.items()}
    return state


def _build(transp: str, value, ctx: dict) -> dict:
    """State holding `value` at transparent path `transp`, with
    list entries keyed from ctx (LIST_CTX). A leaf that IS a list
    key overrides the ctx key value."""
    segs = [s for s in transp.split("/") if s]

    def node(i):
        acc = "/" + "/".join(segs[:i + 1])
        if i == len(segs) - 1:
            return value
        child = node(i + 1)
        if acc in LK:
            entry = {k: ctx[f] for k, f in LIST_CTX[acc].items()}
            nxt = segs[i + 1]
            entry[nxt] = child
            return [entry]
        return {segs[i + 1]: child}

    return _qualify({ROOT: node(0)})


def _build_list(list_transp: str, entries: list, ctx: dict) -> dict:
    """State whose list at `list_transp` holds exactly `entries`."""
    segs = [s for s in list_transp.split("/") if s]

    def node(i):
        acc = "/" + "/".join(segs[:i + 1])
        if acc == list_transp:
            return entries
        child = node(i + 1)
        if acc in LK:
            entry = {k: ctx[f] for k, f in LIST_CTX[acc].items()}
            entry[segs[i + 1]] = child
            return [entry]
        return {segs[i + 1]: child}

    return _qualify({ROOT: node(0)})


def _merge(a, b):
    """Deep-merge state b into a (companion leaves). Lists merge
    by matching scalar key leaves."""
    if isinstance(a, dict) and isinstance(b, dict):
        out = dict(a)
        for k, v in b.items():
            out[k] = _merge(out[k], v) if k in out else copy.deepcopy(v)
        return out
    if isinstance(a, list) and isinstance(b, list):
        out = copy.deepcopy(a)
        for entry in b:
            match = None
            for cand in out:
                if isinstance(cand, dict) and isinstance(entry, dict):
                    scalars = {k: v for k, v in entry.items()
                               if not isinstance(v, (dict, list))}
                    if scalars and all(cand.get(k) == v
                                        for k, v in scalars.items()
                                        if k in cand):
                        match = cand
                        break
            if match is None:
                out.append(copy.deepcopy(entry))
            else:
                merged = _merge(match, entry)
                out[out.index(match)] = merged
        return out
    return copy.deepcopy(b)


def _with_companion(state, comp_transp, comp_value, ctx):
    return _merge(state, _build(comp_transp, comp_value, ctx))


def _pretty(state) -> str:
    return json.dumps(state, indent=1)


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


def _iv_rec37(rid, cls, label, state, intended, violated, expected_node,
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
                 "instance_file": (f"instances_v37/{inst_subdir}/"
                                   f"{rid}-inst.json"),
                 "path": path},
        "source": _src_for(path, facts, revs),
        "validation": None,
        "_instance": state}


# Range classes probed GO in plan §1.
# (cls, transp, node, noun, type_text, train_bad, train_valid,
#  holdout_bad, holdout_valid, companion_transp, companion_value,
#  key_ctx_field or None)
_FRAG = "/native/crypto/ipsec/fragmentation"
RANGE_SPECS = [
    ("crypto2_ipsec_retry_range",
     "/native/crypto/ipsec/optional/retry", "/retry}",
     "ipsec optional retry", "uint32 range 60..86400",
     (59, 86401), (60, 86400, 3600, 7200), (86402,), (4242,),
     _FRAG, "before-encryption", None),
    ("crypto2_ipsec_sa_idle_range",
     "/native/crypto/ipsec/security-association/idle-time",
     "/idle-time}", "ipsec security-association idle-time",
     "uint32 range 60..86400",
     (59, 86401), (60, 86400, 3600, 7200), (86402,), (4242,),
     _FRAG, "before-encryption", None),
    ("crypto2_ipsec_sa_lifetime_range",
     "/native/crypto/ipsec/security-association/lifetime/seconds",
     "/seconds}", "ipsec security-association lifetime seconds",
     "uint64 range 120..86400",
     ("119", "86401"), ("120", "86400", "3600", "7200"),
     ("100",), ("42424",), _FRAG, "before-encryption", None),
    ("crypto2_ipsec_profile_limit_range",
     "/native/crypto/ipsec/profile/set/security-policy/limit",
     "/limit}", "ipsec profile security-policy limit",
     "uint32 range 0..50000",
     (50001,), (0, 50000, 1000, 25000), (50002,), (4242,),
     "/native/crypto/ipsec/profile/set/security-association/dfbit",
     "clear", None),
    ("crypto2_ipsec_profile_rr_distance_range",
     "/native/crypto/ipsec/profile/set/reverse-route/distance",
     "/distance}", "ipsec profile reverse-route distance",
     "uint8 range 1..255",
     (0, 256), (1, 255, 100, 200), (257,), (42,),
     "/native/crypto/ipsec/profile/set/security-association/dfbit",
     "clear", None),
    ("crypto2_isakmp_keepalive_number_range",
     "/native/crypto/isakmp/keepalive/number", "/number}",
     "isakmp keepalive number", "uint16 range 10..3600",
     (9, 3601), (10, 3600, 60, 300), (8,), (42,),
     "/native/crypto/isakmp/identity", "hostname", None),
    ("crypto2_isakmp_policy_lifetime_range",
     "/native/crypto/isakmp/policy/lifetime", "/lifetime}",
     "isakmp policy lifetime", "uint32 range 60..86400",
     (59, 86401), (60, 86400, 3600, 7200), (58,), (4242,),
     "/native/crypto/isakmp/policy/hash", "sha256", None),
    ("crypto2_isakmp_group_dhcp_timeout_range",
     "/native/crypto/isakmp/client/configuration/group/dhcp/timeout",
     "/timeout}", "isakmp client group dhcp timeout",
     "uint8 range 4..30",
     (3, 31), (4, 30, 10, 20), (32,), (17,),
     "/native/crypto/isakmp/client/configuration/group/route-metric",
     100, None),
    ("crypto2_isakmp_group_max_users_range",
     "/native/crypto/isakmp/client/configuration/group/max-users",
     "/max-users}", "isakmp client group max-users",
     "uint32 range 1..5000",
     (0, 5001), (1, 5000, 100, 500), (5002,), (4242,),
     "/native/crypto/isakmp/client/configuration/group/route-metric",
     100, None),
    ("crypto2_isakmp_profile_qos_group_range",
     "/native/crypto/isakmp/profile/qos-group", "/qos-group}",
     "isakmp profile qos-group", "uint16 range 1..1023",
     (0, 1024), (1, 1023, 100, 500), (1025,), (242,),
     "/native/crypto/isakmp/profile/keepalive/number", 60, None),
    ("crypto2_dm_rr_distance_range",
     "/native/crypto/dynamic-map/set/reverse-route/distance",
     "/distance}", "dynamic-map reverse-route distance",
     "uint8 range 1..255",
     (0, 256), (1, 255, 100, 200), (257,), (42,),
     "/native/crypto/dynamic-map/set/ip/direction", "in", None),
    ("crypto2_dm_sa_idle_range",
     "/native/crypto/dynamic-map/set/security-association/"
     "idle-time-container/idle-time",
     "/idle-time}", "dynamic-map security-association idle-time",
     "uint32 range 60..86400",
     (59, 86401), (60, 86400, 3600, 7200), (86402,), (4242,),
     "/native/crypto/dynamic-map/set/ip/direction", "in", None),
    ("crypto2_dm_sa_lifetime_range",
     "/native/crypto/dynamic-map/set/security-association/"
     "lifetime/seconds",
     "/seconds}", "dynamic-map security-association lifetime "
     "seconds", "uint64 range 120..2592000",
     ("119", "2592001"), ("120", "2592000", "3600", "7200"),
     ("100",), ("424242",),
     "/native/crypto/dynamic-map/set/ip/direction", "in", None),
    ("crypto2_dm_sequence_key_range",
     "/native/crypto/dynamic-map/sequence", "/sequence}",
     "dynamic-map sequence", "uint16 range 1..65535",
     (0, 65536), (1, 65535, 10, 20), (65537,), (99,),
     "/native/crypto/dynamic-map/set/ip/direction", "in", "dmseq"),
    ("crypto2_ssl_diag_error_range",
     "/native/crypto/ssl/diagnose/error", "/error}",
     "ssl diagnose error", "uint16 range 1..1000",
     (0, 1001), (1, 1000, 5, 500), (1002,), (42,),
     "/native/crypto/ssl/ssl-authorization/policy/keepalive", 60,
     None),
    ("crypto2_sslauth_dpd_client_range",
     "/native/crypto/ssl/ssl-authorization/policy/dpd-interval/"
     "client", "/client}", "ssl authorization policy dpd-interval "
     "client", "uint16 range 5..3600",
     (4, 3601), (5, 3600, 60, 300), (3,), (42,),
     "/native/crypto/ssl/ssl-authorization/policy/dpd-interval/"
     "server", 60, None),
    ("crypto2_sslauth_keepalive_range",
     "/native/crypto/ssl/ssl-authorization/policy/keepalive",
     "/keepalive}", "ssl authorization policy keepalive",
     "uint32 range 10..600",
     (9, 601), (10, 600, 60, 300), (8,), (42,),
     "/native/crypto/ssl/ssl-authorization/policy/dpd-interval/"
     "server", 60, None),
    ("crypto2_sslauth_mtu_range",
     "/native/crypto/ssl/ssl-authorization/policy/mtu", "/mtu}",
     "ssl authorization policy mtu", "uint32 range 576..1406",
     (575, 1407), (576, 1406, 1000, 1200), (574,), (700,),
     "/native/crypto/ssl/ssl-authorization/policy/dpd-interval/"
     "server", 60, None),
    ("crypto2_sslauth_timeout_session_range",
     "/native/crypto/ssl/ssl-authorization/policy/timeout/session",
     "/session}", "ssl authorization policy timeout session",
     "uint32 range 1..1209600",
     (0, 1209601), (1, 1209600, 3600, 86400), (1209602,), (4242,),
     "/native/crypto/ssl/ssl-authorization/policy/dpd-interval/"
     "server", 60, None),
    ("crypto2_sslprof_max_users_range",
     "/native/crypto/ssl/ssl-profile/max-users", "/max-users}",
     "ssl profile max-users", "uint16 range 1..10000",
     (0, 10001), (1, 10000, 100, 500), (10002,), (4242,),
     "/native/crypto/ssl/ssl-profile/virtual-template", 10, None),
    ("crypto2_pki_server_lifetime_days_range",
     "/native/crypto/pki/server/lifetime/days", "/days}",
     "pki server lifetime days", "uint16 range 0..7305",
     (7306,), (0, 7305, 365, 90), (7307,), (424,),
     "/native/crypto/pki/server/hash", "sha256", None),
    ("crypto2_pki_crl_cache_size_range",
     "/native/crypto/pki/crl/cache/size", "/size}",
     "pki crl cache size", "uint32 range 0..131072",
     (131073,), (0, 131072, 1024, 4096), (131074,), (4242,),
     "/native/crypto/pki/crl/download/schedule/retries/number", 3,
     None),
    ("crypto2_pki_tp_retry_count_range",
     "/native/crypto/pki/trustpoint/enrollment/retry/count",
     "/count}", "pki trustpoint enrollment retry count",
     "uint8 range 1..100",
     (0, 101), (1, 100, 3, 10), (102,), (42,),
     "/native/crypto/pki/trustpoint/hash", "sha256", None),
    ("crypto2_pki_tp_proxy_port_range",
     "/native/crypto/pki/trustpoint/http-proxy/port", "/port}",
     "pki trustpoint http-proxy port", "uint16 range 1..10000",
     (0, 10001), (1, 10000, 8080, 3128), (10002,), (4242,),
     "/native/crypto/pki/trustpoint/hash", "sha256", None),
    ("crypto2_pki_token_timeout_range",
     "/native/crypto/pki/token/token-name/removal/timeout",
     "/timeout}", "pki token removal timeout",
     "uint16 range 0..480",
     (481,), (0, 480, 60, 120), (482,), (42,),
     "/native/crypto/pki/crl/cache/size", 1024, None),
    ("crypto2_gdoi_recovery_interval_range",
     "/native/crypto/gdoi/group/client/recovery-check/interval",
     "/interval}", "gdoi group client recovery-check interval",
     "uint16 range 100..1000",
     (99, 1001), (100, 1000, 500, 250), (98,), (424,),
     "/native/crypto/gdoi/group/client/transport-encrypt-key",
     "group-key", None),
    ("crypto2_gdoi_rekey_seconds_range",
     "/native/crypto/gdoi/group/server/local/rekey/lifetime/"
     "seconds", "/seconds}", "gdoi group rekey lifetime seconds",
     "uint64 range 300..2592000",
     ("299", "2592001"), ("300", "2592000", "3600", "7200"),
     ("298",), ("424242",),
     "/native/crypto/gdoi/group/client/transport-encrypt-key",
     "group-key", None),
    ("crypto2_gdoi_redund_pdu_range",
     "/native/crypto/gdoi/group/server/local/redundancy/protocol/"
     "pdu", "/pdu}", "gdoi group redundancy protocol pdu",
     "uint32 range 1..65000",
     (0, 65001), (1, 65000, 100, 1000), (65002,), (4242,),
     "/native/crypto/gdoi/group/client/transport-encrypt-key",
     "group-key", None),
    ("crypto2_gdoi_d3p_msec_range",
     "/native/crypto/gdoi/group/server/local/sa/d3p/window/msec",
     "/msec}", "gdoi group sa d3p window msec",
     "uint32 range 1000..100000",
     (999, 100001), (1000, 100000, 5000, 10000), (998,), (4242,),
     "/native/crypto/gdoi/group/client/transport-encrypt-key",
     "group-key", None),
    ("crypto2_map_seq_key_range",
     "/native/crypto/map/ipv6/map-seq/map/seq", "/seq}",
     "crypto map seq", "uint32 range 1..65535",
     (0, 65536), (1, 65535, 10, 20), (65537,), (99,),
     "/native/crypto/map/ipv6/map-seq/map/set/reverse-route/"
     "distance", 100, "mapseq"),
]


def _range_cases(spec, bad_values, valid_values, ctx, companion=False):
    cls, transp, node, noun, ttext = spec[:5]
    comp_transp, comp_value, key_field = spec[9], spec[10], spec[11]
    cases = []
    for bad in bad_values:
        state = _build(transp, bad, ctx)
        if companion:
            cctx = dict(ctx)
            if key_field:
                cctx[key_field] = bad
            state = _with_companion(state, comp_transp, comp_value,
                                    cctx)
        cases.append((cls, f"crypto with {noun} {bad}", state,
                      "invalid",
                      f"{noun} is {ttext}; {bad} is outside "
                      f"the range", node, transp))
    for good in valid_values:
        cases.append((cls, f"crypto with {noun} {good}",
                      _build(transp, good, ctx), "valid", None,
                      node, transp))
    return cases


# ------------------------------------------------------------ specials
# Enum / pattern classes: (cls, transp, node, noun, members_text,
# train_pairs, holdout_pair) — each pair is (ctx, bad, good) for
# bad/good variants built in _special_cases.
def _enum_pair(cls, transp, node, noun, members, ctx, bad, good,
               kind="enumeration"):
    bad_state = _build(transp, bad, ctx)
    good_state = _build(transp, good, ctx)
    if kind == "enumeration":
        violated = (f"{noun} is an enumeration {{{members}}}; "
                    f"'{bad}' is not a member")
    else:
        violated = (f"{noun} must be an inet:ipv4-address value; "
                    f"'{bad}' does not match the pattern")
    return [
        (cls, f"crypto with {noun} {bad}", bad_state, "invalid",
         violated, node, transp),
        (cls, f"crypto with {noun} {good}", good_state, "valid",
         None, node, transp)]


def _special_cases(ctx_core, ctx_edge, holdout=False):
    cases = []
    if holdout:
        pairs = [(HOLDOUT_CTX,)]
        prof, prof2 = HOLDOUT_CTX["prof"], None
    else:
        pairs = [(ctx_core,), (ctx_edge,)]
    # ipsec df-bit enum (holdout: good "copy" is unused by train;
    # the bad state carries a nat-transparency companion so it
    # stays disjoint from the train bad state — the class has no
    # list name to reserve)
    for (ctx,), bad, good in zip(pairs, ("bogus", "always"),
                                  ("clear", "set")) if not holdout \
            else [(pairs[0], "bogus", "copy")]:
        pair = _enum_pair(
            "crypto2_ipsec_dfbit_enum",
            "/native/crypto/ipsec/df-bit", "/df-bit}",
            "ipsec df-bit", "clear, copy, set", ctx, bad, good)
        if holdout:
            pair[0] = (pair[0][0], pair[0][1],
                       _with_companion(
                           pair[0][2],
                           "/native/crypto/ipsec/nat-transparency",
                           "udp-encapsulation", ctx)) + pair[0][3:]
        cases += pair
    # ipsec fragmentation enum (holdout: both states carry a
    # df-bit companion — both enum members are train valids)
    for (ctx,), bad, good in zip(pairs, ("bogus", "always"),
                                  ("before-encryption",
                                   "after-encryption")) if not holdout \
            else [(pairs[0], "bogus", "before-encryption")]:
        pair = _enum_pair(
            "crypto2_ipsec_fragmentation_enum",
            "/native/crypto/ipsec/fragmentation", "/fragmentation}",
            "ipsec fragmentation",
            "after-encryption, before-encryption", ctx, bad, good)
        if holdout:
            pair = [(c[0], c[1],
                     _with_companion(
                         c[2], "/native/crypto/ipsec/df-bit",
                         "copy", ctx)) + c[3:] for c in pair]
        cases += pair
    # isakmp policy hash enum
    for (ctx,), bad, good in zip(pairs, ("bogus", "always"),
                                  ("sha256", "sha512")) if not holdout \
            else [(pairs[0], "bogus", "sha256")]:
        cases += _enum_pair(
            "crypto2_isakmp_policy_hash_enum",
            "/native/crypto/isakmp/policy/hash", "/hash}",
            "isakmp policy hash", "md5, sha, sha256, sha384, sha512",
            ctx, bad, good)
    # isakmp policy group enum (string form)
    for (ctx,), bad, good in zip(pairs, ("3", "7"),
                                  ("14", "5")) if not holdout \
            else [(pairs[0], "3", "14")]:
        cases += _enum_pair(
            "crypto2_isakmp_policy_group_enum",
            "/native/crypto/isakmp/policy/group", "/group}",
            "isakmp policy group", "1, 2, 5, 14, 15, 16, 19, 20, "
            "21, 24", ctx, bad, good)
    # isakmp policy authentication enum
    for (ctx,), bad, good in zip(pairs, ("bogus", "always"),
                                  ("pre-share", "rsa-sig")) \
            if not holdout else [(pairs[0], "bogus", "pre-share")]:
        cases += _enum_pair(
            "crypto2_isakmp_policy_auth_enum",
            "/native/crypto/isakmp/policy/authentication",
            "/authentication}", "isakmp policy authentication",
            "pre-share, rsa-encr, rsa-sig", ctx, bad, good)
    # isakmp group dns primary pattern
    dns_vals = (("999.1.1.1", "10.1.1.1"),
                ("10.256.1.1", "192.168.1.1")) if not holdout \
        else (("999.99.0.1", "10.99.0.1"),)
    for (ctx,), (bad, good) in zip(pairs, dns_vals):
        cases += _enum_pair(
            "crypto2_isakmp_group_dns_primary_pattern",
            "/native/crypto/isakmp/client/configuration/group/dns/"
            "primary", "/primary}", "isakmp client group dns "
            "primary", "", ctx, bad, good, kind="pattern")
    # isakmp group netmask pattern
    nm_vals = (("999.255.255.0", "255.255.255.0"),
               ("255.256.255.0", "255.255.0.0")) if not holdout \
        else (("999.255.255.0", "255.255.255.128"),)
    for (ctx,), (bad, good) in zip(pairs, nm_vals):
        cases += _enum_pair(
            "crypto2_isakmp_group_netmask_pattern",
            "/native/crypto/isakmp/client/configuration/group/"
            "netmask", "/netmask}", "isakmp client group netmask",
            "", ctx, bad, good, kind="pattern")
    # dynamic-map direction enum
    for (ctx,), bad, good in zip(pairs, ("bogus", "always"),
                                  ("in", "out")) if not holdout \
            else [(pairs[0], "bogus", "in")]:
        cases += _enum_pair(
            "crypto2_dm_dir_enum",
            "/native/crypto/dynamic-map/set/ip/direction",
            "/direction}", "dynamic-map ip direction", "in, out",
            ctx, bad, good)
    # dynamic-map pfs group enum
    for (ctx,), bad, good in zip(pairs, ("bogus", "group3"),
                                  ("group14", "group5")) \
            if not holdout else [(pairs[0], "bogus", "group14")]:
        cases += _enum_pair(
            "crypto2_dm_pfs_group_enum",
            "/native/crypto/dynamic-map/set/pfs/group", "/group}",
            "dynamic-map pfs group", "group1, group2, group5, "
            "group14, group15, group16, group19, group20, group21, "
            "group24", ctx, bad, good)
    # dynamic-map dfbit enum
    for (ctx,), bad, good in zip(pairs, ("bogus", "always"),
                                  ("clear", "set")) if not holdout \
            else [(pairs[0], "bogus", "clear")]:
        cases += _enum_pair(
            "crypto2_dm_dfbit_enum",
            "/native/crypto/dynamic-map/set/security-association/"
            "dfbit", "/dfbit}", "dynamic-map security-association "
            "dfbit", "clear, copy, set", ctx, bad, good)
    # ssl-auth dns primary pattern
    for (ctx,), (bad, good) in zip(pairs, dns_vals):
        cases += _enum_pair(
            "crypto2_sslauth_dns_primary_pattern",
            "/native/crypto/ssl/ssl-authorization/policy/dns/"
            "primary-address", "/primary-address}",
            "ssl authorization policy dns primary-address", "",
            ctx, bad, good, kind="pattern")
    # ssl-auth module enum
    for (ctx,), bad, good in zip(pairs, ("bogus", "always"),
                                  ("gina", "dart")) if not holdout \
            else [(pairs[0], "bogus", "gina")]:
        cases += _enum_pair(
            "crypto2_sslauth_module_enum",
            "/native/crypto/ssl/ssl-authorization/policy/module",
            "/module}", "ssl authorization policy module",
            "gina, dart", ctx, bad, good)
    # pki server hash enum
    for (ctx,), bad, good in zip(pairs, ("bogus", "always"),
                                  ("sha256", "sha512")) \
            if not holdout else [(pairs[0], "bogus", "sha256")]:
        cases += _enum_pair(
            "crypto2_pki_server_hash_enum",
            "/native/crypto/pki/server/hash", "/hash}",
            "pki server hash", "md5, sha1, sha256, sha384, sha512",
            ctx, bad, good)
    # pki trustpoint hash enum
    for (ctx,), bad, good in zip(pairs, ("bogus", "always"),
                                  ("sha256", "sha512")) \
            if not holdout else [(pairs[0], "bogus", "sha256")]:
        cases += _enum_pair(
            "crypto2_pki_tp_hash_enum",
            "/native/crypto/pki/trustpoint/hash", "/hash}",
            "pki trustpoint hash",
            "md5, sha1, sha256, sha384, sha512", ctx, bad, good)
    # gdoi identity ipv4 pattern
    for (ctx,), (bad, good) in zip(pairs, dns_vals):
        cases += _enum_pair(
            "crypto2_gdoi_identity_ipv4_pattern",
            "/native/crypto/gdoi/group/identity/address/ipv4",
            "/ipv4}", "gdoi group identity address ipv4", "",
            ctx, bad, good, kind="pattern")
    # gdoi transport-encrypt-key enum
    for (ctx,), bad, good in zip(pairs, ("bogus", "always"),
                                  ("group-key", "pair-wise-key")) \
            if not holdout else [(pairs[0], "bogus", "group-key")]:
        cases += _enum_pair(
            "crypto2_gdoi_tekey_enum",
            "/native/crypto/gdoi/group/client/"
            "transport-encrypt-key", "/transport-encrypt-key}",
            "gdoi group client transport-encrypt-key",
            "group-key, pair-wise-key", ctx, bad, good)
    cases += _dup_cases(holdout)
    return cases


# Duplicate-key classes: (cls, list_transp, key_path, noun,
# entry_builder) — entry_builder(ctx, variant) returns
# (dup_entries, distinct_entries, key_text).
def _dup_cases(holdout=False):
    cases = []

    def add(cls, list_transp, key_path, noun, dup_entries,
            distinct_entries, key_text):
        cases.append((cls, f"two {noun} entries both keyed "
                      f"{key_text}", _build_list(list_transp,
                                                 dup_entries,
                                                 DUP_CTX),
                      "invalid",
                      f"{noun} is a list keyed by {key_text}; two "
                      f"entries with the same key violate key "
                      f"uniqueness", "non-unique-key", key_path))
        cases.append((cls, f"{noun} entries with distinct keys "
                      f"({key_text} and a second key)",
                      _build_list(list_transp, distinct_entries,
                                  DUP_CTX),
                      "valid", None, "non-unique-key", key_path))

    if holdout:
        c = HOLDOUT_CTX
        specs = [
            ("crypto2_isakmp_policy_dup_key",
             "/native/crypto/isakmp/policy",
             "/native/crypto/isakmp/policy/number",
             "isakmp policy",
             [{"number": 99}, {"number": 99, "lifetime": 3600}],
             [{"number": 99}, {"number": 98, "lifetime": 3600}],
             "number 99"),
            ("crypto2_ipsec_profile_dup_key",
             "/native/crypto/ipsec/profile",
             "/native/crypto/ipsec/profile/name",
             "ipsec profile",
             [{"name": c["prof"]},
              {"name": c["prof"], "set": {"pfs": {"group": "group14"}}}],
             [{"name": c["prof"]},
              {"name": c["prof_keep"],
               "set": {"pfs": {"group": "group14"}}}],
             f"name {c['prof']}"),
            ("crypto2_dm_dup_key",
             "/native/crypto/dynamic-map",
             "/native/crypto/dynamic-map/name",
             "dynamic-map",
             [{"name": c["dm"], "sequence": 99},
              {"name": c["dm"], "sequence": 99,
               "set": {"ip": {"direction": "in"}}}],
             [{"name": c["dm"], "sequence": 99},
              {"name": c["dm"], "sequence": 98,
               "set": {"ip": {"direction": "in"}}}],
             f"(name, sequence) ({c['dm']}, 99)"),
            ("crypto2_sslauth_dup_key",
             "/native/crypto/ssl/ssl-authorization/policy",
             "/native/crypto/ssl/ssl-authorization/policy/name",
             "ssl authorization policy",
             [{"name": c["sslauth"]},
              {"name": c["sslauth"], "keepalive": 60}],
             [{"name": c["sslauth"]},
              {"name": "SSLAUTH-HOLDOUT-KEEP", "keepalive": 60}],
             f"name {c['sslauth']}"),
            ("crypto2_sslprof_dup_key",
             "/native/crypto/ssl/ssl-profile",
             "/native/crypto/ssl/ssl-profile/name",
             "ssl profile",
             [{"name": c["sslprof"]},
              {"name": c["sslprof"], "max-users": 100}],
             [{"name": c["sslprof"]},
              {"name": "SSLPROF-HOLDOUT-KEEP", "max-users": 100}],
             f"name {c['sslprof']}"),
            ("crypto2_pki_tp_dup_key",
             "/native/crypto/pki/trustpoint",
             "/native/crypto/pki/trustpoint/id",
             "pki trustpoint",
             [{"id": c["tp"]}, {"id": c["tp"], "hash": "sha256"}],
             [{"id": c["tp"]}, {"id": "TP-HOLDOUT-KEEP",
                                 "hash": "sha256"}],
             f"id {c['tp']}"),
            ("crypto2_gdoi_group_dup_key",
             "/native/crypto/gdoi/group",
             "/native/crypto/gdoi/group/name",
             "gdoi group",
             [{"name": c["gdoi"]}, {"name": c["gdoi"]}],
             [{"name": c["gdoi"]}, {"name": "GDOI-HOLDOUT-KEEP"}],
             f"name {c['gdoi']}"),
            ("crypto2_isakmp_group_dup_key",
             "/native/crypto/isakmp/client/configuration/group",
             "/native/crypto/isakmp/client/configuration/group/name",
             "isakmp client group",
             [{"name": c["grp"]},
              {"name": c["grp"], "max-logins": 5}],
             [{"name": c["grp"]},
              {"name": "IKEGRP-HOLDOUT-KEEP", "max-logins": 5}],
             f"name {c['grp']}"),
            ("crypto2_isakmp_profile_dup_key",
             "/native/crypto/isakmp/profile",
             "/native/crypto/isakmp/profile/name",
             "isakmp profile",
             [{"name": c["isaprof"]},
              {"name": c["isaprof"], "qos-group": 100}],
             [{"name": c["isaprof"]},
              {"name": "ISAPROF-HOLDOUT-KEEP", "qos-group": 100}],
             f"name {c['isaprof']}"),
            ("crypto2_map_dup_key",
             "/native/crypto/map/ipv6/map-seq/map",
             "/native/crypto/map/ipv6/map-seq/map/seq",
             "crypto map",
             [{"name": c["map"], "seq": 99},
              {"name": c["map"], "seq": 99}],
             [{"name": c["map"], "seq": 99},
              {"name": c["map"], "seq": 98}],
             f"(name, seq) ({c['map']}, 99)"),
        ]
        for cls, lt, kp, noun, dup, distinct, kt in specs:
            add(cls, lt, kp, noun, dup, distinct, kt)
        return cases

    c0, c1 = make_ctx(0), make_ctx(1)
    variants = [
        # (ctx for entry names, dup child, distinct second key)
        (c0, c1), (c1, c0)]
    specs = []
    for i, (ca, cb) in enumerate(variants):
        specs += [
            ("crypto2_isakmp_policy_dup_key",
             "/native/crypto/isakmp/policy",
             "/native/crypto/isakmp/policy/number",
             "isakmp policy",
             [{"number": ca["polnum"]},
              {"number": ca["polnum"], "lifetime": 3600}],
             [{"number": ca["polnum"]},
              {"number": cb["polnum"], "lifetime": 3600}],
             f"number {ca['polnum']}"),
            ("crypto2_ipsec_profile_dup_key",
             "/native/crypto/ipsec/profile",
             "/native/crypto/ipsec/profile/name",
             "ipsec profile",
             [{"name": ca["prof"]},
              {"name": ca["prof"],
               "set": {"pfs": {"group": "group14"}}}],
             [{"name": ca["prof"]},
              {"name": cb["prof"],
               "set": {"pfs": {"group": "group14"}}}],
             f"name {ca['prof']}"),
            ("crypto2_dm_dup_key",
             "/native/crypto/dynamic-map",
             "/native/crypto/dynamic-map/name",
             "dynamic-map",
             [{"name": ca["dm"], "sequence": ca["dmseq"]},
              {"name": ca["dm"], "sequence": ca["dmseq"],
               "set": {"ip": {"direction": "in"}}}],
             [{"name": ca["dm"], "sequence": ca["dmseq"]},
              {"name": ca["dm"], "sequence": cb["dmseq"],
               "set": {"ip": {"direction": "in"}}}],
             f"(name, sequence) ({ca['dm']}, {ca['dmseq']})"),
            ("crypto2_sslauth_dup_key",
             "/native/crypto/ssl/ssl-authorization/policy",
             "/native/crypto/ssl/ssl-authorization/policy/name",
             "ssl authorization policy",
             [{"name": ca["sslauth"]},
              {"name": ca["sslauth"], "keepalive": 60}],
             [{"name": ca["sslauth"]},
              {"name": cb["sslauth"], "keepalive": 60}],
             f"name {ca['sslauth']}"),
            ("crypto2_sslprof_dup_key",
             "/native/crypto/ssl/ssl-profile",
             "/native/crypto/ssl/ssl-profile/name",
             "ssl profile",
             [{"name": ca["sslprof"]},
              {"name": ca["sslprof"], "max-users": 100}],
             [{"name": ca["sslprof"]},
              {"name": cb["sslprof"], "max-users": 100}],
             f"name {ca['sslprof']}"),
            ("crypto2_pki_tp_dup_key",
             "/native/crypto/pki/trustpoint",
             "/native/crypto/pki/trustpoint/id",
             "pki trustpoint",
             [{"id": ca["tp"]}, {"id": ca["tp"], "hash": "sha256"}],
             [{"id": ca["tp"]}, {"id": cb["tp"], "hash": "sha256"}],
             f"id {ca['tp']}"),
            ("crypto2_gdoi_group_dup_key",
             "/native/crypto/gdoi/group",
             "/native/crypto/gdoi/group/name",
             "gdoi group",
             [{"name": ca["gdoi"]}, {"name": ca["gdoi"]}],
             [{"name": ca["gdoi"]}, {"name": cb["gdoi"]}],
             f"name {ca['gdoi']}"),
            ("crypto2_isakmp_group_dup_key",
             "/native/crypto/isakmp/client/configuration/group",
             "/native/crypto/isakmp/client/configuration/group/name",
             "isakmp client group",
             [{"name": ca["grp"]},
              {"name": ca["grp"], "max-logins": 5}],
             [{"name": ca["grp"]},
              {"name": cb["grp"], "max-logins": 5}],
             f"name {ca['grp']}"),
            ("crypto2_isakmp_profile_dup_key",
             "/native/crypto/isakmp/profile",
             "/native/crypto/isakmp/profile/name",
             "isakmp profile",
             [{"name": ca["isaprof"]},
              {"name": ca["isaprof"], "qos-group": 100}],
             [{"name": ca["isaprof"]},
              {"name": cb["isaprof"], "qos-group": 100}],
             f"name {ca['isaprof']}"),
            ("crypto2_map_dup_key",
             "/native/crypto/map/ipv6/map-seq/map",
             "/native/crypto/map/ipv6/map-seq/map/seq",
             "crypto map",
             [{"name": ca["map"], "seq": ca["mapseq"]},
              {"name": ca["map"], "seq": ca["mapseq"]}],
             [{"name": ca["map"], "seq": ca["mapseq"]},
              {"name": ca["map"], "seq": cb["mapseq"]}],
             f"(name, seq) ({ca['map']}, {ca['mapseq']})"),
        ]
    for cls, lt, kp, noun, dup, distinct, kt in specs:
        add(cls, lt, kp, noun, dup, distinct, kt)
    return cases


DUP_CTX = TRAIN_CTX


def _crypto2_iv_cases_train():
    cases = []
    for spec in RANGE_SPECS:
        bad, valid = spec[5], spec[6]
        cases += _range_cases(spec, bad, valid[:2], TRAIN_CTX)
        cases += _range_cases(spec, bad, valid[2:], TRAIN_CTX,
                              companion=True)
    cases += _special_cases(make_ctx(0), make_ctx(1))
    return cases


def _crypto2_iv_cases_holdout():
    cases = []
    for spec in RANGE_SPECS:
        cases += _range_cases(spec, spec[7], spec[8], HOLDOUT_CTX)
    cases += _special_cases(HOLDOUT_CTX, HOLDOUT_CTX, holdout=True)
    return cases


# ---------------------------------------------------------------- SR/TE
def _srte_pair37(sr_id, te_id, template, variant, sentence, before,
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
                 "before_file": (f"instances_v37/{inst_subdir}/"
                                 f"{sr_id}-before.json"),
                 "after_file": (f"instances_v37/{inst_subdir}/"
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
                 "before_file": (f"instances_v37/{inst_subdir}/"
                                 f"{te_id}-before.json"),
                 "after_file": (f"instances_v37/{inst_subdir}/"
                                f"{te_id}-after.json")},
        "source": src, "validation": None,
        "_before": before, "_after": after}
    return sr, te


def _edit_for(transp, ctx, op="set", old=None, new=None,
              target_key_override=None):
    segs = [s for s in transp.split("/") if s]
    ancestors = []
    acc = ""
    for s in segs[:-1]:
        acc += "/" + s
        if acc in LK:
            ancestors.append(acc)
    keys = {lp: {k: ctx[f] for k, f in LIST_CTX[lp].items()}
            for lp in ancestors}
    if ancestors:
        target_list = ancestors[-1]
        target_key = keys[ancestors[-1]]
    else:
        target_list = "/" + "/".join(segs[:-1])
        target_key = {}
    if target_key_override is not None:
        target_key = target_key_override
    return V4._edit(transp, op, target_list, target_key, keys,
                    old=old, new=new)


# (template, transp, noun-with-ctx-fields, train_pairs, holdout_pair)
SETTINGS = [
    ("cry2_set_ipsec_retry",
     "/native/crypto/ipsec/optional/retry", "ipsec optional retry",
     [(3600, 7200), (7200, 60), (60, 86400), (86400, 3600)],
     (4242, 5000)),
    ("cry2_set_ipsec_sa_idle",
     "/native/crypto/ipsec/security-association/idle-time",
     "ipsec security-association idle-time",
     [(3600, 7200), (7200, 60), (60, 86400), (86400, 3600)],
     (4242, 5000)),
    ("cry2_set_ipsec_sa_lifetime",
     "/native/crypto/ipsec/security-association/lifetime/seconds",
     "ipsec security-association lifetime seconds",
     [("3600", "7200"), ("7200", "120"), ("120", "86400"),
      ("86400", "3600")], ("42424", "50000")),
    ("cry2_set_prof_limit",
     "/native/crypto/ipsec/profile/set/security-policy/limit",
     "security-policy limit of ipsec profile {prof}",
     [(1000, 25000), (25000, 0), (0, 50000), (50000, 1000)],
     (4242, 5000)),
    ("cry2_set_prof_rr_distance",
     "/native/crypto/ipsec/profile/set/reverse-route/distance",
     "reverse-route distance of ipsec profile {prof}",
     [(100, 200), (200, 1), (1, 255), (255, 100)], (42, 100)),
    ("cry2_set_isa_keepalive",
     "/native/crypto/isakmp/keepalive/number",
     "isakmp keepalive number",
     [(60, 300), (300, 10), (10, 3600), (3600, 60)], (42, 142)),
    ("cry2_set_isa_policy_lifetime",
     "/native/crypto/isakmp/policy/lifetime",
     "lifetime of isakmp policy {polnum}",
     [(3600, 7200), (7200, 60), (60, 86400), (86400, 3600)],
     (4242, 5000)),
    ("cry2_set_isa_group_dhcp",
     "/native/crypto/isakmp/client/configuration/group/dhcp/timeout",
     "dhcp timeout of isakmp client group {grp}",
     [(10, 20), (20, 4), (4, 30), (30, 10)], (17, 27)),
    ("cry2_set_isa_group_max_users",
     "/native/crypto/isakmp/client/configuration/group/max-users",
     "max-users of isakmp client group {grp}",
     [(100, 500), (500, 1), (1, 5000), (5000, 100)], (4242, 1000)),
    ("cry2_set_isa_prof_qos",
     "/native/crypto/isakmp/profile/qos-group",
     "qos-group of isakmp profile {isaprof}",
     [(100, 500), (500, 1), (1, 1023), (1023, 100)], (242, 500)),
    ("cry2_set_dm_rr_distance",
     "/native/crypto/dynamic-map/set/reverse-route/distance",
     "reverse-route distance of dynamic-map {dm} sequence {dmseq}",
     [(100, 200), (200, 1), (1, 255), (255, 100)], (42, 100)),
    ("cry2_set_dm_sa_idle",
     "/native/crypto/dynamic-map/set/security-association/"
     "idle-time-container/idle-time",
     "security-association idle-time of dynamic-map {dm} "
     "sequence {dmseq}",
     [(3600, 7200), (7200, 60), (60, 86400), (86400, 3600)],
     (4242, 5000)),
    ("cry2_set_dm_sa_lifetime",
     "/native/crypto/dynamic-map/set/security-association/"
     "lifetime/seconds",
     "security-association lifetime seconds of dynamic-map {dm} "
     "sequence {dmseq}",
     [("3600", "7200"), ("7200", "120"), ("120", "2592000"),
      ("2592000", "3600")], ("424242", "500000")),
    ("cry2_set_sslauth_dpd_client",
     "/native/crypto/ssl/ssl-authorization/policy/dpd-interval/"
     "client", "dpd-interval client of ssl authorization policy "
     "{sslauth}",
     [(60, 300), (300, 5), (5, 3600), (3600, 60)], (42, 142)),
    ("cry2_set_sslauth_keepalive",
     "/native/crypto/ssl/ssl-authorization/policy/keepalive",
     "keepalive of ssl authorization policy {sslauth}",
     [(60, 300), (300, 10), (10, 600), (600, 60)], (42, 142)),
    ("cry2_set_sslauth_mtu",
     "/native/crypto/ssl/ssl-authorization/policy/mtu",
     "mtu of ssl authorization policy {sslauth}",
     [(1000, 1200), (1200, 576), (576, 1406), (1406, 1000)],
     (700, 1000)),
    ("cry2_set_sslprof_max_users",
     "/native/crypto/ssl/ssl-profile/max-users",
     "max-users of ssl profile {sslprof}",
     [(100, 500), (500, 1), (1, 10000), (10000, 100)],
     (4242, 1000)),
    ("cry2_set_pkisrv_days",
     "/native/crypto/pki/server/lifetime/days",
     "lifetime days of pki server {pkisrv}",
     [(365, 90), (90, 0), (0, 7305), (7305, 365)], (424, 365)),
    ("cry2_set_tp_retry_count",
     "/native/crypto/pki/trustpoint/enrollment/retry/count",
     "enrollment retry count of pki trustpoint {tp}",
     [(3, 10), (10, 1), (1, 100), (100, 3)], (42, 10)),
    ("cry2_set_gdoi_recovery",
     "/native/crypto/gdoi/group/client/recovery-check/interval",
     "recovery-check interval of gdoi group {gdoi}",
     [(500, 250), (250, 100), (100, 1000), (1000, 500)],
     (424, 500)),
    ("cry2_set_gdoi_rekey_seconds",
     "/native/crypto/gdoi/group/server/local/rekey/lifetime/"
     "seconds", "rekey lifetime seconds of gdoi group {gdoi}",
     [("3600", "7200"), ("7200", "300"), ("300", "2592000"),
      ("2592000", "3600")], ("424242", "500000")),
    ("cry2_set_map_rr_distance",
     "/native/crypto/map/ipv6/map-seq/map/set/reverse-route/"
     "distance", "reverse-route distance of crypto map {map} "
     "seq {mapseq}",
     [(100, 200), (200, 1), (1, 255), (255, 100)], (42, 100)),
]

P_PROF_LIST = "/native/crypto/ipsec/profile"
P_PROF_LIMIT = P_PROF_LIST + "/set/security-policy/limit"
P_DM_LIST = "/native/crypto/dynamic-map"
P_DM_RR = P_DM_LIST + "/set/reverse-route/distance"


def _crypto2_scenarios(holdout=False):
    """(template, variant, sentence, before, after, edits, edited)"""
    out = []
    ctxs = [make_ctx(0, ho=True)] if holdout else \
        [make_ctx(i) for i in range(4)]
    for template, transp, noun_t, train_pairs, ho_pair in SETTINGS:
        pairs = [ho_pair] if holdout else train_pairs
        for v, (ctx, (old, new)) in enumerate(zip(ctxs, pairs)):
            noun = noun_t.format(**ctx)
            out.append((template, v,
                        f"Set the {noun} from {old} to {new}. "
                        f"Change nothing else.",
                        _build(transp, old, ctx),
                        _build(transp, new, ctx),
                        [_edit_for(transp, ctx, old=old, new=new)],
                        transp))
    # add / remove ipsec profile entries
    for v, ctx in enumerate(ctxs):
        keep = {"name": ctx["prof_keep"]}
        new_entry = {"name": ctx["prof_new"],
                     "set": {"security-policy": {"limit": 1000}}}
        out.append(("cry2_add_ipsec_profile", v,
                    f"Add the ipsec profile {ctx['prof_new']} with "
                    f"security-policy limit 1000. Change nothing "
                    f"else.",
                    _build_list(P_PROF_LIST, [keep], ctx),
                    _build_list(P_PROF_LIST, [keep, new_entry], ctx),
                    [V4._edit(P_PROF_LIST, "add_entry", P_PROF_LIST,
                              {"name": ctx["prof_new"]}, {},
                              new=new_entry)], P_PROF_LIMIT))
        rm_entry = {"name": ctx["prof"],
                    "set": {"security-policy": {
                        "limit": (1000, 25000, 0, 50000)[v]
                        if not holdout else 4242}}}
        out.append(("cry2_remove_ipsec_profile", v,
                    f"Remove the ipsec profile {ctx['prof']}. "
                    f"Change nothing else.",
                    _build_list(P_PROF_LIST, [keep, rm_entry], ctx),
                    _build_list(P_PROF_LIST, [keep], ctx),
                    [V4._edit(P_PROF_LIST, "remove_entry",
                              P_PROF_LIST, {"name": ctx["prof"]}, {},
                              old=rm_entry)], P_PROF_LIMIT))
        dm_keep = {"name": ctx["dm_keep"],
                   "sequence": ctx["dm_keepseq"],
                   "set": {"ip": {"direction": "in"}}}
        dm_new = {"name": ctx["dm_new"],
                  "sequence": ctx["dm_newseq"],
                  "set": {"reverse-route": {"distance": 100}}}
        out.append(("cry2_add_dynamic_map", v,
                    f"Add the dynamic-map {ctx['dm_new']} sequence "
                    f"{ctx['dm_newseq']} with reverse-route "
                    f"distance 100. Change nothing else.",
                    _build_list(P_DM_LIST, [dm_keep], ctx),
                    _build_list(P_DM_LIST, [dm_keep, dm_new], ctx),
                    [V4._edit(P_DM_LIST, "add_entry", P_DM_LIST,
                              {"name": ctx["dm_new"],
                               "sequence": ctx["dm_newseq"]}, {},
                              new=dm_new)], P_DM_RR))
        dm_rm = {"name": ctx["dm"], "sequence": ctx["dmseq"],
                 "set": {"reverse-route": {
                     "distance": (100, 200, 1, 255)[v]
                     if not holdout else 42}}}
        out.append(("cry2_remove_dynamic_map", v,
                    f"Remove the dynamic-map {ctx['dm']} sequence "
                    f"{ctx['dmseq']}. Change nothing else.",
                    _build_list(P_DM_LIST, [dm_keep, dm_rm], ctx),
                    _build_list(P_DM_LIST, [dm_keep], ctx),
                    [V4._edit(P_DM_LIST, "remove_entry", P_DM_LIST,
                              {"name": ctx["dm"],
                               "sequence": ctx["dmseq"]}, {},
                              old=dm_rm)], P_DM_RR))
    return out


# ------------------------------------------------------------ batches
def gen_iv(force: bool = False) -> dict:
    if not batch_guard("iv_crypto_rest", force):
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    records = []
    for cls, label, state, intended, violated, node, path in \
            _crypto2_iv_cases_train():
        rid = f"V37-IV-{len(records) + 1:04d}"
        records.append(_iv_rec37(
            rid, cls, label, state, intended, violated, node, path,
            facts, revs, f"iv37:{cls}", "iv37",
            "template_instance_v37"))
    kept, drops = V4.validate4(records, "iv37")
    kept, n_dedup = dedupe(kept, all_prompts(
        exclude=PARTS / "iv_crypto_rest.jsonl"))
    assert_train_clean(kept, "iv_crypto_rest")
    assign_splits(kept, quota=12)
    write_part("iv_crypto_rest", kept)
    return report("iv_crypto_rest", {
        "generated": len(records), "yangson_drops": drops,
        "deduped": n_dedup, "final": len(kept),
        "verdicts": dict(Counter(
            r["fact"]["intended_verdict"] for r in kept)),
        "splits": dict(Counter(r["split"] for r in kept))})


def gen_srte(force: bool = False) -> dict:
    if not batch_guard("srte_crypto_rest", force):
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    records = []
    for template, variant, sentence, before, after, edits, edited in \
            _crypto2_scenarios():
        sr, te = _srte_pair37(
            f"V37-SR-{len(records) + 1:04d}",
            f"V37-TE-{len(records) + 2:04d}",
            template, variant, sentence, before, after, edits,
            edited, facts, revs, "srte37",
            "template_instance_v37", "scen37")
        records += [sr, te]
    kept, drops = V4.validate4(records, "srte37",
                               applier=V4.apply_edit)
    kept, n_dedup = dedupe(kept, all_prompts(
        exclude=PARTS / "srte_crypto_rest.jsonl"))
    assert_train_clean(kept, "srte_crypto_rest")
    assign_splits(kept, quota=10)
    write_part("srte_crypto_rest", kept)
    return report("srte_crypto_rest", {
        "generated": len(records), "yangson_drops": drops,
        "deduped": n_dedup, "final": len(kept),
        "families": dict(Counter(r["family"] for r in kept)),
        "splits": dict(Counter(r["split"] for r in kept))})


# ------------------------------------------------------------ holdout-v37
def gen_holdout(force: bool = False) -> dict:
    if HOLDOUT_FILE.exists() and not force:
        print(f"holdout: file exists "
              f"({len(load_jsonl(HOLDOUT_FILE))} records) — skipping")
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    out: list[dict] = []

    iv_recs = []
    for cls, label, state, intended, violated, node, path in \
            _crypto2_iv_cases_holdout():
        rid = f"V37-HIV-{len(iv_recs) + 1:03d}"
        r = _iv_rec37(rid, cls, label, state, intended, violated,
                      node, path, facts, revs, f"hiv37:{cls}",
                      "iv37_holdout", "template_instance_v37_holdout")
        r["split"] = "held_out_v37"
        iv_recs.append(r)
    iv_kept, iv_drops = V4.validate4(iv_recs, "iv37_holdout")

    srte_recs = []
    for template, variant, sentence, before, after, edits, edited in \
            _crypto2_scenarios(holdout=True):
        sr, te = _srte_pair37(
            f"V37-HSR-{len(srte_recs) + 1:03d}",
            f"V37-HTE-{len(srte_recs) + 2:03d}",
            template, variant, sentence, before, after, edits,
            edited, facts, revs, "srte37_holdout",
            "template_instance_v37_holdout", "hscen37")
        for r in (sr, te):
            r["split"] = "held_out_v37"
        srte_recs += [sr, te]
    srte_kept, srte_drops = V4.validate4(
        srte_recs, "srte37_holdout", applier=V4.apply_edit)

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
PART_NAMES = ("iv_crypto_rest", "srte_crypto_rest")


def gen_finalize() -> dict:
    import subprocess
    parts = {}
    for name in PART_NAMES:
        p = PARTS / f"{name}.jsonl"
        if not p.exists():
            raise SystemExit(f"missing part file {p}")
        parts[name] = load_jsonl(p)
    all_v37 = [r for name in PART_NAMES for r in parts[name]]
    ids = [r["id"] for r in all_v37]
    if len(ids) != len(set(ids)):
        raise SystemExit("duplicate record ids across v37 parts")
    train_add = sorted((r for r in all_v37 if r["split"] == "train"),
                       key=lambda r: r["id"])
    dev_add = sorted((r for r in all_v37 if r["split"] == "dev"),
                     key=lambda r: r["id"])
    for fname, recs in (("train_v37_additions.jsonl", train_add),
                        ("dev_v37_additions.jsonl", dev_add)):
        (CORPUS / fname).write_text(
            "".join(json.dumps(r) + "\n" for r in recs))
    holdout = load_jsonl(HOLDOUT_FILE)

    def coverage(files, out_name):
        cov_out = Path(f"/tmp/v37cov/{out_name}")
        cov_out.parent.mkdir(parents=True, exist_ok=True)
        cmd = [sys.executable, str(HERE / "v3_coverage.py"),
               "--cache", str(V4.COV_CACHE),
               "--files"] + [str(f) for f in files] + \
              ["--out", str(cov_out)]
        subprocess.run(cmd, check=True, capture_output=True,
                       text=True)
        return json.loads(cov_out.read_text())

    base_files = [CORPUS / "train_v3_combined.jsonl"]
    for n in range(4, 37):
        base_files += [CORPUS / f"train_v{n}_additions.jsonl",
                       CORPUS / f"dev_v{n}_additions.jsonl"]
    before = coverage(base_files, "before37.json")
    after = coverage(base_files + [CORPUS / "train_v37_additions.jsonl",
                                   CORPUS / "dev_v37_additions.jsonl"],
                     "after37.json")
    addendum = {
        "corpus": "v37 additions (tranche 35, DEPTH, IV + SR/TE, "
                  "crypto rest-of-tree only; train/dev only; "
                  "benchmark v1, corpora v1-v36 and holdouts "
                  "v3-v36 frozen, untouched; no new combined file "
                  "— the v3 combined train remains the checkpoint)",
        "generator": "gen_corpus_v37.py",
        "plan": "yang-learn/CORPUS_V37_PLAN.md",
        "build_log": "yang-learn/corpus/BUILD_V37_LOG.md",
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
        "held_out_v37": {
            "total": len(holdout),
            "by_family": dict(Counter(
                r["family"] for r in holdout)),
            "file": "holdout_v37.jsonl",
            "overlap": "zero prompts shared with any v1-v36 "
                       "train/dev file, holdout-v3..v36 or "
                       "benchmark v1 (gated in-generator; "
                       "independently verified by "
                       "verify_v37_holdout.py)"},
        "coverage_strict": {
            "rule": "v3_coverage.py direct-evidence accounting",
            "denominator_raw": 154052,
            "denominator_normalized": 68248,
            "before_v37_raw": before["covered_strict_count"],
            "before_v37_normalized":
                before["covered_strict_normalized"],
            "with_v37_additions_raw": after["covered_strict_count"],
            "with_v37_additions_normalized":
                after["covered_strict_normalized"],
            "goal_raw_50pct": 77026},
        "tokens": {
            "note": "not computed in this build (same as v4-v36): "
                    "the Qwen tokenizer file used for v3 counts no "
                    "longer exists on this VM; record counts and "
                    "coverage are the reported metrics"},
        "validation": "verdicts via yangson against the scoped "
                      "library (unmodified) for every IV/SR/TE "
                      "record; SR/TE additionally apply-checked "
                      "with the v4 transparent-path applier; every "
                      "batch independently verified by fresh "
                      "checker code (verify_v37_holdout.py, "
                      "verify_v37_iv.py, verify_v37_srte.py); all "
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
            "RS was also skipped in v37: crypto rest-of-tree RS "
            "profiles are deferred to v38 (plan §3)."]}
    (CORPUS / "manifest_v37_addendum.json").write_text(
        json.dumps(addendum, indent=1))
    return report("finalize", {
        "train_additions": len(train_add),
        "dev_additions": len(dev_add),
        "holdout_v37": len(holdout),
        "coverage_before": [before["covered_strict_count"],
                            before["covered_strict_normalized"]],
        "coverage_after": [after["covered_strict_count"],
                           after["covered_strict_normalized"]]})


BATCHES = {"holdout": gen_holdout, "iv_crypto_rest": gen_iv,
           "srte_crypto_rest": gen_srte}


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
