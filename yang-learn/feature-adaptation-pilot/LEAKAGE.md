# Leakage checks — pilot splits

sha256 over prompt text (corpus convention); reference-96 compared at starting-state level. operator_cases_v2 not opened (filename-level only).

```json
{
 "pilot_sizes": {
  "cases_train": 161,
  "cases_dev": 74,
  "f1_group": 14,
  "f2_group": 12
 },
 "checks": [
  {
   "against": "internal cases_train vs cases_dev",
   "overlap": 0
  },
  {
   "against": "internal cases_train vs f1_group",
   "overlap": 0
  },
  {
   "against": "internal cases_train vs f2_group",
   "overlap": 0
  },
  {
   "against": "internal cases_dev vs f1_group",
   "overlap": 0
  },
  {
   "against": "internal cases_dev vs f2_group",
   "overlap": 0
  },
  {
   "against": "internal f1_group vs f2_group",
   "overlap": 0
  },
  {
   "against": "reference-96 starting states",
   "other_prompts_hashed": 24,
   "overlap": 0
  },
  {
   "against": "corpus train",
   "other_prompts_hashed": 239106,
   "overlap": 0
  },
  {
   "against": "corpus dev",
   "other_prompts_hashed": 15570,
   "overlap": 0
  },
  {
   "against": "corpus holdouts",
   "other_prompts_hashed": 50305,
   "overlap": 0
  },
  {
   "against": "corpus benchmark file",
   "other_prompts_hashed": 209,
   "overlap": 0
  },
  {
   "against": "bench214",
   "other_prompts_hashed": 214,
   "overlap": 0
  },
  {
   "against": "operator_cases_v1",
   "other_prompts_hashed": 10,
   "overlap": 0
  },
  {
   "against": "independent benchmark (netconfig-stateful-bench)",
   "other_prompts_hashed": 366,
   "overlap": 0
  }
 ],
 "operator_cases_v2": {
  "opened": false,
  "files_present": [
   "eval_cases.jsonl",
   "manifest_eval.json"
  ],
  "note": "sealed: no file opened, no content or hash read; pilot prompts are generated from pilot lineages only and share no generator with v2"
 },
 "all_zero_overlap": true
}
```
