#!/usr/bin/env python3
"""Resumable download of the v247 blend arm A (control) run's final adapter.

Why this exists: tinker_cookbook.weights.download() fetches the
1.48 GB adapter_model.safetensors.age with a single urllib
urlretrieve, and the transfer truncated at ~99.6% twice
(ContentTooShortError: 1,479,589,031 / 1,484,885,436 and
1,479,484,836 / 1,484,885,404 bytes). This script replicates the
cookbook's export flow exactly (create_training_client_from_state
-> save_weights_external encrypted to a fresh age identity ->
get_external_weights_urls -> decrypt -> delete export) but
downloads each file with curl in resume mode (-C -) until the
byte count matches the signed URL's Content-Length.

Credential route identical to download_final_adapter.py /
run_bench.py (custom.tinker hsurr:* surrogate +
TINKER_CREDENTIAL_CMD). Free tier only: this is a weights export
of an existing free-tier checkpoint; a payment-shaped error
aborts. The temporary export is deleted in a finally block,
exactly as the cookbook does.

Usage:
  ../tinker-smoke/.venv/bin/python -u \
      download_final_adapter_resumable.py
"""
from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SMOKE = HERE.parent / "tinker-smoke"
SKILL_BIN = "/opt/muse/skills/custom-connector-setup/bin"

WEIGHTS_PATH = ("tinker://5db7f07d-6399-5900-83ed-086f94567ea1"
                ":train:0/weights/final")
OUT_DIR = HERE / "adapter_final"
TTL = 3600

PAYMENT_WORDS = ("payment", "billing", "insufficient", "paid plan",
                 "upgrade", "credit card")


def setup_credentials() -> None:
    sys.path.insert(0, SKILL_BIN)
    from dynamic_credentials import dynamic_credential_entry

    entry = dynamic_credential_entry("custom.tinker")
    surrogate = str(entry.get("surrogate", "")).strip()
    if not surrogate.startswith("hsurr:"):
        raise SystemExit("credential entry did not return an hsurr: "
                         "surrogate; refusing to run")
    os.environ["TINKER_API_KEY"] = surrogate
    helper = SMOKE / "print_tinker_surrogate.py"
    os.environ["TINKER_CREDENTIAL_CMD"] = f"{sys.executable} {helper}"
    os.environ["NO_PROXY"] = "localhost,127.0.0.1"
    os.environ["no_proxy"] = "localhost,127.0.0.1"
    print("credential: custom.tinker surrogate loaded in-process; "
          "SDK auth routes via TINKER_CREDENTIAL_CMD", flush=True)


def curl_size(url: str) -> int:
    out = subprocess.run(
        ["curl", "-sI", url], capture_output=True, text=True,
        timeout=120)
    for line in out.stdout.splitlines():
        if line.lower().startswith("content-length:"):
            return int(line.split(":", 1)[1].strip())
    raise RuntimeError(f"no Content-Length from HEAD:\n{out.stdout}")


def curl_resume(url: str, dest: Path, expected: int) -> None:
    for attempt in range(30):
        have = dest.stat().st_size if dest.exists() else 0
        if have == expected:
            print(f"  complete: {dest.name} {have} bytes", flush=True)
            return
        if have > expected:
            dest.unlink()
            have = 0
        print(f"  {dest.name}: {have}/{expected} bytes "
              f"(attempt {attempt + 1})", flush=True)
        proc = subprocess.run(
            ["curl", "-sS", "-C", "-", "-o", str(dest), url],
            capture_output=True, text=True, timeout=1800)
        if proc.returncode not in (0, 33):  # 33: range unsatisfiable
            print(f"  curl rc={proc.returncode}: "
                  f"{proc.stderr.strip()[:200]}", flush=True)
    have = dest.stat().st_size if dest.exists() else 0
    if have != expected:
        raise RuntimeError(
            f"download incomplete after retries: {have}/{expected}")


def main() -> int:
    setup_credentials()
    import pyrage
    import tinker

    identity = pyrage.x25519.Identity.generate()
    sc = tinker.ServiceClient()
    rc = tinker.RestClient()
    export_path = None
    try:
        tc = sc.create_training_client_from_state(
            WEIGHTS_PATH,
            user_metadata={"created_by":
                           "netconfig.download_final_adapter_resumable"}
        ).result()
        export_path = tc.save_weights_external(
            "download", ttl_seconds=TTL,
            age_encryption_recipients=[str(identity.to_public())]
        ).result().path
        print(f"export: {export_path}", flush=True)

        resp = rc.get_external_weights_urls(export_path).result()
        try:
            rc.set_checkpoint_ttl_from_tinker_path(
                export_path, TTL).result()
        except Exception as exc:  # noqa: BLE001
            print(f"ttl renew warning: {exc}", flush=True)
        print(f"files: {sorted(resp.urls)}", flush=True)

        OUT_DIR.mkdir(parents=True, exist_ok=True)
        staging = OUT_DIR / ".resumable-staging"
        staging.mkdir(exist_ok=True)
        for name in sorted(resp.urls):
            url = resp.urls[name]
            if not name.endswith(".age"):
                raise RuntimeError(f"expected .age file, got {name}")
            plain_name = name.removesuffix(".age")
            enc = staging / name
            expected = curl_size(url)
            print(f"{name}: {expected} bytes", flush=True)
            curl_resume(url, enc, expected)
            ident = pyrage.x25519.Identity.from_str(str(identity))
            pyrage.decrypt_file(str(enc), str(OUT_DIR / plain_name),
                                [ident])
            enc.unlink()
            print(f"decrypted -> {plain_name} "
                  f"{(OUT_DIR / plain_name).stat().st_size} bytes",
                  flush=True)
        staging.rmdir()
        print(f"done -> {OUT_DIR}", flush=True)
        return 0
    except Exception as exc:  # noqa: BLE001
        msg = str(exc).lower()
        if any(w in msg for w in PAYMENT_WORDS):
            print(f"PAYMENT-WALLED: {exc!r}; aborting (free tier "
                  "only)", file=sys.stderr)
            return 3
        raise
    finally:
        if export_path:
            try:
                rc.delete_checkpoint_from_tinker_path(
                    export_path).result()
                print(f"export deleted: {export_path}", flush=True)
            except Exception as exc:  # noqa: BLE001
                print(f"export delete warning (expires by TTL): "
                      f"{exc}", flush=True)


if __name__ == "__main__":
    raise SystemExit(main())
