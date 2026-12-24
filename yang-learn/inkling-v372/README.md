# Inkling 2 Mini v372 versus v71

24 December 2026 · Offline evaluation · Results only

**Keep v71 as the reference.** On 214 NetConfig questions, v372 gained three answers and lost six. On the conflict test, 1,677 of 1,680 answers lacked a usable flag under the historical scorer. All three remaining flags were wrong. The 100% coverage figure measures eligible schema declarations in the corpus, not prediction accuracy.

| Matched measure | v71 archived | v372 | Change (percentage points) |
|---|---:|---:|---:|
| NetConfig, preferred subset | 203/214 | 200/214 | −1.40 |
| NetConfig, original | 206/217 | 203/217 | −1.38 |
| Step 1 translation mean | 98.21% | 44.92% | −53.29 |
| Step 1 conflict mean | 94.57% | 0.05% | −94.52 |
| Conflict flag accuracy | 1,631/1,680 | 0/1,680 | −97.08 |
| Translation exact specification | 1,568/1,665 | 345/1,665 | −73.45 |
| Conflict exact specification | 1,457/1,680 | 0/1,680 | −86.73 |

Means give partial credit for expected entries. A waypoint key can earn credit even with the wrong list. Exact specification scores compare normalized objects separately from the conflict flag. Deltas use paired scores before percentage rounding. These are single-turn outputs without Mini skills or repair. They provide no device safety evidence.

## What failed

The archived scorer crashed on three v372 translation responses with a list of objects or lists in the waypoint field. An isolated replay treated those three responses as empty failures with zero credit, keeping every denominator and all original files intact. The same guard caught no other responses. The four archived v71 score files reproduced exactly. The guarded historical scorer recorded 633 translation format errors for v372 versus 10 for v71, and 1,677 conflict format errors versus 27.

A second check required strict JSON and validated field types on both runs. Translation means fell to 97.50% for v71 and 31.97% for v372. Conflict means were 90.07% and 0.04%. Valid and correct flags numbered 1,503 and zero. Of 1,678 invalid v372 conflict responses, 1,675 failed JSON decoding and three had duplicate keys. This shows a severe output format problem. It does not isolate the effect of training data, model behavior or rendering.

## Protocol and limits

The v372 rank-32 LoRA run used 319,705 filtered examples over 9,991 updates. Training excluded normalized prompt matches. Related schema paths and structures can still recur. The preferred subset removes three questions present in v71 training. Its answers are a subset of the original 217, giving 3,562 distinct responses per version across the three tests.

We replayed archived v71 generations and scored fresh v372 generations against matching IDs. The latter used the official tokenizer and chat template on Windows, greedy sampling with seed 1234 and limits of 768 tokens for NetConfig and 2,560 for Step 1. The local parser fell back to decoded text for 0/217 NetConfig, 53/1,665 translation (3.18%) and 51/1,680 conflict (3.04%) responses. A fallback does not imply a correct answer. See the [aggregate data](comparison.json) and [historical Step 1 protocol](../tinker-bench/NETCONFEVAL_RESULTS.md).

## Why there is no v372 adapter download

The saved artifact is a sampler. Tinker SDK 0.43.0 would start another training session and create temporary external weights to download it. The run allowed neither operation. Only 1.01 GB remained under the project's 100 GB cap, less than the 1.48 GB sampler. A free export could not be verified. No new session was opened. The [v71 weights](https://huggingface.co/aag1091/netconfig-yang-inkling-2-mini) remain the default. See [Tinker checkpoint formats](https://tinker-docs.thinkingmachines.ai/tinker/howto/checkpoints/).
