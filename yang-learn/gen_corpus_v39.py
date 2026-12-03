#!/usr/bin/env python3
"""Corpus v39 generator — DEPTH tranche 37 (IV + SR/TE, crypto headroom).

Plan: yang-learn/CORPUS_V39_PLAN.md. Corpus v1–v38 files are
FROZEN: this file never writes to any earlier corpus file. New
artifacts only: corpus/parts_v39/*.jsonl, corpus/instances_v39/,
corpus/holdout_v39.jsonl, corpus/train_v39_additions.jsonl,
corpus/dev_v39_additions.jsonl, corpus/manifest_v39_addendum.json.

Facts ONLY from pyang (wide load, via gen_corpus_v4.wide_facts);
verdicts ONLY from yangson against the scoped library
(scoped-library.json, unmodified — blocker B1 stands: BGP/RIP are
PM-only). Intended labels yangson disagrees with are DROPPED,
never relabeled. Holdout-v39 reservations (plan §2) are fixed in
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
PARTS = CORPUS / "parts_v39"
INST = CORPUS / "instances_v39"
HOLDOUT_FILE = CORPUS / "holdout_v39.jsonl"
ROOT = V4.ROOT
MODEL = V4.MODEL
V4.INST = INST  # validate4 writes instance files under instances_v39

load_jsonl = V4.load_jsonl
LK = V4._list_keys()


def prior_files() -> list[Path]:
    files = [p for p in sorted(CORPUS.glob("*.jsonl"))
             if "_v39_" not in p.name and p.name != "holdout_v39.jsonl"]
    for d in sorted(CORPUS.glob("parts_v*")):
        if d.name != "parts_v39":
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
                "map": "MAP-HOLDOUT", "mapseq": 99, "gdseq": 99}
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
            "map": f"MAP-{s}", "mapseq": (10, 20, 30, 40)[i],
            "gdseq": (10, 20, 30, 40)[i]}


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
    "/native/crypto/gdoi/group/server/local/sa/ipsec": {"sequence": "gdseq"},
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


def _iv_rec39(rid, cls, label, state, intended, violated, expected_node,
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
                 "instance_file": (f"instances_v39/{inst_subdir}/"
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
_TEKEY = ("/native/crypto/gdoi/group/client/"
          "transport-encrypt-key")
_PROF_DFBIT = ("/native/crypto/ipsec/profile/set/"
               "security-association/dfbit")
_TP_HASH = "/native/crypto/pki/trustpoint/hash"
_SRV_HASH = "/native/crypto/pki/server/hash"
RANGE_SPECS = [
    ("crypto3_ipsec_sa_dummy_pps_range",
     "/native/crypto/ipsec/security-association/dummy/pps",
     "/pps}", "ipsec security-association dummy pps",
     "uint8 range 0..25",
     (26,), (0, 25, 10, 20), (27,), (7,),
     _FRAG, "before-encryption", None),
    ("crypto3_ipsec_sa_dummy_seconds_range",
     "/native/crypto/ipsec/security-association/dummy/seconds",
     "/seconds}", "ipsec security-association dummy seconds",
     "uint16 range 1..3600",
     (0, 3601), (1, 3600, 60, 600), (3602,), (424,),
     _FRAG, "before-encryption", None),
    ("crypto3_ipsec_prof_sa_idle_range",
     "/native/crypto/ipsec/profile/set/security-association/"
     "idle-time-container/idle-time",
     "/idle-time}", "ipsec profile security-association idle-time",
     "uint32 range 60..86400",
     (59, 86401), (60, 86400, 3600, 7200), (86402,), (4242,),
     _PROF_DFBIT, "clear", None),
    ("crypto3_ipsec_prof_sa_lifetime_range",
     "/native/crypto/ipsec/profile/set/security-association/"
     "lifetime/seconds",
     "/seconds}", "ipsec profile security-association lifetime "
     "seconds", "uint64 range 120..2592000",
     ("119", "2592001"), ("120", "2592000", "3600", "7200"),
     ("100",), ("424242",), _PROF_DFBIT, "clear", None),
    ("crypto3_ipsec_prof_dummy_pps_range",
     "/native/crypto/ipsec/profile/set/security-association/"
     "dummy/pps", "/pps}", "ipsec profile security-association "
     "dummy pps", "uint8 range 0..25",
     (26,), (0, 25, 10, 20), (27,), (7,),
     _PROF_DFBIT, "clear", None),
    ("crypto3_ipsec_prof_dummy_seconds_range",
     "/native/crypto/ipsec/profile/set/security-association/"
     "dummy/seconds", "/seconds}", "ipsec profile "
     "security-association dummy seconds",
     "uint16 range 1..3600",
     (0, 3601), (1, 3600, 60, 600), (3602,), (424,),
     _PROF_DFBIT, "clear", None),
    ("crypto3_isakmp_keepalive_retry_range",
     "/native/crypto/isakmp/keepalive/retry-number",
     "/retry-number}", "isakmp keepalive retry-number",
     "uint8 range 2..60",
     (1, 61), (2, 60, 10, 30), (62,), (42,),
     "/native/crypto/isakmp/identity", "hostname", None),
    ("crypto3_isakmp_nat_keepalive_range",
     "/native/crypto/isakmp/nat/keepalive", "/keepalive}",
     "isakmp nat keepalive", "uint16 range 5..3600",
     (4, 3601), (5, 3600, 60, 300), (3,), (42,),
     "/native/crypto/isakmp/identity", "hostname", None),
    ("crypto3_isakmp_xauth_timeout_range",
     "/native/crypto/isakmp/xauth/timeout", "/timeout}",
     "isakmp xauth timeout", "uint8 range 5..90",
     (4, 91), (5, 90, 30, 60), (3,), (42,),
     "/native/crypto/isakmp/identity", "hostname", None),
    ("crypto3_isakmp_grp_max_logins_range",
     "/native/crypto/isakmp/client/configuration/group/max-logins",
     "/max-logins}", "isakmp client group max-logins",
     "uint8 range 1..10",
     (0, 11), (1, 10, 5, 3), (12,), (7,),
     "/native/crypto/isakmp/client/configuration/group/"
     "route-metric", 100, None),
    ("crypto3_isakmp_grp_route_metric_range",
     "/native/crypto/isakmp/client/configuration/group/"
     "route-metric", "/route-metric}", "isakmp client group "
     "route-metric", "uint8 range 1..255",
     (0, 256), (1, 255, 100, 200), (257,), (42,),
     "/native/crypto/isakmp/client/configuration/group/max-users",
     100, None),
    ("crypto3_isakmp_grp_config_version_range",
     "/native/crypto/isakmp/client/configuration/group/"
     "configuration/version", "/version}", "isakmp client group "
     "configuration version", "uint32 range 1..32767",
     (0, 32768), (1, 32767, 100, 1000), (32769,), (4242,),
     "/native/crypto/isakmp/client/configuration/group/"
     "route-metric", 100, None),
    ("crypto3_isakmp_prof_keepalive_number_range",
     "/native/crypto/isakmp/profile/keepalive/number", "/number}",
     "isakmp profile keepalive number", "uint16 range 10..3600",
     (9, 3601), (10, 3600, 60, 300), (8,), (42,),
     "/native/crypto/isakmp/profile/qos-group", 100, None),
    ("crypto3_isakmp_prof_vt_number_range",
     "/native/crypto/isakmp/profile/virtual-template-option/"
     "virtual-template-number", "/virtual-template-number}",
     "isakmp profile virtual-template number",
     "uint16 range 1..4095",
     (0, 4096), (1, 4095, 100, 500), (4097,), (242,),
     "/native/crypto/isakmp/profile/qos-group", 100, None),
    ("crypto3_dm_dummy_pps_range",
     "/native/crypto/dynamic-map/set/security-association/dummy/"
     "pps", "/pps}", "dynamic-map security-association dummy pps",
     "uint8 range 0..25",
     (26,), (0, 25, 10, 20), (27,), (7,),
     "/native/crypto/dynamic-map/set/ip/direction", "in", None),
    ("crypto3_dm_dummy_seconds_range",
     "/native/crypto/dynamic-map/set/security-association/dummy/"
     "seconds", "/seconds}", "dynamic-map security-association "
     "dummy seconds", "uint16 range 1..3600",
     (0, 3601), (1, 3600, 60, 600), (3602,), (424,),
     "/native/crypto/dynamic-map/set/ip/direction", "in", None),
    ("crypto3_dm_lifetime_days_range",
     "/native/crypto/dynamic-map/set/security-association/"
     "lifetime/days", "/days}", "dynamic-map security-association "
     "lifetime days", "uint8 range 1..30",
     (0, 31), (1, 30, 10, 20), (32,), (7,),
     "/native/crypto/dynamic-map/set/ip/direction", "in", None),
    ("crypto3_sslauth_dpd_server_range",
     "/native/crypto/ssl/ssl-authorization/policy/dpd-interval/"
     "server", "/server}", "ssl authorization policy dpd-interval "
     "server", "uint16 range 5..3600",
     (4, 3601), (5, 3600, 60, 300), (3,), (42,),
     "/native/crypto/ssl/ssl-authorization/policy/keepalive", 60,
     None),
    ("crypto3_sslauth_ipv6_prefix_range",
     "/native/crypto/ssl/ssl-authorization/policy/ipv6/prefix",
     "/prefix}", "ssl authorization policy ipv6 prefix",
     "uint8 range 1..128",
     (0, 129), (1, 128, 64, 32), (130,), (42,),
     "/native/crypto/ssl/ssl-authorization/policy/dpd-interval/"
     "server", 60, None),
    ("crypto3_sslauth_rekey_time_range",
     "/native/crypto/ssl/ssl-authorization/policy/rekey/time",
     "/time}", "ssl authorization policy rekey time",
     "uint16 range 240..43200",
     (239, 43201), (240, 43200, 3600, 7200), (238,), (4242,),
     "/native/crypto/ssl/ssl-authorization/policy/dpd-interval/"
     "server", 60, None),
    ("crypto3_sslauth_timeout_idle_range",
     "/native/crypto/ssl/ssl-authorization/policy/timeout/idle",
     "/idle}", "ssl authorization policy timeout idle",
     "uint32 range 60..86400",
     (59, 86401), (60, 86400, 3600, 7200), (86402,), (4242,),
     "/native/crypto/ssl/ssl-authorization/policy/dpd-interval/"
     "server", 60, None),
    ("crypto3_sslauth_timeout_disconnect_range",
     "/native/crypto/ssl/ssl-authorization/policy/timeout/"
     "disconnect", "/disconnect}", "ssl authorization policy "
     "timeout disconnect", "int32 range 60..86400",
     (59, 86401), (60, 86400, 3600, 7200), (86402,), (4242,),
     "/native/crypto/ssl/ssl-authorization/policy/dpd-interval/"
     "server", 60, None),
    ("crypto3_sslprof_vt_range",
     "/native/crypto/ssl/ssl-profile/virtual-template",
     "/virtual-template}", "ssl profile virtual-template",
     "uint8 range 1..200",
     (0, 201), (1, 200, 10, 100), (202,), (42,),
     "/native/crypto/ssl/ssl-profile/max-users", 100, None),
    ("crypto3_pki_srv_lifetime_hours_range",
     "/native/crypto/pki/server/lifetime/hours", "/hours}",
     "pki server lifetime hours", "uint8 range 0..23",
     (24,), (0, 23, 12, 6), (25,), (7,),
     _SRV_HASH, "sha256", None),
    ("crypto3_pki_srv_lifetime_minutes_range",
     "/native/crypto/pki/server/lifetime/minutes", "/minutes}",
     "pki server lifetime minutes", "uint16 range 0..59",
     (60,), (0, 59, 30, 15), (61,), (42,),
     _SRV_HASH, "sha256", None),
    ("crypto3_pki_srv_rollover_days_range",
     "/native/crypto/pki/server/auto-rollover/days", "/days}",
     "pki server auto-rollover days", "uint16 range 0..1825",
     (1826,), (0, 1825, 365, 90), (1827,), (424,),
     _SRV_HASH, "sha256", None),
    ("crypto3_pki_srv_rollover_hours_range",
     "/native/crypto/pki/server/auto-rollover/hours", "/hours}",
     "pki server auto-rollover hours", "uint8 range 0..23",
     (24,), (0, 23, 12, 6), (25,), (7,),
     _SRV_HASH, "sha256", None),
    ("crypto3_pki_crl_retries_interval_range",
     "/native/crypto/pki/crl/download/schedule/retries/interval",
     "/interval}", "pki crl retries interval",
     "uint16 range 15..600",
     (14, 601), (15, 600, 30, 60), (13,), (42,),
     "/native/crypto/pki/crl/cache/size", 1024, None),
    ("crypto3_pki_crl_retries_number_range",
     "/native/crypto/pki/crl/download/schedule/retries/number",
     "/number}", "pki crl retries number", "uint8 range 1..15",
     (0, 16), (1, 15, 5, 3), (17,), (7,),
     "/native/crypto/pki/crl/cache/size", 1024, None),
    ("crypto3_tp_retry_period_range",
     "/native/crypto/pki/trustpoint/enrollment/retry/period",
     "/period}", "pki trustpoint enrollment retry period",
     "uint8 range 1..60",
     (0, 61), (1, 60, 30, 10), (62,), (42,),
     _TP_HASH, "sha256", None),
    ("crypto3_tp_enroll_proxy_port_range",
     "/native/crypto/pki/trustpoint/enrollment/http-proxy/port",
     "/port}", "pki trustpoint enrollment http-proxy port",
     "uint16 range 1..10000",
     (0, 10001), (1, 10000, 8080, 3128), (10002,), (4242,),
     _TP_HASH, "sha256", None),
    ("crypto3_tp_crl_delete_after_range",
     "/native/crypto/pki/trustpoint/crl/cache/delete-after",
     "/delete-after}", "pki trustpoint crl cache delete-after",
     "uint16 range 1..43200",
     (0, 43201), (1, 43200, 3600, 7200), (43202,), (4242,),
     _TP_HASH, "sha256", None),
    ("crypto3_tp_crl_extend_range",
     "/native/crypto/pki/trustpoint/crl/cache/extend", "/extend}",
     "pki trustpoint crl cache extend", "uint16 range 1..1440",
     (0, 1441), (1, 1440, 60, 120), (1442,), (42,),
     _TP_HASH, "sha256", None),
    ("crypto3_gdoi_track_range",
     "/native/crypto/gdoi/group/client/status/active-sa/track",
     "/track}", "gdoi group client active-sa track",
     "uint16 range 1..1000",
     (0, 1001), (1, 1000, 100, 500), (1002,), (42,),
     _TEKEY, "group-key", None),
    ("crypto3_gdoi_ident_value_range",
     "/native/crypto/gdoi/group/server/local/identifier/value",
     "/value}", "gdoi group identifier value",
     "uint8 range 0..127",
     (128,), (0, 127, 10, 50), (129,), (42,),
     _TEKEY, "group-key", None),
    ("crypto3_gdoi_ident_lowest_range",
     "/native/crypto/gdoi/group/server/local/identifier/range/"
     "lowest", "/lowest}", "gdoi group identifier range lowest",
     "uint8 range 0..127",
     (128,), (0, 127, 10, 50), (129,), (42,),
     _TEKEY, "group-key", None),
    ("crypto3_gdoi_ident_highest_range",
     "/native/crypto/gdoi/group/server/local/identifier/range/"
     "highest", "/highest}", "gdoi group identifier range highest",
     "uint8 range 0..127",
     (128,), (0, 127, 100, 50), (129,), (42,),
     _TEKEY, "group-key", None),
    ("crypto3_gdoi_rekey_days_range",
     "/native/crypto/gdoi/group/server/local/rekey/lifetime/days",
     "/days}", "gdoi group rekey lifetime days",
     "uint8 range 1..30",
     (0, 31), (1, 30, 10, 20), (32,), (7,),
     _TEKEY, "group-key", None),
    ("crypto3_gdoi_rekey_retransmit_range",
     "/native/crypto/gdoi/group/server/local/rekey/retransmit/"
     "seconds", "/seconds}", "gdoi group rekey retransmit seconds",
     "uint8 range 10..60",
     (9, 61), (10, 60, 30, 20), (8,), (42,),
     _TEKEY, "group-key", None),
    ("crypto3_gdoi_replay_time_ws_range",
     "/native/crypto/gdoi/group/server/local/sa/ipsec/replay/"
     "time/window-size", "/window-size}", "gdoi group sa ipsec "
     "replay time window-size", "uint8 range 1..100",
     (0, 101), (1, 100, 50, 25), (102,), (42,),
     _TEKEY, "group-key", None),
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
# Enum / pattern classes probed GO in plan §1.
# (cls, transp, node, noun, members_text, kind,
#  train_pairs ((bad, good) for CORE ctx, (bad, good) for EDGE ctx),
#  holdout_pair, holdout_companion (transp, value) or None)
_PFS_MEMBERS = ("group1, group2, group5, group14, group15, "
                "group16, group19, group20, group21, group24")
_WS_MEMBERS = "64, 128, 256, 512, 1024"
_ECN_MEMBERS = "discard, propagate"
SPECIALS = [
    ("crypto3_ipsec_prof_pfs_group_enum",
     "/native/crypto/ipsec/profile/set/pfs/group", "/group}",
     "ipsec profile pfs group", _PFS_MEMBERS, "enumeration",
     (("bogus", "group14"), ("group3", "group5")),
     ("bogus", "group14"), None),
    ("crypto3_ipsec_prof_dfbit_enum",
     "/native/crypto/ipsec/profile/set/security-association/dfbit",
     "/dfbit}", "ipsec profile security-association dfbit",
     "clear, copy, set", "enumeration",
     (("bogus", "clear"), ("always", "set")),
     ("bogus", "clear"), None),
    ("crypto3_ipsec_ipv4deny_enum",
     "/native/crypto/ipsec/ipv4-deny", "/ipv4-deny}",
     "ipsec ipv4-deny", "clear, drop, jump", "enumeration",
     (("bogus", "drop"), ("always", "clear")),
     ("never", "jump"), None),
    ("crypto3_ipsec_nattrans_enum",
     "/native/crypto/ipsec/nat-transparency", "/nat-transparency}",
     "ipsec nat-transparency", "spi-matching, udp-encapsulation",
     "enumeration",
     (("bogus", "spi-matching"), ("always", "udp-encapsulation")),
     ("never", "spi-matching"),
     ("/native/crypto/ipsec/ipv4-deny", "jump")),
    ("crypto3_ipsec_sa_ecn_enum",
     "/native/crypto/ipsec/security-association/ecn", "/ecn}",
     "ipsec security-association ecn", _ECN_MEMBERS, "enumeration",
     (("bogus", "propagate"), ("always", "discard")),
     ("never", "propagate"),
     ("/native/crypto/ipsec/df-bit", "copy")),
    ("crypto3_ipsec_sa_replay_ws_enum",
     "/native/crypto/ipsec/security-association/replay/window-size",
     "/window-size}", "ipsec security-association replay "
     "window-size", _WS_MEMBERS, "enumeration",
     (("9999", "64"), ("8888", "128")),
     ("7777", "256"), None),
    ("crypto3_ipsec_prof_ecn_enum",
     "/native/crypto/ipsec/profile/set/security-association/ecn",
     "/ecn}", "ipsec profile security-association ecn",
     _ECN_MEMBERS, "enumeration",
     (("bogus", "propagate"), ("always", "discard")),
     ("bogus", "propagate"), None),
    ("crypto3_ipsec_prof_replay_ws_enum",
     "/native/crypto/ipsec/profile/set/security-association/"
     "replay/window-size", "/window-size}", "ipsec profile "
     "security-association replay window-size", _WS_MEMBERS,
     "enumeration",
     (("9999", "64"), ("8888", "128")),
     ("7777", "256"), None),
    ("crypto3_dm_ecn_enum",
     "/native/crypto/dynamic-map/set/security-association/ecn",
     "/ecn}", "dynamic-map security-association ecn",
     _ECN_MEMBERS, "enumeration",
     (("bogus", "propagate"), ("always", "discard")),
     ("bogus", "propagate"), None),
    ("crypto3_dm_replay_ws_enum",
     "/native/crypto/dynamic-map/set/security-association/replay/"
     "window-size", "/window-size}", "dynamic-map "
     "security-association replay window-size", _WS_MEMBERS,
     "enumeration",
     (("9999", "64"), ("8888", "128")),
     ("7777", "256"), None),
    ("crypto3_isakmp_identity_enum",
     "/native/crypto/isakmp/identity", "/identity}",
     "isakmp identity", "address, dn, hostname", "enumeration",
     (("bogus", "hostname"), ("always", "address")),
     ("never", "dn"), None),
    ("crypto3_sslauth_netmask_pattern",
     "/native/crypto/ssl/ssl-authorization/policy/netmask",
     "/netmask}", "ssl authorization policy netmask", "",
     "pattern",
     (("999.255.255.0", "255.255.255.0"),
      ("255.256.255.0", "255.255.0.0")),
     ("999.255.255.0", "255.255.255.128"), None),
    ("crypto3_pki_db_level_enum",
     "/native/crypto/pki/server/database/level", "/level}",
     "pki server database level", "complete, minimum, names",
     "enumeration",
     (("bogus", "complete"), ("always", "minimum")),
     ("bogus", "complete"), None),
    ("crypto3_gdoi_local_ipv4_pattern",
     "/native/crypto/gdoi/group/server/local/address/ipv4",
     "/ipv4}", "gdoi group local address ipv4", "", "pattern",
     (("999.1.1.1", "10.1.1.1"), ("10.256.1.1", "192.168.1.1")),
     ("999.99.0.1", "10.99.0.1"), None),
]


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
    for (cls, transp, node, noun, members, kind, train_pairs,
         ho_pair, ho_comp) in SPECIALS:
        if holdout:
            pairs = [(HOLDOUT_CTX, ho_pair)]
        else:
            pairs = [(ctx_core, train_pairs[0]),
                     (ctx_edge, train_pairs[1])]
        for ctx, (bad, good) in pairs:
            pair = _enum_pair(cls, transp, node, noun, members,
                              ctx, bad, good, kind=kind)
            if holdout and ho_comp is not None:
                pair = [(c[0], c[1],
                         _with_companion(c[2], ho_comp[0],
                                         ho_comp[1], ctx)) + c[3:]
                        for c in pair]
            cases += pair
    return cases


DUP_CTX = TRAIN_CTX


def _crypto3_iv_cases_train():
    cases = []
    for spec in RANGE_SPECS:
        bad, valid = spec[5], spec[6]
        cases += _range_cases(spec, bad, valid[:2], TRAIN_CTX)
        cases += _range_cases(spec, bad, valid[2:], TRAIN_CTX,
                              companion=True)
    cases += _special_cases(make_ctx(0), make_ctx(1))
    return cases


def _crypto3_iv_cases_holdout():
    cases = []
    for spec in RANGE_SPECS:
        cases += _range_cases(spec, spec[7], spec[8], HOLDOUT_CTX)
    cases += _special_cases(HOLDOUT_CTX, HOLDOUT_CTX, holdout=True)
    return cases


# ---------------------------------------------------------------- SR/TE
def _srte_pair39(sr_id, te_id, template, variant, sentence, before,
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
                 "before_file": (f"instances_v39/{inst_subdir}/"
                                 f"{sr_id}-before.json"),
                 "after_file": (f"instances_v39/{inst_subdir}/"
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
                 "before_file": (f"instances_v39/{inst_subdir}/"
                                 f"{te_id}-before.json"),
                 "after_file": (f"instances_v39/{inst_subdir}/"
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
    ("cry3_set_ipsec_sa_dummy_pps",
     "/native/crypto/ipsec/security-association/dummy/pps",
     "ipsec security-association dummy pps",
     [(10, 20), (20, 0), (0, 25), (25, 10)], (7, 14)),
    ("cry3_set_ipsec_sa_dummy_seconds",
     "/native/crypto/ipsec/security-association/dummy/seconds",
     "ipsec security-association dummy seconds",
     [(60, 600), (600, 1), (1, 3600), (3600, 60)], (424, 600)),
    ("cry3_set_prof_sa_idle",
     "/native/crypto/ipsec/profile/set/security-association/"
     "idle-time-container/idle-time",
     "security-association idle-time of ipsec profile {prof}",
     [(3600, 7200), (7200, 60), (60, 86400), (86400, 3600)],
     (4242, 5000)),
    ("cry3_set_prof_sa_lifetime",
     "/native/crypto/ipsec/profile/set/security-association/"
     "lifetime/seconds",
     "security-association lifetime seconds of ipsec profile "
     "{prof}",
     [("3600", "7200"), ("7200", "120"), ("120", "2592000"),
      ("2592000", "3600")], ("424242", "500000")),
    ("cry3_set_isa_keepalive_retry",
     "/native/crypto/isakmp/keepalive/retry-number",
     "isakmp keepalive retry-number",
     [(10, 30), (30, 2), (2, 60), (60, 10)], (42, 20)),
    ("cry3_set_isa_nat_keepalive",
     "/native/crypto/isakmp/nat/keepalive",
     "isakmp nat keepalive",
     [(60, 300), (300, 5), (5, 3600), (3600, 60)], (42, 142)),
    ("cry3_set_isa_xauth_timeout",
     "/native/crypto/isakmp/xauth/timeout",
     "isakmp xauth timeout",
     [(30, 60), (60, 5), (5, 90), (90, 30)], (42, 60)),
    ("cry3_set_grp_max_logins",
     "/native/crypto/isakmp/client/configuration/group/max-logins",
     "max-logins of isakmp client group {grp}",
     [(5, 3), (3, 1), (1, 10), (10, 5)], (7, 4)),
    ("cry3_set_grp_route_metric",
     "/native/crypto/isakmp/client/configuration/group/"
     "route-metric", "route-metric of isakmp client group {grp}",
     [(100, 200), (200, 1), (1, 255), (255, 100)], (42, 100)),
    ("cry3_set_grp_config_version",
     "/native/crypto/isakmp/client/configuration/group/"
     "configuration/version",
     "configuration version of isakmp client group {grp}",
     [(100, 1000), (1000, 1), (1, 32767), (32767, 100)],
     (4242, 500)),
    ("cry3_set_prof_keepalive_number",
     "/native/crypto/isakmp/profile/keepalive/number",
     "keepalive number of isakmp profile {isaprof}",
     [(60, 300), (300, 10), (10, 3600), (3600, 60)], (42, 142)),
    ("cry3_set_prof_vt_number",
     "/native/crypto/isakmp/profile/virtual-template-option/"
     "virtual-template-number",
     "virtual-template number of isakmp profile {isaprof}",
     [(100, 500), (500, 1), (1, 4095), (4095, 100)], (242, 500)),
    ("cry3_set_dm_dummy_pps",
     "/native/crypto/dynamic-map/set/security-association/dummy/"
     "pps", "dummy pps of dynamic-map {dm} sequence {dmseq}",
     [(10, 20), (20, 0), (0, 25), (25, 10)], (7, 14)),
    ("cry3_set_dm_lifetime_days",
     "/native/crypto/dynamic-map/set/security-association/"
     "lifetime/days",
     "lifetime days of dynamic-map {dm} sequence {dmseq}",
     [(10, 20), (20, 1), (1, 30), (30, 10)], (7, 14)),
    ("cry3_set_sslauth_dpd_server",
     "/native/crypto/ssl/ssl-authorization/policy/dpd-interval/"
     "server", "dpd-interval server of ssl authorization policy "
     "{sslauth}",
     [(60, 300), (300, 5), (5, 3600), (3600, 60)], (42, 142)),
    ("cry3_set_sslauth_rekey_time",
     "/native/crypto/ssl/ssl-authorization/policy/rekey/time",
     "rekey time of ssl authorization policy {sslauth}",
     [(3600, 7200), (7200, 240), (240, 43200), (43200, 3600)],
     (4242, 5000)),
    ("cry3_set_sslauth_timeout_idle",
     "/native/crypto/ssl/ssl-authorization/policy/timeout/idle",
     "timeout idle of ssl authorization policy {sslauth}",
     [(3600, 7200), (7200, 60), (60, 86400), (86400, 3600)],
     (4242, 5000)),
    ("cry3_set_sslprof_vt",
     "/native/crypto/ssl/ssl-profile/virtual-template",
     "virtual-template of ssl profile {sslprof}",
     [(10, 100), (100, 1), (1, 200), (200, 10)], (42, 100)),
    ("cry3_set_pkisrv_lifetime_hours",
     "/native/crypto/pki/server/lifetime/hours",
     "lifetime hours of pki server {pkisrv}",
     [(12, 6), (6, 0), (0, 23), (23, 12)], (7, 12)),
    ("cry3_set_pki_crl_retries_number",
     "/native/crypto/pki/crl/download/schedule/retries/number",
     "crl retries number",
     [(5, 3), (3, 1), (1, 15), (15, 5)], (7, 4)),
    ("cry3_set_tp_retry_period",
     "/native/crypto/pki/trustpoint/enrollment/retry/period",
     "enrollment retry period of pki trustpoint {tp}",
     [(30, 10), (10, 1), (1, 60), (60, 30)], (42, 20)),
    ("cry3_set_gdoi_track",
     "/native/crypto/gdoi/group/client/status/active-sa/track",
     "active-sa track of gdoi group {gdoi}",
     [(100, 500), (500, 1), (1, 1000), (1000, 100)], (42, 100)),
    ("cry3_set_gdoi_rekey_days",
     "/native/crypto/gdoi/group/server/local/rekey/lifetime/days",
     "rekey lifetime days of gdoi group {gdoi}",
     [(10, 20), (20, 1), (1, 30), (30, 10)], (7, 14)),
    ("cry3_set_gdoi_replay_time_ws",
     "/native/crypto/gdoi/group/server/local/sa/ipsec/replay/"
     "time/window-size",
     "replay time window-size of gdoi group {gdoi}",
     [(50, 25), (25, 1), (1, 100), (100, 50)], (42, 50)),
]


def _crypto3_scenarios(holdout=False):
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
    return out


# ------------------------------------------------------------ batches
def gen_iv(force: bool = False) -> dict:
    if not batch_guard("iv_crypto_headroom", force):
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    records = []
    for cls, label, state, intended, violated, node, path in \
            _crypto3_iv_cases_train():
        rid = f"V39-IV-{len(records) + 1:04d}"
        records.append(_iv_rec39(
            rid, cls, label, state, intended, violated, node, path,
            facts, revs, f"iv39:{cls}", "iv39",
            "template_instance_v39"))
    kept, drops = V4.validate4(records, "iv39")
    kept, n_dedup = dedupe(kept, all_prompts(
        exclude=PARTS / "iv_crypto_headroom.jsonl"))
    assert_train_clean(kept, "iv_crypto_headroom")
    assign_splits(kept, quota=12)
    write_part("iv_crypto_headroom", kept)
    return report("iv_crypto_headroom", {
        "generated": len(records), "yangson_drops": drops,
        "deduped": n_dedup, "final": len(kept),
        "verdicts": dict(Counter(
            r["fact"]["intended_verdict"] for r in kept)),
        "splits": dict(Counter(r["split"] for r in kept))})


def gen_srte(force: bool = False) -> dict:
    if not batch_guard("srte_crypto_headroom", force):
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    records = []
    for template, variant, sentence, before, after, edits, edited in \
            _crypto3_scenarios():
        sr, te = _srte_pair39(
            f"V39-SR-{len(records) + 1:04d}",
            f"V39-TE-{len(records) + 2:04d}",
            template, variant, sentence, before, after, edits,
            edited, facts, revs, "srte39",
            "template_instance_v39", "scen39")
        records += [sr, te]
    kept, drops = V4.validate4(records, "srte39",
                               applier=V4.apply_edit)
    kept, n_dedup = dedupe(kept, all_prompts(
        exclude=PARTS / "srte_crypto_headroom.jsonl"))
    assert_train_clean(kept, "srte_crypto_headroom")
    assign_splits(kept, quota=10)
    write_part("srte_crypto_headroom", kept)
    return report("srte_crypto_headroom", {
        "generated": len(records), "yangson_drops": drops,
        "deduped": n_dedup, "final": len(kept),
        "families": dict(Counter(r["family"] for r in kept)),
        "splits": dict(Counter(r["split"] for r in kept))})


# ------------------------------------------------------------ holdout-v39
def gen_holdout(force: bool = False) -> dict:
    if HOLDOUT_FILE.exists() and not force:
        print(f"holdout: file exists "
              f"({len(load_jsonl(HOLDOUT_FILE))} records) — skipping")
        return {"skipped": True}
    facts, revs = V4.wide_facts(), V4.mod_revisions()
    out: list[dict] = []

    iv_recs = []
    for cls, label, state, intended, violated, node, path in \
            _crypto3_iv_cases_holdout():
        rid = f"V39-HIV-{len(iv_recs) + 1:03d}"
        r = _iv_rec39(rid, cls, label, state, intended, violated,
                      node, path, facts, revs, f"hiv39:{cls}",
                      "iv39_holdout", "template_instance_v39_holdout")
        r["split"] = "held_out_v39"
        iv_recs.append(r)
    iv_kept, iv_drops = V4.validate4(iv_recs, "iv39_holdout")

    srte_recs = []
    for template, variant, sentence, before, after, edits, edited in \
            _crypto3_scenarios(holdout=True):
        sr, te = _srte_pair39(
            f"V39-HSR-{len(srte_recs) + 1:03d}",
            f"V39-HTE-{len(srte_recs) + 2:03d}",
            template, variant, sentence, before, after, edits,
            edited, facts, revs, "srte39_holdout",
            "template_instance_v39_holdout", "hscen39")
        for r in (sr, te):
            r["split"] = "held_out_v39"
        srte_recs += [sr, te]
    srte_kept, srte_drops = V4.validate4(
        srte_recs, "srte39_holdout", applier=V4.apply_edit)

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
PART_NAMES = ("iv_crypto_headroom", "srte_crypto_headroom")


def gen_finalize() -> dict:
    import subprocess
    parts = {}
    for name in PART_NAMES:
        p = PARTS / f"{name}.jsonl"
        if not p.exists():
            raise SystemExit(f"missing part file {p}")
        parts[name] = load_jsonl(p)
    all_v39 = [r for name in PART_NAMES for r in parts[name]]
    ids = [r["id"] for r in all_v39]
    if len(ids) != len(set(ids)):
        raise SystemExit("duplicate record ids across v39 parts")
    train_add = sorted((r for r in all_v39 if r["split"] == "train"),
                       key=lambda r: r["id"])
    dev_add = sorted((r for r in all_v39 if r["split"] == "dev"),
                     key=lambda r: r["id"])
    for fname, recs in (("train_v39_additions.jsonl", train_add),
                        ("dev_v39_additions.jsonl", dev_add)):
        (CORPUS / fname).write_text(
            "".join(json.dumps(r) + "\n" for r in recs))
    holdout = load_jsonl(HOLDOUT_FILE)

    def coverage(files, out_name):
        cov_out = Path(f"/tmp/v39cov/{out_name}")
        cov_out.parent.mkdir(parents=True, exist_ok=True)
        cmd = [sys.executable, str(HERE / "v3_coverage.py"),
               "--cache", str(V4.COV_CACHE),
               "--files"] + [str(f) for f in files] + \
              ["--out", str(cov_out)]
        subprocess.run(cmd, check=True, capture_output=True,
                       text=True)
        return json.loads(cov_out.read_text())

    base_files = [CORPUS / "train_v3_combined.jsonl"]
    for n in range(4, 39):
        base_files += [CORPUS / f"train_v{n}_additions.jsonl",
                       CORPUS / f"dev_v{n}_additions.jsonl"]
    before = coverage(base_files, "before39.json")
    after = coverage(base_files + [CORPUS / "train_v39_additions.jsonl",
                                   CORPUS / "dev_v39_additions.jsonl"],
                     "after39.json")
    addendum = {
        "corpus": "v39 additions (tranche 37, DEPTH, IV + SR/TE, "
                  "crypto headroom only; train/dev only; "
                  "benchmark v1, corpora v1-v38 and holdouts "
                  "v3-v38 frozen, untouched; no new combined file "
                  "— the v3 combined train remains the checkpoint)",
        "generator": "gen_corpus_v39.py",
        "plan": "yang-learn/CORPUS_V39_PLAN.md",
        "build_log": "yang-learn/corpus/BUILD_V39_LOG.md",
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
        "held_out_v39": {
            "total": len(holdout),
            "by_family": dict(Counter(
                r["family"] for r in holdout)),
            "file": "holdout_v39.jsonl",
            "overlap": "zero prompts shared with any v1-v38 "
                       "train/dev file, holdout-v3..v38 or "
                       "benchmark v1 (gated in-generator; "
                       "independently verified by "
                       "verify_v39_holdout.py)"},
        "coverage_strict": {
            "rule": "v3_coverage.py direct-evidence accounting",
            "denominator_raw": 154052,
            "denominator_normalized": 68248,
            "before_v39_raw": before["covered_strict_count"],
            "before_v39_normalized":
                before["covered_strict_normalized"],
            "with_v39_additions_raw": after["covered_strict_count"],
            "with_v39_additions_normalized":
                after["covered_strict_normalized"],
            "goal_raw_50pct": 77026},
        "tokens": {
            "note": "not computed in this build (same as v4-v38): "
                    "the Qwen tokenizer file used for v3 counts no "
                    "longer exists on this VM; record counts and "
                    "coverage are the reported metrics"},
        "validation": "verdicts via yangson against the scoped "
                      "library (unmodified) for every IV/SR/TE "
                      "record; SR/TE additionally apply-checked "
                      "with the v4 transparent-path applier; every "
                      "batch independently verified by fresh "
                      "checker code (verify_v39_holdout.py, "
                      "verify_v39_iv.py, verify_v39_srte.py); all "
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
            "RS was also skipped in v39: crypto headroom RS "
            "profiles are deferred to v40 (plan §3)."]}
    (CORPUS / "manifest_v39_addendum.json").write_text(
        json.dumps(addendum, indent=1))
    return report("finalize", {
        "train_additions": len(train_add),
        "dev_additions": len(dev_add),
        "holdout_v39": len(holdout),
        "coverage_before": [before["covered_strict_count"],
                            before["covered_strict_normalized"]],
        "coverage_after": [after["covered_strict_count"],
                           after["covered_strict_normalized"]]})


BATCHES = {"holdout": gen_holdout, "iv_crypto_headroom": gen_iv,
           "srte_crypto_headroom": gen_srte}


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
