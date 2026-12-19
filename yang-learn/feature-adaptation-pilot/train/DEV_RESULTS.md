# Pilot dev results (free-tier, greedy, seed 1234)

| arm | pass | decision acc | F1 | F2 | edit | clarify | no-op | unnec. edits (mean, edit cases) | pres. violations |
|---|---|---|---|---|---|---|---|---|---|
| base | 15/74 | 0.351 | 7/36 | 8/38 | 2/56 | 9/13 | 4/5 | 0.0 | 0 |
| v71 | 2/74 | 0.703 | 1/36 | 1/38 | 0/56 | 0/13 | 2/5 | 0.0 | 0 |
| bwd | 72/74 | 0.973 | 36/36 | 36/38 | 56/56 | 11/13 | 5/5 | 0.0 | 0 |
| fwd | 70/74 | 0.946 | 35/36 | 35/38 | 56/56 | 9/13 | 5/5 | 0.0 | 0 |

Failure classes per arm:
- base: {'bad_edit': 7, 'unparseable_candidate': 47, 'apply_error': 4, 'wrong_decision': 1}
- v71: {'bad_edit': 53, 'wrong_decision': 17, 'unparseable_candidate': 2}
- bwd: {'wrong_decision': 2}
- fwd: {'wrong_decision': 4}
