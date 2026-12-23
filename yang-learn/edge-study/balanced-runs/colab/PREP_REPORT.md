# Balanced-variant prep report

Output of `prep_data_variant.py` on the frozen balanced-variant data
(`../../balanced/data/variant_train.jsonl` + `variant_sample.jsonl`),
rendered with the SmolLM2-135M-Instruct chat template. Machine-readable
detail: `data_prepared/PREP_REPORT.json`.

- Source SHA-256 — train `c26c0373dbc40f02b64b7033b5a5f009d4a000634fb10f10f6d4e8d1bfa00edb`,
  eval `49ce725c3fb8037e428f103e861e9909720749ab952fa9f5ad6c835116a4a425`
  (both match the digests recorded in `../../balanced/REPORT.md`).
- Counts: **768 train / 192 eval**; ids unique and
  disjoint across splits; zero exact prompt overlap.
- Mask/render verification on **all 768 train records**: masked
  span decodes to the rendered prompt exactly; supervised span decodes
  to `{"plan": n}` + EOS exactly. **0 failures.**
- Prompt tokens: min 291, p50 316, p95 336, max 344, mean 316.38.
- Full sequences: min 297, p50 322, p95 342, max 350, mean 322.38.
- Supervised tokens: exactly 6 per example, 4608 total.
- **Truncation: zero at max_len = 384** (the prep fails
  loudly rather than dropping a record).
- Deviation from the v1 run, stated plainly: the v1 run used max_len = 320
  (its data maxed at 313). The variant data is longer — 430 of 768 train records
  (116 of 192 eval records)
  exceed 320 — so this package trains at max_len = 384, where nothing is
  truncated. Every other recipe element is identical to the v1 run.
- Plan histogram (train): {'0': 64, '1': 64, '2': 96, '3': 96, '4': 64, '5': 64, '6': 96, '7': 96, '8': 128}
- Plan histogram (eval): {'0': 16, '1': 16, '2': 24, '3': 24, '4': 16, '5': 16, '6': 24, '7': 24, '8': 32}
- All checks passed: **True**
