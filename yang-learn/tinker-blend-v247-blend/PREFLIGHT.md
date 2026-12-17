# Storage preflight — v247 blend arm B (blend) run

Run: 2026-12-17, before launch, via storage_preflight.py
(Tinker RestClient), as part of Run 1's completion
follow-through. Queue directed by Avinash in chat + board
#482, Dec 16, 2026.

## Pool state after Run 1's follow-through cleanup

Run 1's periodic checkpoints were deleted in its
follow-through (`../training-queue-v371/followthrough/
cleanup_run_periodics.py`: 4 periodics actually deleted,
11,819,741,552 bytes freed; the rest had already been pruned
in-run; Run 1's final pair intact in its final session).

## Pass — OK (authoritative listing)

```
account usage: 24 checkpoints, 70918449330 bytes (66.05 GiB), storage rate $0.0/GB-month, est. monthly cost $0.0
listed: 20 checkpoints, 59098707778 bytes total
keep set: 47278966244 bytes across 8 sessions (must stay intact)
forecast unpruned peak: 141836898516 bytes (141.8 GB of ~100 GB pool) -- 13 periodics + final, no pruning
forecast prune-aware peak (PRUNE_EVERY=1, keep newest 2): 82738190846 bytes (82.7 GB of ~100 GB pool) -- live periodics peak 3 pairs + final pair
verdict: OK -- prune-aware peak fits the pool
```

Notes:
- The `account usage` endpoint line lags the listing (it still
  showed 24 checkpoints / 66.05 GiB); the checkpoint listing —
  which matches the Run 1 cleanup script's post-delete
  verification (20 checkpoints, 59.1 GB) — is authoritative.
  Same lag pattern as the Run 1 preflight.
- Storage rate $0.0/GB-month, estimated monthly cost $0.0.
- The ONLY `:free` model ID is
  `thinkingmachines/Inkling-2-Mini:peft:65536:free`, the model
  ID pinned in train_blend_blend.py (verified live at queue
  setup, Dec 17, 2026; 37 supported models). No paid fallback
  exists anywhere in the launcher/trainer code path.
- The Tinker API exposes no account-balance read; the $10.00
  balance is consumed only by paid model IDs / paid storage,
  neither reachable from this code path.
