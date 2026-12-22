# Reproduce YANG coverage for v372

The [expanded dashboard](https://aag1091-alt.github.io/netconfig-slm/) measures whether the corpus exercises a canonical schema path. The [frozen dashboard](https://aag1091-alt.github.io/netconfig-slm/v371.html) keeps the original v371 report byte for byte.

| Evidence | v371 | v372 |
| --- | ---: | ---: |
| Eligible paths | 154,052 | 154,052 |
| Training | 72,798 (47.26%) | 154,052 (100%) |
| Train, dev and test combined | 75,334 (48.90%) | 154,052 (100%) |
| Obsolete paths excluded | 33,627 | 33,627 |
| Historical run 1 on bench v1 | 160/217 (73.7%) | unchanged |

The scope is writable, non-obsolete leaves and leaf-lists under `/native` for the IOS XE 26.2.1 Catalyst 9K profile. The same path under multiple choices counts once. This result says nothing about coverage of other profiles, OpenConfig or operational data. It does not establish that a model understands every path, selects valid values or can configure a device.

## What changed

The supplement contains 81,254 structural exercises generated from the public YANG schema. Each question supplies a canonical path and asks for every matching declaration, including the file, line, full schema path, node kind, status and enclosing list keys. There are 81,376 declarations because 122 of the new paths have two matches each. The source links in the tree point to the pinned declarations.

The generator selects gaps using only the training bit. A second traversal using pyang checks the answers. The audit compares normalized questions, IDs and scenario groups with the old splits and rejects collisions. It checks all original input hashes and keeps dev, test, benchmark and held-out files unchanged. **Some new exercises cover paths that also occur in existing evaluations.** Use the frozen corpus for experiments requiring the original unseen paths. A model trained on the supplement would need a separate evaluation design for such claims. No training or device test took place in this coverage build.

## Rebuild locally

Use Git, Python 3.12 with assertions enabled and Node.js for the dashboard checks. Start in a fresh scratch directory outside any repository. Allow several GB for the pinned public inputs, local batches, generated reports and working memory. The fetch step uses GitHub. All computations run locally. Keep the scratch directory out of version control.

The following commands use a POSIX shell. On Windows, use the virtual environment's `Scripts/python.exe` with `-X utf8 -B` and copy the Python files from `site/rebuild` into the scratch directory before running them. Stop on any failure.

```sh
set -eu
git -c core.autocrlf=false clone --depth 1 --branch gh-pages --single-branch https://github.com/aag1091-alt/netconfig-slm.git site
cp site/rebuild/*.py .
python3.12 -m venv env
py() { env/bin/python -X utf8 -B "$@"; }
py -m pip install pyang==2.7.1
py prepare.py
py -m unittest discover -s source/coverage/tests
py inventory_status.py
py extract_facts.py
py trace_batches.py
py audit_trace.py
py assemble.py
py schema_cache.py
py build/coverage/generate_coverage.py --bundle bundle --inventory-cache inventory.json
py build/coverage/check_freshness.py --bundle bundle
py stream_check.py
py compare.py --final
py verify_release.py site
node site/rebuild/test_page.cjs site
```

`prepare.py` fetches [the original corpus and scoring code](https://github.com/aag1091-alt/netconfig-slm/tree/33ce7df55e02bde692b24f01032d8fd1b7e26dc6) and [the public schema bundle](https://github.com/YangModels/yang/tree/9c23db975096b67843858128f37947a0c30a2d45/vendor/cisco/xe/2621). To use local copies, place those exact trees in `source/` and `bundle/` respectively, preserve LF bytes and run `py prepare.py --check` in place of `py prepare.py`. The check verifies the generator, baseline, schema digest and 1,107 input hashes.

The 20 numbered batches are deterministic. The generator refuses to replace a conflicting batch. Assembly preserves the source tree, adds one training file in `build/` and updates descriptive version strings in a copy of the coverage generator. The counting logic stays unchanged. A second pass rereads the schema without the inventory cache and streams corpus records to reduce memory use. The comparison checks all path entries and 106,214 tree nodes.

The [audit receipt](audit-public.json) records the published file hashes and split totals. The expanded report contains a generation time. The release check ignores that field alone when comparing a new build and checks the supplement hash, both original report hashes and the full source-link index. The Node test exercises the two snapshots in a simulated DOM. The website serves aggregates and source references. It does not distribute the generated questions or answers.
