# Storage preflight — v143 full-corpus run (Codex board #292)

Run: 2026-12-08T03:47:38Z UTC, before launch, via storage_preflight.py (Tinker RestClient).
No deletions performed. Keep set verified intact (see session list).

```
account usage: 22 checkpoints, 65008578527 bytes (60.54 GiB), storage rate $0.0/GB-month, est. monthly cost $0.0
listed: 22 checkpoints, 65008578527 bytes total
  session 29f59deb..: 10 ckpts, 29549353853 bytes [v98 candidate (final + resume periodics)] ['sampler_weights/002750', 'sampler_weights/003000', 'sampler_weights/003250', 'sampler_weights/003500', 'sampler_weights/final', 'weights/002750', 'weights/003000', 'weights/003250', 'weights/003500', 'weights/final']
  session 34e5bd11..: 2 ckpts, 5909870785 bytes [v71 published final] ['sampler_weights/final', 'weights/final']
  session 4b048051..: 2 ckpts, 5909870785 bytes [smoke final] ['sampler_weights/final', 'weights/final']
  session 597afc24..: 2 ckpts, 5909870785 bytes [replay arm final] ['sampler_weights/final', 'weights/final']
  session 6f39d77d..: 2 ckpts, 5909870767 bytes [rule-and-format arm final] ['sampler_weights/final', 'weights/final']
  session 9ea5fbc8..: 2 ckpts, 5909870785 bytes [format-only arm final] ['sampler_weights/final', 'weights/final']
  session d84335be..: 2 ckpts, 5909870767 bytes  ['sampler_weights/002750', 'weights/002750']
keep set: 59098707760 bytes across 6 sessions (must stay intact)
forecast unpruned peak: 171386252333 bytes (171.4 GB of ~100 GB pool) -- 17 periodics + final, no pruning
forecast prune-aware peak (PRUNE_EVERY=1, keep newest 2): 88648061595 bytes (88.6 GB of ~100 GB pool) -- live periodics peak 3 pairs + final pair
verdict: OK -- prune-aware peak fits the pool
```
