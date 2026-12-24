# Research changes

## 2026-12-24 | Inkling v372

[Paired results and scoring notes](yang-learn/inkling-v372/) cover 3,562 responses per version. The v71 adapter remains the default. Only aggregate results are available for v372.

## 2026-12-22 | Consolidated research on `main`

- [Paper sources](paper/README.md), [replay code and hardware results](yang-learn/mini-lab/README.md), the [1M benchmark kit](yang-learn/jetson-mini-1m/README.md) and the [VLAN experiments](yang-learn/edge-study/TRAINING.md) now share one working branch. Run the 1M benchmark from `yang-learn/jetson-mini-1m/`.
- The [coverage dashboard](https://aag1091-alt.github.io/netconfig-slm/) still deploys from `gh-pages`.
- The paper citations retain their original Git revisions [33ce7df](https://github.com/aag1091-alt/netconfig-slm/tree/33ce7df55e02bde692b24f01032d8fd1b7e26dc6) and [e79caf0](https://github.com/aag1091-alt/netconfig-slm/tree/e79caf050011f234c44d904d7c04ec62b66a9ce8).

### Finding a retired branch

Each retired branch has a [tag](https://github.com/aag1091-alt/netconfig-slm/tags) named `archive/2026-12-22/<former-branch-name>`. To inspect a snapshot in a separate directory, run these commands from a clone.

```sh
git fetch origin --tags
git worktree add --detach ../edge-snapshot refs/tags/archive/2026-12-22/muse/edge-v2
```

The example snapshot contains the historical run logs referenced in the VLAN reports. The blinded review handoff stays in its own snapshot, outside the training tree. Keep its evaluation cases out of model development. If you have work based on the old attribution history, save your changes and apply only your unpublished commits to a fresh checkout of `main`.

## 2026-12-20 | Two-domain manuscript reproduction

- Preserved revision 33ce7df and its earlier VLAN adapter study cited in reference [5].
- Restored the December 19 switch and camera generators, frozen features, ridge and lexical code, four follow-up wording sets, predictions and both manuscript versions.
- Added a [table replay](yang-learn/mini-lab/code/tables.py) that checks both sets of LaTeX rows and distinguishes fresh fits from saved-head results. See the [Windows lexical replication note](yang-learn/mini-lab/README.md).
- Later Windows experiments use a different model and evaluation protocol. Their private run history and checkpoints are outside this manuscript release.
- Verified the extracted package on Windows with Python 3.12 and NumPy 2.2.6. Saved heads matched all 4,032 predictions. A fresh lexical fit changed 60 predictions. Both LaTeX sources compiled locally with Tectonic.
