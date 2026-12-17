#!/usr/bin/env python3
"""Publish a completed queue run's LoRA adapter into the canonical
repo aag1091/netconfig-yang-inkling-2-mini under
checkpoints/<folder>/. The root (v71) adapter files are NOT
touched. Mirrors tinker-publish/hfup_inkling_v270.py. Auth via the
Secure Vault surrogate (never printed).

Usage:
  publish_adapter.py <adapter_dir> <hf_folder> <commit_message>
"""
import os
import sys

sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import dynamic_credential_entry

entry = dynamic_credential_entry("custom.huggingface")
surr = str(entry["surrogate"]).strip()
assert surr.startswith("hsurr:"), "unexpected surrogate shape"

from huggingface_hub import HfApi

REPO = "aag1091/netconfig-yang-inkling-2-mini"


def main() -> int:
    adapter_dir, folder, msg = sys.argv[1], sys.argv[2], sys.argv[3]
    api = HfApi(token=surr)
    for fname in ("adapter_model.safetensors", "adapter_config.json"):
        res = api.upload_file(
            path_or_fileobj=os.path.join(adapter_dir, fname),
            path_in_repo=f"checkpoints/{folder}/{fname}",
            repo_id=REPO,
            repo_type="model",
            commit_message=msg,
        )
        print(f"UPLOADED checkpoints/{folder}/{fname}:", res, flush=True)
    print("UPLOADS DONE", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
