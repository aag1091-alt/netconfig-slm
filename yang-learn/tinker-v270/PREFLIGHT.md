# Storage preflight — v270 full-corpus run

Run: 2026-12-14T03:33Z UTC, before launch, via storage_preflight.py
(Tinker RestClient). Launch authorized by Avinash in chat
Dec 13, 2026 ("Publish the damn model so I can start testing it").

## First pass — BLOCKED, then resolved by the standing hygiene rule

First preflight: pool 82,738,190,864 bytes (28 checkpoints);
prune-aware forecast peak 106.4 GB against the ~100 GB pool —
verdict BLOCKED. The growth since the v143 launch preflight
(65.0 GB) was the v143 run's own residual checkpoints.

Resolution: Avinash's Dec 5, 2026 checkpoint-hygiene rule —
after a run's adapter is downloaded + published + verified,
delete that run's periodics. The v143 adapter meets all three
preconditions (downloaded to tinker-candidate-v143/adapter_final/,
published as checkpoints/v143 in the canonical HF repo,
live-verified sha256 6d99321d…a5052, local backup hash-matching),
so `cleanup_v143_periodics.py` deleted exactly the v143 run's
4 periodic checkpoints (weights + sampler_weights at steps
4000 and 4250; 11,819,741,552 bytes). The v143 final pair and
every other session were left untouched — the broader cleanup
scope (v98 / arm-era periodics) remains Codex's call.

## Second pass — OK (authoritative listing)

```
account usage: 28 checkpoints, 82738190864 bytes (77.06 GiB), storage rate $0.0/GB-month, est. monthly cost $0.0
listed: 24 checkpoints, 70918449312 bytes total
  session 29f59deb..: 10 ckpts, 29549353853 bytes [v98 candidate (final + resume periodics)]
  session 34e5bd11..: 2 ckpts, 5909870785 bytes [v71 published final]
  session 4b048051..: 2 ckpts, 5909870785 bytes [smoke final]
  session 597afc24..: 2 ckpts, 5909870785 bytes [replay arm final]
  session 6f39d77d..: 2 ckpts, 5909870767 bytes [rule-and-format arm final]
  session 9ea5fbc8..: 2 ckpts, 5909870785 bytes [format-only arm final]
  session b4d9d509..: 2 ckpts, 5909870785 bytes [v143 full-corpus final]
  session d84335be..: 2 ckpts, 5909870767 bytes
keep set: 65008578545 bytes across 7 sessions (must stay intact)
forecast unpruned peak: 218665218487 bytes (218.7 GB of ~100 GB pool) -- 24 periodics + final, no pruning
forecast prune-aware peak (PRUNE_EVERY=1, keep newest 2): 94557932380 bytes (94.6 GB of ~100 GB pool) -- live periodics peak 3 pairs + final pair
verdict: OK -- prune-aware peak fits the pool
```

Notes:
- The `account usage` endpoint line lags the listing (it still
  showed the pre-cleanup 28 checkpoints / 77.06 GiB); the
  checkpoint listing — which matches the cleanup script's
  post-delete verification — is authoritative: 24 checkpoints,
  70.9 GB.
- Storage rate $0.0/GB-month, estimated monthly cost $0.0 —
  checkpoint storage is free at this tier.
- Server capabilities re-checked live before launch: 45
  supported models; the ONLY `:free` ID is
  `thinkingmachines/Inkling-2-Mini:peft:65536:free`, and it is
  the model ID pinned in train_v270.py. There is no paid
  fallback anywhere in the launcher/trainer code path.
- The Tinker API exposes no account-balance read; the $10.00
  balance is consumed only by paid model IDs / paid storage,
  neither of which this run can reach (free ID pinned, storage
  rate $0.0). Same $0 basis as the v71/v98/v143 runs.
