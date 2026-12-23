"""Check all simulated photo records and saved previews against JSON Schema."""
from photos import ROOT,load,schema
from jsonschema import Draft202012Validator
import json
check=Draft202012Validator(schema())
cases=load()
preds=[json.loads(l) for l in (ROOT/'results/photo_predictions.jsonl').read_text().splitlines()]
for row in cases:
    for k in ('state','expected'):check.validate(row[k])
for row in preds:check.validate(row['after'])
out={'cases':len(cases),'previews_checked':len(preds)}
(ROOT/'results/photo_validation.json').write_text(json.dumps(out,indent=2)+'\n')
print(out)
