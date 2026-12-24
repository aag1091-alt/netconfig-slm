# NetConfig SLM

[NetConfig research](https://www.avinashgosavi.com/netconfig/) by [Avinash Gosavi](https://www.avinashgosavi.com/about/) ([aag1091](https://huggingface.co/aag1091)) · [Read the recovery analysis](https://www.avinashgosavi.com/post/netconfig-recovery-verification/) · [Share your agent results](https://github.com/aag1091-alt/netconfig-openenv/issues/1)

NetConfig studies how small models turn network requests into proposed configuration changes. The examples use Cisco IOS XE. Check each proposal offline before using it on real equipment.

[Inkling v372 results](yang-learn/inkling-v372/) · v71 remains the reference. The newer run passed 200/214 NetConfig questions and missed every conflict flag.

## Choose a starting point

| I want to | Start here |
|---|---|
| Run the latest Mini builds with loadable skills | [Mini v12](mini-tasks/skills-v12/) · [Verified downloads](https://huggingface.co/aag1091/NetConfig-Mini-1M) · [Study results](mini-tasks/skills-v12/mini-skills-v12.csv) |
| See where learned decisions help and where rules win | [Mini Tasks v2](mini-tasks/v2/) · [512 requests, eight builds and matched controls](mini-tasks/v2/systems.csv) |
| Check six small offline network tasks or compare 500K through 10M | [Mini Tasks v1](mini-tasks/v1/) · [Model downloads](https://huggingface.co/aag1091/NetConfig-Mini-1M) · [Scores and controls](mini-tasks/v1/mini-scores.csv) |
| Draft Cisco CLI from English | [Qwen3-4B](https://huggingface.co/aag1091/netconfig-slm-qwen3-4b) and [training examples](https://huggingface.co/datasets/aag1091/netconfig-slm-dataset) |
| Check YANG settings or propose edits | [Inkling 2 Mini adapters](https://huggingface.co/aag1091/netconfig-yang-inkling-2-mini) |
| Compare models on 648 cases | [Stateful Bench](https://github.com/aag1091-alt/netconfig-stateful-bench) and [NetConfEval instructions](https://github.com/aag1091-alt/netconfig-stateful-bench/blob/main/NETCONFEVAL.md) |
| Reproduce Tables III and IV and the embedded hardware results | [Mini lab](yang-learn/mini-lab/README.md), [hardware](yang-learn/mini-lab/hardware/README.md) and [paper sources](paper/README.md) |
| Benchmark the 1M VLAN planner on CPU or Jetson | [Trial 116 kit](yang-learn/jetson-mini-1m/README.md) |
| Review the balanced VLAN training experiments | [Training notes](yang-learn/edge-study/TRAINING.md) and [diagnostics](yang-learn/edge-study/balanced-runs/diagnostics/README.md) |
| Explore small VLAN planners | [Mini study](yang-learn/edge-study/README.md) and [training tools](yang-learn/edge-training/README.md) |
| Try an agent in a simulator | [OpenEnv](https://github.com/aag1091-alt/netconfig-openenv) |

See the [archive guide](CHANGELOG.md) for earlier branches, cited revisions and raw run logs. See the [published comparison](yang-learn/edge-study/tinker-comparison/README.md) for the reported results.

## How a planner works

Suppose an operator requests a new voice VLAN for a desk phone. The planner needs the current port settings, the requested VLAN and permission to replace any existing voice assignment. If permission is missing, it should ask before making any edit.

See the [plan contract](docs/PLAN_CONTRACT.md), [plan engine](src/plan/) and [roadmap](docs/ROADMAP.md).

## What the scores mean

The CLI model matched 233 of 252 held-out requests after review. The [135M VLAN adapter](https://huggingface.co/aag1091/netconfig-mini-smollm2-135m) asked for clarification every time and matched 32 of 192 development requests. These tasks use different inputs and scoring rules.

[Progress log](https://slm.aag1091.com) · [Research background](https://avinashgosavi.com/post/building-a-purpose-built-small-model-the-prework/) · Apache 2.0

## Related results for NetConfig YANG · Inkling 2 Mini

Each NetConfig YANG adapter answered the same 648 public cases in Stateful Bench v0.2.0. Each column shows the percentage of cases passed. **Bold** marks the best score in that column.

| Checkpoint | YANG (300) | Conflicts (148) | Reconciliation (96) | Composition (104) |
|---|---:|---:|---:|---:|
| v71 | **94.3%** | 11.5% | 33.3% | 46.2% |
| v98 | 86.0% | **41.9%** | **53.1%** | 83.7% |
| v143 | 89.3% | 3.4% | 49.0% | **89.4%** |
| v247-control† | 92.7% | 18.9% | 16.7% | 20.2% |
| v247-blend† | 91.0% | 13.5% | 0.0% | 23.1% |
| v270 | 83.3% | 7.4% | 7.3% | 72.1% |
| v371† | 83.7% | 6.8% | 40.6% | 70.2% |

† We matched these three names using Tinker timestamps, training order and upload dates. Their weight hashes were not verified.

v71 led on YANG. v98 led on exact conflict detection and reconciliation. v143 led on composition. All seven missed every one of the 32 reconciliation cases that required edits.

[Results and method](https://github.com/aag1091-alt/netconfig-stateful-bench/blob/main/results/inkling-648/REPORT.md) · [Score table CSV](https://github.com/aag1091-alt/netconfig-stateful-bench/blob/main/results/inkling-648/comparison.csv)
