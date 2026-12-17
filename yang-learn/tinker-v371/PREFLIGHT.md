# Storage preflight — v371 natural-mixture run

Run: 2026-12-17, before launch, via storage_preflight.py
(Tinker RestClient), as part of Run 2's completion
follow-through. Queue directed by Avinash in chat + board
#482, Dec 16, 2026.

## Pool state after Run 2's follow-through cleanup

Run 2's periodic checkpoints were deleted in its
follow-through (`../training-queue-v371/followthrough/
cleanup_run_periodics.py`: 11,819,741,570 bytes freed; most
periodics had already been pruned in-run; Run 2's final pair
intact in its final session 722ff824).

## Pass — OK (authoritative listing)

```
account usage: 26 checkpoints, 76828320115 bytes (71.55 GiB), storage rate $0.0/GB-month, est. monthly cost $0.0
listed: 22 checkpoints, 65008578545 bytes total
keep set: 47278966244 bytes across 8 sessions (must stay intact)
forecast unpruned peak: 242304701555 bytes (242.3 GB of ~100 GB pool) -- 29 periodics + final, no pruning
forecast prune-aware peak (PRUNE_EVERY=1, keep newest 2): 88648061613 bytes (88.6 GB of ~100 GB pool) -- live periodics peak 3 pairs + final pair
verdict: OK -- prune-aware peak fits the pool
```

Notes:
- The `account usage` endpoint line lags the listing (it still
  showed 26 checkpoints / 71.55 GiB); the checkpoint listing —
  which matches the Run 2 cleanup script's post-delete
  verification (22 checkpoints, 65.0 GB) — is authoritative.
  Same lag pattern as the Run 1 and Run 2 preflights.
- Storage rate $0.0/GB-month, estimated monthly cost $0.0.
- The ONLY `:free` model ID is
  `thinkingmachines/Inkling-2-Mini:peft:65536:free`, the model
  ID pinned in train_v371.py (verified live at queue setup,
  Dec 17, 2026; 37 supported models). No paid fallback exists
  anywhere in the launcher/trainer code path.
- The Tinker API exposes no account-balance read; the $10.00
  balance is consumed only by paid model IDs / paid storage,
  neither reachable from this code path.
