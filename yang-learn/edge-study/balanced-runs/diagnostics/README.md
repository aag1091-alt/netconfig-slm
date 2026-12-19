# Reordered dev diagnostic set — DIAGNOSTIC ONLY

**This is a diagnostic set, not a holdout.** It is derived from the original
v1 dev set (`yang-learn/edge-study/data/dev.jsonl`), which both adapter
families (Inkling via Tinker, SmolLM2 via Unsloth/Colab) have already been
evaluated on. It must never be used for training, and scores on it are not
held-out evidence — they only isolate the effect of request word order.
The sealed independent holdout does not exist yet and is not touched by
anything in this directory.

## What it is

`dev_reordered.jsonl` holds the same 192 dev cases, in the same order, with
the same ids and the same gold targets as `data/dev.jsonl`. The only change
is the request sentence inside each prompt: it is replaced by the ALT
template from `order.py`, which states the data VLAN **before** the voice
VLAN. (Both original dev templates mention voice first — the property the
positional shortcut exploits.) The prompt header, the rendered port state,
and the voice-replacement line are byte-identical to the originals in all
192 records; only the request line differs.

`order.py` picks the template by dev-group parity
(`ALT[int(group.split('-')[1]) % 2]`), so even groups (dev-00/02/04/06,
96 cases) use ALT[0] and odd groups (dev-01/03/05/07, 96 cases) use ALT[1]:

- ALT[0]: `The workstation at {port} needs VLAN {d} and its handset needs VLAN {v}. Let {v} through {link}.`
- ALT[1]: `The desk needs data VLAN {d}. Carry VLAN {v} across {link} for the phone at {port}.`

## Provenance

- Source of the reordering: commit `33ce7df` on `main`,
  `yang-learn/edge-study/order.py` (extracted read-only with `git show`;
  main was not checked out or merged).
- Base cases: `scenes.generate('dev')` from that same commit (seed 75329;
  `scenes.py` and `oracle.py` at `33ce7df` are identical to this branch's
  copies).
- Gold targets: `oracle.expected(case)` — the study's own oracle.
  Reordering replaces only the request wording; goal, state and the
  replacement-permission flag are untouched, so gold carries over exactly
  as `order.py`'s own `run()` computes it. Targets are identical to
  `data/dev.jsonl` record-for-record (verified).

## Generation

```
cd yang-learn/edge-study/balanced-runs/diagnostics
python3 generate_reordered.py
```

The generator first gates on reconstruction: `generate('dev')` + `render`
+ `expected` must reproduce `data/dev.jsonl` exactly (ids 192/192, prompts
192/192 byte-for-byte, targets 192/192) before any reordered record is
emitted. Requires git and a python3 with numpy importable (order.py's
`shortcut` import needs it; no solver is run).

## Verification (at build time)

- Count: 192 records, 192 unique prompts, ids equal to the original dev
  ids in the same order.
- Plan distribution — identical to the original dev, as expected, since
  reordering changes wording only:

  | plan | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
  |------|---|---|---|---|---|---|---|---|---|
  | count | 16 | 16 | 24 | 24 | 16 | 16 | 24 | 24 | 32 |

- Verbatim prompt overlap: 0 against the original dev prompts, 0 against
  `balanced/data/variant_sample.jsonl`, 0 against
  `balanced/data/variant_train.jsonl`, 0 against `data/train.jsonl`.

## Artifact

- File: `dev_reordered.jsonl` (182,272 bytes, records shaped exactly like
  `data/dev.jsonl`: `{"id", "prompt", "target": {"plan": n}}`)
- SHA-256: `e840a663f31fc029049bef425d626941d8b34359f361c8642076d7d87c427874`
