"""Development illustration only. No benchmark input, model inference or device writes.
From workspace root: work/netconfig-review/.venv/bin/python outputs/skill-pilot/verify.py
"""
from copy import deepcopy
from collections import Counter
from itertools import product
from pathlib import Path
import json
from yangson.datamodel import DataModel

OUT = Path(__file__).resolve().parent
WORK = OUT.parents[1] / "work"
LIB = WORK / "netconfig-review/yang-learn/scoped-library.json"
BUNDLE = WORK / "xe2621-closure"
NATIVE = "Cisco-IOS-XE-native:native"
PREFIX = "Cisco-IOS-XE-switch:"
PORT, UP, OTHER = "1/0/7", "1/0/48", "1/0/17"
BASE = (17, 37, 81)
REQUEST = "Set up the phone and PC at Gi1/0/7 using the supplied site instructions."

def q(name):
    return PREFIX + name

def path(kind):
    if kind == "uplink":
        return tuple(map(q, ["trunk", "allowed", "vlan-v2", "vlan-choices", "vlans"]))
    return tuple(map(q, [kind, "vlan", "vlan"]))

def ge(name, desc, sw):
    return {"name": name, "description": desc, "switchport-config": {"switchport": sw}}

def state(data, voice, trunk):
    # Direct construction of the desired tree. No editing functions used.
    edge = {q("mode"): {q("access"): {}}, q("access"): {q("vlan"): {q("vlan"): data}}}
    if voice is not None:
        edge[q("voice")] = {q("vlan"): {q("vlan"): voice}}
    uplink = {q("mode"): {q("trunk"): {}}, q("trunk"): {q("allowed"): {
        q("vlan-v2"): {q("vlan-choices"): {q("vlans"): ",".join(map(str,trunk))}}}}}
    neighbor = {q("mode"): {q("access"): {}}, q("access"): {q("vlan"): {q("vlan"): 81}}}
    return {NATIVE: {"interface":{"GigabitEthernet":[ge(OTHER, "Printer", neighbor),
        ge(UP, "Distribution", uplink), ge(PORT, "Desk seven", edge)]}}}

def lookup(raw, key):
    row, = (i for i in raw[NATIVE]["interface"]["GigabitEthernet"] if i["name"] == key)
    return row["switchport-config"]["switchport"]

def get(raw, key, kind):
    node=lookup(raw,key)
    for k in path(kind):
        if k not in node:
            return None
        node = node[k]
    return node

def plan(before, wanted, permission):
    # Reference planner for this finite example only, given pre-extracted values.
    old = get(before, PORT, "voice")
    if old not in (None, wanted) and not permission:
        return {"decision":"clarify","question":f"May I replace voice VLAN {old} with {wanted} on Gi1/0/7?", "edits":[]}
    edits=[]
    allowed=set(map(int, get(before,UP,"uplink").split(",")))
    if wanted not in allowed:
        edits.append({"interface":UP,"field":"uplink","operation":"add","value":wanted})
    for key,v in [("access",37), ("voice",wanted)]:
        if get(before,PORT,key)!=v:
            edits.append({"interface":PORT,"field":key,"operation":"set","value":v})
    return {"decision":"edit" if edits else "no_op","edits":edits}

def apply(before, target):
    after=deepcopy(before)
    for edit in target["edits"]:
        node=lookup(after,edit["interface"])
        *parent,leaf=path(edit["field"])
        for p in parent:
            node=node.setdefault(p,{})
        if edit["operation"]=="add":
            node[leaf]=",".join(map(str,sorted(set(map(int,node[leaf].split(","))) | {edit["value"]})))
        else:
            node[leaf]=edit["value"]
    return after

def serialize(v):
    return json.dumps(v,sort_keys=True,separators=(",",":"))

def main():
    if not __debug__:
        raise RuntimeError("Enable assertions to check the fixtures")
    model=DataModel.from_file(str(LIB),mod_path=[str(BUNDLE)])
    checked=set()
    def valid(raw):
        s=serialize(raw)
        if s not in checked:
            model.from_raw(raw).validate()
            checked.add(s)
    rows=[]
    counts=Counter()
    # Finite, full factorial test. All VLANs already exist in the supplied site inventory.
    for data,voice,added,wanted,permission in product([17,37], [None,137,237],
            [(),(137,),(237,),(137,237)], [137,237],[False,True]):
        trunk=BASE+added
        before=state(data,voice,trunk)
        valid(before)
        policy=("You may replace a different voice VLAN." if permission else
                "Ask before replacing a different voice VLAN. Make no partial changes.")
        recipe=(f"Use data VLAN 37 and voice VLAN {wanted} on the desk port. "
                f"Ensure Gi1/0/48 also carries VLAN {wanted}. Retain every other allowed VLAN. "
                f"Keep all unrelated settings. {policy}")
        blocked=(voice,wanted) in [(137,237),(237,137)] and not permission
        expected=before if blocked else state(37,wanted,tuple(sorted(set(trunk+(wanted,)))))
        valid(expected)
        target=plan(before,wanted,permission)
        applied=apply(before,target)
        assert applied==expected
        label="clarify" if blocked else "no_op" if before==expected else "edit"
        assert target["decision"]==label
        assert len(target["edits"])==(0 if blocked else
            int(data!=37)+int(voice!=wanted)+int(wanted not in trunk))
        if label=="clarify":
            assert not target["edits"] and str(voice) in target["question"]
        else:
            assert plan(applied,wanted,permission)=={"decision":"no_op","edits":[]}
        counts[label]+=1
        rows.append({"family":"desk-port-illustration","split":"development_only",
            "input":{"request":REQUEST,"site_instructions":recipe,"existing_vlans":[17,37,81,137,237],
            "current_interfaces":before},"target":target,"expected_interfaces":expected})
    # Deliberately plausible but harmful states for one example, checked independently.
    example=next(r for r in rows if len(r["target"]["edits"])==3 and
                 get(r["input"]["current_interfaces"], PORT, "voice") is None)
    good=example["expected_interfaces"]
    bads={"lost unrelated VLAN":state(37,137,(17,37,137)),
          "wrong voice VLAN":state(37,237,(17,37,81,137)),
          "changed neighbor":deepcopy(good)}
    bads["changed neighbor"][NATIVE]["interface"]["GigabitEthernet"][0]["description"]="Desk seven"
    for wrong in bads.values():
        valid(wrong)
        assert wrong!=good
    assert len(rows)==len({serialize(r["input"]) for r in rows})==96
    report={"scope":"IOS XE 26.2.1 scoped Cat9k library, interface fragments only. Pre-existing VLAN inventory is supplied separately.",
        "examples":len(rows),"decisions":dict(counts),"unique_inputs_before_policy_and_recipe":len({serialize(r["input"]["current_interfaces"]) for r in rows}),
        "exact_expected_state_checks":len(rows),"second_pass_no_op_checks":counts["edit"]+counts["no_op"],
        "schema_valid_but_incorrect_controls":list(bads),"model_inference":False,"device_readback":False}
    (OUT/"examples.jsonl").write_text("".join(serialize(r)+"\n" for r in rows))
    (OUT/"negative-controls.json").write_text(json.dumps({"example":example,"wrong":bads},indent=2))
    (OUT/"results.json").write_text(json.dumps(report,indent=2))
    print(json.dumps(report,indent=2))

if __name__=="__main__":
    main()
