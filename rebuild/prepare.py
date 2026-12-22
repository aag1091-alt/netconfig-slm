"""Fetch the two pinned public inputs into a new scratch directory."""
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys

CORPUS = "33ce7df55e02bde692b24f01032d8fd1b7e26dc6"
YANG = "9c23db975096b67843858128f37947a0c30a2d45"
SOURCE = Path("source")
BUNDLE = Path("bundle")


def git(folder, *cmd):
    subprocess.run(["git", "-C", str(folder), *cmd], check=True)


def fetch(folder, project, sha):
    folder.mkdir()
    git(folder, "init", "-q")
    git(folder, "config", "core.autocrlf", "false")
    git(folder, "remote", "add", "origin", "https://github.com/" + project + ".git")
    git(folder, "config", "remote.origin.promisor", "true")
    git(folder, "config", "remote.origin.partialclonefilter", "blob:none")
    git(folder, "fetch", "--depth=1", "--filter=blob:none", "origin", sha)


def check():
    pin = SOURCE / "coverage/data/coverage.json"
    assert hashlib.sha256(pin.read_bytes()).hexdigest() == "4cde4db42d1bca0cc138c2ab738ca0e1099965bcaa977ccc962efca3fb708499"
    fp = json.loads(pin.read_bytes())["meta"]["fingerprint"]
    gen = SOURCE / "coverage/generate_coverage.py"
    assert hashlib.sha256(gen.read_bytes()).hexdigest() == fp["generator_sha256"]
    for name, digest in fp["inputs"].items():
        assert hashlib.sha256((SOURCE / name).read_bytes()).hexdigest() == digest, name
    for src, target in ((pin, Path("pinned.json")), (gen, Path("generate_coverage.py"))):
        if not target.exists():
            shutil.copyfile(src, target)
        assert target.read_bytes() == src.read_bytes()
    import generate_coverage as g
    assert g.bundle_digest(BUNDLE) == fp["bundle_digest"]
    print("Verified baseline, generator, bundle and", len(fp["inputs"]), "source files.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions must be enabled")
    if sys.argv[1:] == []:
        if any(p.exists() for p in (SOURCE, BUNDLE, Path("build"), Path("pinned.json"), Path("generate_coverage.py"))):
            raise SystemExit("Use a fresh directory or --check with existing inputs")
        fetch(SOURCE, "aag1091-alt/netconfig-slm", CORPUS)
        git(SOURCE, "sparse-checkout", "set", "--no-cone", "/coverage/",
            "/yang-learn/corpus/*.jsonl", "!/yang-learn/corpus/*/",
            "/yang-learn/held_out.jsonl", "/yang-learn/schema_tools.py")
        git(SOURCE, "checkout", "--detach", CORPUS)
        fetch(BUNDLE, "YangModels/yang", YANG)
        # Populate only the schema subtree in this new, empty repository.
        git(BUNDLE, "read-tree", "-m", "-u", YANG + ":vendor/cisco/xe/2621")
    elif sys.argv[1:] != ["--check"]:
        raise SystemExit("Usage: python prepare.py [--check]")
    check()
