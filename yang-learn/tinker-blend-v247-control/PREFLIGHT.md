# Storage preflight — v247 blend arm A (control) run

Run: 2026-12-17, before launch, via storage_preflight.py
(Tinker RestClient). Queue directed by Avinash in chat +
board #482, Dec 16, 2026.

## Pool state and the hygiene cleanup

First listing: 30 checkpoints, 88.6 GB resident against the
~100 GB pool — no queued run could fit even prune-aware
(76.8 GB peak on top of 88.6 GB). Resolution: Avinash's
Dec 5, 2026 checkpoint-hygiene rule (delete a completed run's
periodics once its adapter is downloaded + published +
verified). `../training-queue-v371/cleanup_completed_periodics.py`
deleted exactly the v270 run's 4 periodics and the v98
candidate's 8 periodics (12 checkpoints, 35,459,224,656 bytes);
both sessions verified to hold only their final pairs
afterwards. Both finals and every other session untouched.

## Second pass — OK (authoritative listing)

```
account usage: 30 checkpoints, 88648061667 bytes (82.56 GiB), storage rate $0.0/GB-month, est. monthly cost $0.0
listed: 18 checkpoints, 53188837011 bytes total
keep set: 47278966244 bytes across 8 sessions (must stay intact)
forecast unpruned peak: 135927027749 bytes (135.9 GB of ~100 GB pool) -- 13 periodics + final, no pruning
forecast prune-aware peak (PRUNE_EVERY=1, keep newest 2): 76828320079 bytes (76.8 GB of ~100 GB pool) -- live periodics peak 3 pairs + final pair
verdict: OK -- prune-aware peak fits the pool
```

Notes:
- The `account usage` endpoint line lags the listing (it still
  showed the pre-cleanup 30 checkpoints / 82.56 GiB); the
  checkpoint listing — which matches the cleanup script's
  post-delete verification — is authoritative: 18 checkpoints,
  53.2 GB. Same lag pattern as the v270 preflight.
- Storage rate $0.0/GB-month, estimated monthly cost $0.0.
- Server capabilities re-checked live before launch: 37
  supported models; the ONLY `:free` ID is
  `thinkingmachines/Inkling-2-Mini:peft:65536:free`, the model
  ID pinned in train_blend_control.py. No paid fallback exists
  anywhere in the launcher/trainer code path.
- The Tinker API exposes no account-balance read; the $10.00
  balance is consumed only by paid model IDs / paid storage,
  neither reachable from this code path.
