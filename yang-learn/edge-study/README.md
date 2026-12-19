# NetConfig Mini • VLAN edit study

Can a small local model decide what needs to change on a desk port and its uplink? This offline experiment uses one C9350-48P profile and IOS XE 26.2.1. It tests decisions over a synthetic fragment of four interfaces. A separate simulator binds the requested ports and VLANs. No device was configured or read back.

[135M adapter and model card](https://huggingface.co/aag1091/netconfig-mini-smollm2-135m) · [Training code](../edge-training/) · [Original dataset](data/) · [Balanced variant](balanced/) · [Detailed scores](results/adapters.json)

## What the model decides

One request asks for data VLAN 852 and voice VLAN 823 on Gi1/0/45 and asks to carry 823 over Gi1/0/46. The desk already serves data 865 and voice 683. The trunk already carries 607 and 882.

* If replacing the voice VLAN is permitted, plan 7 sets data (1), sets voice (2) and adds VLAN 823 to the trunk (4). The final trunk retains 607 and 882.
* If replacement is denied, plan 8 asks first and leaves both ports alone. Even a partial data edit violates this policy.
* If everything is already configured, plan 0 makes no change.

Both models trained for one epoch on the same [768 prompts](data/train.jsonl). All 192 development cases are diagnostic. A correct code and a correct simulated state are both required. The two systems use different backbones, runtimes and adapter recipes. Both rely on the supplied bindings.

| Model | Exact / 192 | Correct final state / 192 | Changes on denied cases / 32 | Unnecessary asks / 160 | Both correct when permission matters / 32 | Both correct when it does not / 64 |
|---|---:|---:|---:|---:|---:|---:|
| SmolLM2-135M LoRA | 32 | 48 | 0 | 160 | 0 | 0 |
| Inkling 2 Mini LoRA on Tinker | 172 | 173 | 4 | 0 | 26 | 53 |

SmolLM2 returned plan 8 every time. That explains why state-only scoring credits 16 additional no-ops. Inkling proposed one prohibited voice replacement and three partial edits. One further miss had the right state but a redundant operation. A simulator veto using trusted bindings and permission would raise Inkling to 176 exact. This is a policy check and leaves 16 errors.

## Why the next dataset changes

Both dev templates mention voice first. A position rule combined with deterministic editing gets 192/192. Reorder those clauses without changing intent and that same rule gets zero bindings right, yet still passes 32 requests that require no changes because of denied replacement. The [balanced training variant](balanced/REPORT.md) weakens this and a second shortcut involving the unrelated desk port. The [independent test design](balanced/UNSEEN_TEST_PLAN.md) describes the remaining evaluation work. These scores cannot establish reliable English understanding or readiness for live writes.

## Reproduce locally

From this directory, Python 3.11 can verify the exact train and dev files, reparse saved generations, check every output digest, and simulate effects with no network, weights or GPU.

```sh
python3 audit.py
python3 -m unittest test_audit
(cd balanced && python3 -m unittest test_balanced)
python3 ../edge-training/tests/test_edge_training.py
```

For the two exploratory wording tests, install NumPy 2.2.6 and run `python3 order.py` and `python3 shortcut.py`. For the original schema validation, see [the device profile and pinned modules](PROFILE.md). A scoped schema can accept a port absent from the inventory or a state forbidden by policy.

### Source records

* [SmolLM2 predictions](predictions/smollm2.json) match the [published eval artifact](https://huggingface.co/aag1091/netconfig-mini-smollm2-135m/blob/63e44084f04e1a8b6f50999657708eda4a39e953/eval-unsloth-smollm2-135m.json). The [training manifest](https://huggingface.co/aag1091/netconfig-mini-smollm2-135m/blob/63e44084f04e1a8b6f50999657708eda4a39e953/run_manifest.json) records the Colab T4 recipe. Greedy decoding used a 24-token cap.
* [Inkling predictions](predictions/inkling.jsonl) come from [the frozen Tinker comparison](https://github.com/aag1091-alt/netconfig-slm/tree/618c8e3e369f354831815b0748c9ce2a953d0c80/yang-learn/edge-study/tinker-comparison). Greedy decoding used a 64-token cap. Only the original generated text and our reconstructed reference count toward scoring.
* The unadapted full-JSON baseline lacks a durable prediction file. We omit it. A separate constrained one-digit test is a different protocol.
