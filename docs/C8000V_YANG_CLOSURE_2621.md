# Catalyst 8000V — YANG closure for the shared routed IPv4 edit (26.2.1)

**Evidence label: published-schema evidence only.**
This is an offline verification against Cisco's published 26.2.1
bundle in `bundles/xe-2621/`. It is NOT a live-device capture, NOT
lab readback, and NOT device acceptance. Live readback still awaits
CML access (see `docs/TWO_DEVICE_PILOT_8000V.md`). No reserved
(portability-track holdout) cases were read or generated, and no
training was touched, by this prep.

Prepared 2026-12-08, per board #364. Pilot case in scope: Case 1 of
the two-device pilot — configure an IPv4 address on an existing
routed interface, preserve all unrelated settings, on both
Catalyst 9000 (T1) and Catalyst 8000V (T2).

## 1. Capability ↔ YANG-set consistency (c8000v, published samples)

Sources (pinned bundle `bundles/xe-2621/`):

| File | Bytes | sha256 |
|------|-------|--------|
| `capability-c8000v.xml` | 53,309 | `7ff1bd371d2ddf97809e3b78bc260ae4f9804f081f019c4bc8c1b23f044a88aa` |
| `yang-set-c8000v.xml` | 292,227 | `5f12d96505e28e3f97c75db77edf6701bd0fcc614a6a0ee66987d93dad1b4b73` |

Findings:

- The capability hello advertises yang-library 1.0/1.1 with
  module-set-id `cf6858da705562db642580f9cd4f4d9a`, which **exactly
  matches** the `<module-set-id>` in `yang-set-c8000v.xml`. The two
  published samples are an internally consistent pair.
- Capability file: 371 `<capability>` entries, 354 of them module
  capabilities. **0** capability modules are absent from the
  YANG-set, and **0** revision mismatches on the modules present in
  both files.
- As with cat9k, the hello does **not** enumerate the
  `Cisco-IOS-XE-*` modules (including `Cisco-IOS-XE-native`): the
  YANG-set is the enumeration. The YANG-set carries 729 `<module>`
  entries. Anyone reading the hello alone would miss the native
  model entirely — this is a property of the published samples,
  not a gap in the router inventory.
- NETCONF base capabilities in the hello include writable-running,
  candidate, rollback-on-error, validate 1.0/1.1, xpath,
  notification, partial-lock, with-defaults — i.e. the published
  sample claims the operations an edit-config workflow needs.
  Device truth for these is still pending (Section 4).

## 2. Edit path (native model)

Assumed native path, matching the existing corpus target:

```
/native/interface/GigabitEthernet[name]/ip/address/primary/address
/native/interface/GigabitEthernet[name]/ip/address/primary/mask
/native/interface/GigabitEthernet[name]/ip/address/secondary[address]/{mask,secondary}
```

- `GigabitEthernet` list (key `name`, pattern
  `(0|[1-9][0-9]*)(/(0|[1-9][0-9]*))*(\.[0-9]*)?`) and the
  `interface-common-grouping` that carries the `ip` container are
  both defined in submodule `Cisco-IOS-XE-interfaces`.
- Inside that grouping: `ip/address` is a choice
  (fixed / dhcp / …); the fixed case holds `primary{address,mask}`
  and the `secondary` list. `address` and `mask` are both
  `inet:ipv4-address`.
- Must constraints on `primary/address` (published schema):
  switchport must be false/absent
  (`../../../../switchport-conf/switchport`), and a subinterface
  (name containing `.`) requires dot1Q encapsulation, ATM, Serial,
  MFR or Bundle context. The VRF-forwarding musts cross-reference
  `/native/vrf/definition[…]`, whose grouping
  (`config-vrf-definition-grouping`) is defined in submodule
  `Cisco-IOS-XE-ip` — one reason the load closure below includes
  the `ip` submodule even for a non-VRF edit.

## 3. Required module / revision closure

### 3a. Load closure — what a validator must load to parse `native`

Import/include closure of `Cisco-IOS-XE-native` in the bundle:
17 (sub)modules, **every file present in the bundle, every latest
revision matching the c8000v YANG-set** (top-level entry or the
native submodule list, as applicable):

| Module | Kind | Revision | Conformance (c8000v set) |
|--------|------|----------|--------------------------|
| Cisco-IOS-XE-native | module | 2026-08-01 | implement |
| Cisco-IOS-XE-interfaces | submodule of native | 2026-08-01 | (via native) |
| Cisco-IOS-XE-ip | submodule of native | 2026-08-01 | (via native) |
| Cisco-IOS-XE-ipv6 | submodule of native | 2026-08-01 | (via native) |
| Cisco-IOS-XE-hsrp | submodule of native | 2026-02-01 | (via native) |
| Cisco-IOS-XE-license | submodule of native | 2026-08-01 | (via native) |
| Cisco-IOS-XE-line | submodule of native | 2026-08-01 | (via native) |
| Cisco-IOS-XE-location | submodule of native | 2022-11-01 | (via native) |
| Cisco-IOS-XE-logging | submodule of native | 2026-02-01 | (via native) |
| Cisco-IOS-XE-parser | submodule of native | 2024-11-01 | (via native) |
| Cisco-IOS-XE-transceiver-monitor | submodule of native | 2022-11-01 | (via native) |
| Cisco-IOS-XE-transport | submodule of native | 2024-11-01 | (via native) |
| Cisco-IOS-XE-types | module | 2026-08-01 | import |
| Cisco-IOS-XE-interface-common | module | 2026-08-01 | import |
| Cisco-IOS-XE-features | module | 2026-08-01 | implement |
| ietf-inet-types | module | 2013-07-15 | import |
| cisco-semver | module | 2019-03-20 | implement |

Parse check: pyang 2.7.1 loaded `Cisco-IOS-XE-native.yang` plus
all 24 c8000v deviation modules listed in §3b from the bundle —
exit 0, no errors reported.

### 3b. Deviation closure for `native` on c8000v

The c8000v YANG-set lists 24 deviation modules against
`Cisco-IOS-XE-native` 2026-08-01 (vs 28 on cat9k; cat9k-only
entries include `interfaces-cat9k`, `switch`, `switchport`,
`ethernet-cat9k`, `device-tracking-cat9k`, `vrrp` deviations —
none of which are in the c8000v set):

aaa 2025-07-01 · cdp 2026-08-01 · cef 2024-11-01 ·
cts-routing 2022-11-01 · dhcp 2026-08-01 · dialer 2022-11-01 ·
flow *(no revision — the bundle file likewise has no revision
statement)* · interfaces 2026-08-01 · line-common 2023-11-01 ·
line 2022-11-01 · lisp 2022-11-01 · logging 2024-07-01 ·
nd 2022-11-01 · ospf 2026-08-01 · ospfv3 2023-07-01 ·
perf-measure 2024-03-01 · pnp *(no revision, as above)* ·
policy 2022-11-01 · policy-vxe 2024-11-01 ·
port-channel 2026-08-01 · port-channel-unsupported 2026-08-01 ·
sanet 2022-11-01 · snmp 2024-11-01 · vlan-vxe 2024-11-01

Edit-specific deviation check:
`Cisco-IOS-XE-interfaces-deviation` 2026-08-01 (46 deviations)
does **not** touch `GigabitEthernet/ip/address/primary` (or
`…/address` at all for GigabitEthernet). Its address-related
deviations are `not-supported` for
`ip/address-choice/forward/forward` on other interface types
(AppGigabitEthernet and Wlan-GigabitEthernet included, plain
GigabitEthernet not). The cat9k-only
`Cisco-IOS-XE-interfaces-cat9k-deviation` touches only
`…/description` leaves — also not this edit. So on published
schema, the primary-IPv4 path is deviation-free on both targets.

### 3c. Platform delta relevant to this edit

- Common modules: **0 revision differences** between the c8000v
  and cat9k YANG-sets for modules present in both.
- `Cisco-IOS-XE-features` is 2026-08-01 on both, but the declared
  feature lists differ (c8000v: 22 features incl.
  `routing-platform`, `enforcement-routing-platform`; cat9k: 41
  incl. `switching-platform`, `vlan`, `ip-forward`). These are the
  module's declared features in the published sets — **not** a
  capture of features enabled on a live node.
- The alternative IETF path is also present in both sets with
  identical revisions if the pilot ever chose it instead of
  native: `ietf-interfaces` 2014-05-08 and `ietf-ip` 2014-06-16,
  both with deviation `cisco-xe-ietf-ip-deviation` 2016-08-10.
  The pilot matrix as drafted uses the native path; the IETF
  path is recorded here only as an available alternative.

## 4. Unknowns — explicitly NOT settled by published schema

1. **Live module-set-id.** Whether a real CML 8000V node's
   yang-library id equals `cf6858da705562db642580f9cd4f4d9a`, and
   whether any on-device revision / feature / deviation differs
   from the published sample. Needs the live hello +
   modules-state diff (pilot steps 2–4) — PENDING CML.
2. **Enabled features on the node.** Which `Cisco-IOS-XE-features`
   features are actually enabled gates feature-guarded nodes
   around the interface tree; the published set does not say.
3. **Interface inventory on the virtual router.** Which interface
   types/names a CML 8000V node actually presents (e.g.
   GigabitEthernet numbering) — the schema lists many types the
   virtual node will not have.
4. **Switchport must on a router.** Published schema requires
   switchport false/absent before an IP address; whether the
   router's schema instance carries `switchport-conf` at all, and
   how the device enforces it, is device behaviour — PENDING.
5. **Blank-revision deviations.** `flow` and `pnp` deviations
   carry no revision in either the YANG-set or the bundle files;
   a live `get-schema` is the only way to confirm their content.
   Neither touches this edit's path on published schema.
6. **Device acceptance.** Schema validity ≠ device acceptance.
   No edit has been applied to any 8000V; Case 1 / Case 6 lab
   readback remains PENDING, virtual-only when it exists.

## 5. Bottom line

Offline prep is complete for Case 1: the published c8000v
capability and YANG-set are mutually consistent (matching
module-set-id, no missing capability modules, no revision
mismatches), the native load closure is 17 (sub)modules all
present at the YANG-set revisions and parses clean with the full
c8000v deviation set, and no published deviation touches the
GigabitEthernet primary-IPv4 path. Everything device-dependent
remains PENDING on CML access, exactly as in the pilot draft.
