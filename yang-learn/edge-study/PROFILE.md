# Offline VLAN study, version 1

These are synthetic cases for one standalone C9350-48P profile, IOS XE 26.2.1. No device operations. The profile bounds Gi1/0 access and trunk ports to 1–48. We use a scoped Cat9K schema. The profile and the change policy are additional assumptions.

Use data/train.jsonl for training only. The 192 data/dev.jsonl rows are a diagnostic development set. Never mix them or their paraphrases into training. Do not select a production checkpoint on this set. The two dev phrasings put the voice VLAN first, and the unaddressed access port shares the target voice VLAN. Both are synthetic shortcuts. A new independently written test should vary both, number frequency, role order, and unrelated distractors. Hold its results until the training recipe is fixed.

Use the sibling edge-training code on the muse/edge-training branch. One prediction is an integer plan in {"plan": n}. In 0 through 7 the bits select data, voice and additive trunk changes respectively. Plan 8 means ask with no partial changes. The harness binds the requested values for this diagnostic. A correct plan number does not prove English understanding. Verify port and VLAN bindings separately in end-to-end tests.

Recreate from this folder with Python 3.11, yangson==1.7.9 and the repository's yang-learn/scoped-library.json at 14182dad472d775175b61a05ce192057f4068b63 (SHA256 in check.py). The YANG module search path should contain the scoped files from YangModels/yang at 9c23db975096b67843858128f37947a0c30a2d45, vendor/cisco/xe/2621, and referenced dependencies. See yang-files.sha256. Use python check.py /path/to/scoped-library.json /path/to/yang-dir. Output hashes and counts are in results/corpus.json.
