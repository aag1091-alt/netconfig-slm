#!/usr/bin/env python3
"""Upload the updated canonical README (now covering v247-control)
to aag1091/netconfig-yang-inkling-2-mini. README.md only; no adapter
files touched. Auth via the Secure Vault surrogate (never
printed). Mirrors hfup_readme_v270.py.
Usage: hfup_readme_v247control.py"""
import os, sys

sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import dynamic_credential_entry

entry = dynamic_credential_entry("custom.huggingface")
surr = str(entry["surrogate"]).strip()
assert surr.startswith("hsurr:"), "unexpected surrogate shape"

from huggingface_hub import HfApi

api = HfApi(token=surr)
BASE = os.path.dirname(os.path.abspath(__file__))
STAGE = os.path.join(BASE, "stage-v247control")

res = api.upload_file(
    path_or_fileobj=os.path.join(STAGE, "README.md"),
    path_in_repo="README.md",
    repo_id="aag1091/netconfig-yang-inkling-2-mini",
    repo_type="model",
    commit_message="Card: add v247-control checkpoint (experimental; v71 "
                   "stays default) with honest bench disclosures",
)
print("README UPLOADED:", res, flush=True)
print("README V247CONTROL DONE", flush=True)
