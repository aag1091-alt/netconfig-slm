# NetConfig SLM

[NetConfig research](https://www.avinashgosavi.com/netconfig/) by [Avinash Gosavi](https://www.avinashgosavi.com/about/) ([aag1091](https://huggingface.co/aag1091)) · [Read the recovery analysis](https://www.avinashgosavi.com/post/netconfig-recovery-verification/) · [Share your agent results](https://github.com/aag1091-alt/netconfig-openenv/issues/1)

NetConfig studies how small models turn network requests into proposed configuration changes. The examples use Cisco IOS XE. Check each proposal offline before using it on real equipment.

## Choose a starting point

| I want to | Start here |
|---|---|
| Draft Cisco CLI from English | [Qwen3-4B](https://huggingface.co/aag1091/netconfig-slm-qwen3-4b) and [training examples](https://huggingface.co/datasets/aag1091/netconfig-slm-dataset) |
| Check YANG settings or propose edits | [Inkling 2 Mini adapters](https://huggingface.co/aag1091/netconfig-yang-inkling-2-mini) |
| Compare models on 648 cases | [Stateful Bench](https://github.com/aag1091-alt/netconfig-stateful-bench) and [NetConfEval instructions](https://github.com/aag1091-alt/netconfig-stateful-bench/blob/main/NETCONFEVAL.md) |
| Explore small VLAN planners | [Mini study](yang-learn/edge-study/README.md) and [training tools](yang-learn/edge-training/README.md) |
| Try an agent in a simulator | [OpenEnv](https://github.com/aag1091-alt/netconfig-openenv) |

## How a planner works

Suppose an operator requests a new voice VLAN for a desk phone. The planner needs the current port settings, the requested VLAN and permission to replace any existing voice assignment. If permission is missing, it should ask before making any edit.

See the [plan contract](docs/PLAN_CONTRACT.md), [plan engine](src/plan/) and [roadmap](docs/ROADMAP.md).

## What the scores mean

The CLI model matched 233 of 252 held-out requests after review. The [135M VLAN adapter](https://huggingface.co/aag1091/netconfig-mini-smollm2-135m) asked for clarification every time and matched 32 of 192 development requests. These tasks use different inputs and scoring rules.

[Progress log](https://slm.aag1091.com) · [Research background](https://avinashgosavi.com/post/building-a-purpose-built-small-model-the-prework/) · Apache 2.0
