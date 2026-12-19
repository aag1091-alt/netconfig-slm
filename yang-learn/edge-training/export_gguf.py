#!/usr/bin/env python3
"""GGUF export for Q8_0 and Q4_K_M via llama.cpp.

Nothing happens without the explicit ``--export`` flag. The export needs
llama.cpp's ``convert_hf_to_gguf.py`` and the ``llama-quantize`` binary.
Both are located via, in order:

  1. ``--llama-cpp-dir`` argument
  2. ``LLAMA_CPP_DIR`` environment variable
  3. ``llama.cpp`` / ``llama-cpp`` directories next to this repo checkout
     or on PATH (for llama-quantize)

If any required piece is missing, the script exits with code 2 and a
precise message naming the missing piece and how to provide it — no
stack traces.

Pipeline per quantization:
  convert_hf_to_gguf.py --outtype f16  model/ -> model-f16.gguf
  llama-quantize model-f16.gguf model-q8_0.gguf   Q8_0
  llama-quantize model-f16.gguf model-q4_k_m.gguf Q4_K_M

(An alternative on a CUDA/Unsloth machine is Unsloth's
``model.save_pretrained_gguf(..., quantization_method="q8_0")``; this
script intentionally uses the plain llama.cpp route so export also works
for checkpoints trained elsewhere.)

Example:
  python export_gguf.py --export --model-path runs/run1 \
      --llama-cpp-dir ~/llama.cpp --output-dir exports/run1
"""

from __future__ import annotations

import argparse
import os
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
QUANTIZATIONS = ("q8_0", "q4_k_m")


class ExportBlocked(RuntimeError):
    """A required export tool is missing; message says exactly what."""


def find_llama_cpp(explicit: str | None) -> Path:
    candidates: list[Path] = []
    if explicit:
        candidates.append(Path(explicit).expanduser())
    env = os.environ.get("LLAMA_CPP_DIR")
    if env:
        candidates.append(Path(env).expanduser())
    candidates += [
        HERE.parents[3] / "llama.cpp",          # ~/workspace/llama.cpp
        Path.home() / "llama.cpp",
        Path("/opt/llama.cpp"),
    ]
    for cand in candidates:
        if (cand / "convert_hf_to_gguf.py").exists():
            return cand
    raise ExportBlocked(
        "llama.cpp checkout not found (looked for convert_hf_to_gguf.py in: "
        + ", ".join(str(c) for c in candidates)
        + "). Fix: git clone https://github.com/ggml-org/llama.cpp and pass "
        "--llama-cpp-dir <path> or set LLAMA_CPP_DIR."
    )


def find_convert_script(llama_dir: Path) -> Path:
    script = llama_dir / "convert_hf_to_gguf.py"
    if not script.exists():
        raise ExportBlocked(
            f"convert_hf_to_gguf.py not found in {llama_dir}. "
            "Fix: update the llama.cpp checkout (the script lives at its repo root)."
        )
    return script


def find_quantize(llama_dir: Path) -> str:
    for name in ("llama-quantize", "quantize"):
        found = shutil.which(name)
        if found:
            return found
        for sub in ("build/bin", "."):
            cand = llama_dir / sub / name
            if cand.exists():
                return str(cand)
    raise ExportBlocked(
        "llama-quantize binary not found (checked PATH and "
        f"{llama_dir}/build/bin). Fix: build llama.cpp "
        "(cmake -B build && cmake --build build -j) so build/bin/llama-quantize exists."
    )


def parse_args(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--export", action="store_true",
                   help="actually run the export (required; without it this script only prints this help text and exits)")
    p.add_argument("--model-path", required=True, help="HF checkpoint directory to convert")
    p.add_argument("--output-dir", default="exports", help="where the .gguf files go")
    p.add_argument("--llama-cpp-dir", default=None, help="path to a llama.cpp checkout")
    p.add_argument("--quantizations", default="q8_0,q4_k_m",
                   help="comma-separated subset of q8_0,q4_k_m")
    return p.parse_args(argv)


def main(argv=None) -> int:
    args = parse_args(argv)
    if not args.export:
        print("Refusing to do anything without --export. See --help for usage.")
        return 2
    quants = [q.strip().lower() for q in args.quantizations.split(",") if q.strip()]
    bad = [q for q in quants if q not in QUANTIZATIONS]
    if bad:
        print(f"Unsupported quantization(s): {bad}; supported: {list(QUANTIZATIONS)}", file=sys.stderr)
        return 2
    model_path = Path(args.model_path).expanduser()
    if not model_path.exists():
        print(f"Model path does not exist: {model_path}", file=sys.stderr)
        return 2
    try:
        llama_dir = find_llama_cpp(args.llama_cpp_dir)
        convert = find_convert_script(llama_dir)
        quantize = find_quantize(llama_dir)
    except ExportBlocked as exc:
        print(f"BLOCKED: {exc}", file=sys.stderr)
        return 2

    out_dir = Path(args.output_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    stem = model_path.name
    f16 = out_dir / f"{stem}-f16.gguf"
    subprocess.run(
        [sys.executable, str(convert), str(model_path),
         "--outtype", "f16", "--outfile", str(f16)],
        check=True,
    )
    for quant in quants:
        target = out_dir / f"{stem}-{quant}.gguf"
        subprocess.run([quantize, str(f16), str(target), quant.upper()], check=True)
        print(f"wrote {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
