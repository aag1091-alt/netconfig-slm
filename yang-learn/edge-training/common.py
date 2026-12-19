"""Shared data-format code for the edge-training harness.

OFFLINE VLAN STUDY CONTRACT
---------------------------
Data format (one JSON object per line, UTF-8):

    {"id": "case-001", "prompt": "...", "target": {"plan": 3}}

- ``id``     : opaque non-empty string, unique within a file.
- ``prompt`` : non-empty string. This is the ONLY field ever rendered
               into a model input (see data_pipeline.render_model_input).
- ``target`` : exactly ``{"plan": n}`` where ``n`` is an INTEGER in
               [0, 8]. No other keys, no other types.

Plan semantics:
    0 = no change
    8 = clarification, with zero edits
    otherwise n is a bit-sum of independent change components:
        +1  data VLAN change
        +2  voice VLAN change
        +4  trunk addition
    (1=data, 2=voice, 3=data+voice, 4=trunk, 5=data+trunk,
     6=voice+trunk, 7=all three)

The surrounding software binds the supplied values and independently
checks inventory and authorization; the model's entire job is to emit
the plan integer inside the target JSON object.

This module is dependency-free (stdlib only) so schema checks and
output validation can be unit-tested anywhere.
"""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path

PLAN_MIN = 0
PLAN_MAX = 8
PLAN_SEMANTICS = {
    0: "no change",
    1: "data VLAN",
    2: "voice VLAN",
    3: "data VLAN + voice VLAN",
    4: "trunk addition",
    5: "data VLAN + trunk addition",
    6: "voice VLAN + trunk addition",
    7: "data VLAN + voice VLAN + trunk addition",
    8: "clarification (zero edits)",
}

# Rejection reasons for model outputs, counted by the eval harness.
REJECTION_REASONS = ("unparseable", "wrong_shape", "extra_keys", "out_of_range")


class DataFormatError(ValueError):
    """Raised when a JSONL record violates the study contract."""


def validate_plan_target(target, *, source: str = "target") -> int:
    """Validate a target object against the plan contract; return n.

    Accepts exactly {"plan": n} with n an int in [0, 8]. Booleans are
    rejected explicitly (bool is a subclass of int in Python), as are
    floats (including integral ones like 3.0) and numeric strings.
    """
    if not isinstance(target, dict):
        raise DataFormatError(
            f"{source}: target must be a JSON object, got {type(target).__name__}"
        )
    if "plan" not in target:
        raise DataFormatError(f"{source}: target is missing the 'plan' key")
    extra = sorted(set(target) - {"plan"})
    if extra:
        raise DataFormatError(f"{source}: target has extra key(s): {extra}")
    n = target["plan"]
    if isinstance(n, bool) or not isinstance(n, int):
        raise DataFormatError(
            f"{source}: 'plan' must be an integer, got {type(n).__name__} ({n!r})"
        )
    if not (PLAN_MIN <= n <= PLAN_MAX):
        raise DataFormatError(
            f"{source}: 'plan'={n} is out of range [{PLAN_MIN}, {PLAN_MAX}]"
        )
    return n


def serialize_target(target: dict) -> str:
    """Serialize a (validated) target deterministically.

    For this contract the result is always '{"plan": n}' — sorted keys,
    compact separators — so the same plan always produces the same
    training text.
    """
    validate_plan_target(target)
    return json.dumps(target, sort_keys=True, separators=(",", ":"), ensure_ascii=False)


@dataclass
class Record:
    id: str
    prompt: str
    target: dict

    @property
    def plan(self) -> int:
        return self.target["plan"]

    @property
    def target_text(self) -> str:
        return serialize_target(self.target)


def validate_record(obj, *, source: str = "<record>") -> Record:
    """Validate one parsed JSON value against the study contract."""
    if not isinstance(obj, dict):
        raise DataFormatError(f"{source}: line is not a JSON object")
    for key in ("id", "prompt", "target"):
        if key not in obj:
            raise DataFormatError(f"{source}: missing required field {key!r}")
    rid, prompt, target = obj["id"], obj["prompt"], obj["target"]
    if not isinstance(rid, str) or not rid:
        raise DataFormatError(f"{source}: 'id' must be a non-empty string")
    if not isinstance(prompt, str) or not prompt:
        raise DataFormatError(f"{source} (id={rid!r}): 'prompt' must be a non-empty string")
    validate_plan_target(target, source=f"{source} (id={rid!r}) target")
    return Record(id=rid, prompt=prompt, target=target)


def load_jsonl(path: str | Path) -> list[Record]:
    """Load and validate a JSONL data file. Fails loudly on the first bad line."""
    path = Path(path)
    records: list[Record] = []
    seen_ids: set[str] = set()
    with path.open(encoding="utf-8") as fh:
        for lineno, line in enumerate(fh, start=1):
            line = line.strip()
            if not line:
                continue
            try:
                obj = json.loads(line)
            except json.JSONDecodeError as exc:
                raise DataFormatError(f"{path}:{lineno}: invalid JSON: {exc}") from exc
            rec = validate_record(obj, source=f"{path}:{lineno}")
            if rec.id in seen_ids:
                raise DataFormatError(f"{path}:{lineno}: duplicate id {rec.id!r}")
            seen_ids.add(rec.id)
            records.append(rec)
    return records


# ------------------------------------------------------------ output side

@dataclass
class ScoredCase:
    """One evaluated dev case, as written into the eval results JSON."""

    id: str
    latency_s: float
    peak_rss_mb: float
    generated_text: str
    parsed: dict | None
    contract_valid: bool
    rejection_reason: str | None  # one of REJECTION_REASONS, or None if valid
    exact_match: bool

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "latency_s": round(self.latency_s, 4),
            "peak_rss_mb": round(self.peak_rss_mb, 1),
            "generated_text": self.generated_text,
            "parsed": self.parsed,
            "contract_valid": self.contract_valid,
            "rejection_reason": self.rejection_reason,
            "exact_match": self.exact_match,
        }


def classify_output(generated_text: str) -> tuple[dict | None, str | None]:
    """Validate one raw model output against the plan contract.

    Returns (parsed_object, None) if the output is a contract-valid
    {"plan": n}; otherwise (None, reason) where reason is one of
    REJECTION_REASONS:
      unparseable  - not JSON at all (incl. plain text and empty output)
      wrong_shape  - JSON, but not an object / no 'plan' key / 'plan' is
                     not an integer (bool, float, string, ...)
      extra_keys   - object with 'plan' plus additional keys
      out_of_range - integer plan outside [0, 8]
    """
    text = generated_text.strip()
    if not text:
        return None, "unparseable"
    try:
        parsed = json.loads(text)
    except (json.JSONDecodeError, ValueError):
        return None, "unparseable"
    if not isinstance(parsed, dict) or "plan" not in parsed:
        return None, "wrong_shape"
    n = parsed["plan"]
    if isinstance(n, bool) or not isinstance(n, int):
        return None, "wrong_shape"
    if set(parsed) - {"plan"}:
        return None, "extra_keys"
    if not (PLAN_MIN <= n <= PLAN_MAX):
        return None, "out_of_range"
    return parsed, None


def score_generation(generated_text: str, target: dict) -> tuple[dict | None, str | None, bool]:
    """Score one raw generation: (parsed, rejection_reason, exact_match)."""
    parsed, reason = classify_output(generated_text)
    if parsed is None:
        return None, reason, False
    return parsed, None, parsed == target


@dataclass
class EvalSummary:
    n: int = 0
    contract_valid: int = 0
    exact_match: int = 0
    rejections: dict = field(default_factory=dict)
    mean_latency_s: float = 0.0
    p50_latency_s: float = 0.0
    p95_latency_s: float = 0.0
    peak_rss_mb: float = 0.0
    cases: list = field(default_factory=list)

    def to_dict(self) -> dict:
        return {
            "n": self.n,
            "contract_valid": self.contract_valid,
            "exact_match": self.exact_match,
            "contract_valid_rate": (self.contract_valid / self.n) if self.n else 0.0,
            "exact_match_rate": (self.exact_match / self.n) if self.n else 0.0,
            "rejections": dict(self.rejections),
            "mean_latency_s": round(self.mean_latency_s, 4),
            "p50_latency_s": round(self.p50_latency_s, 4),
            "p95_latency_s": round(self.p95_latency_s, 4),
            "peak_rss_mb": round(self.peak_rss_mb, 1),
            "cases": [c.to_dict() if hasattr(c, "to_dict") else c for c in self.cases],
        }


def summarize(cases: list[ScoredCase]) -> EvalSummary:
    """Aggregate per-case scores into an EvalSummary (pure function)."""
    import statistics

    summary = EvalSummary(n=len(cases), cases=list(cases))
    summary.rejections = {reason: 0 for reason in REJECTION_REASONS}
    if not cases:
        return summary
    latencies = sorted(c.latency_s for c in cases)
    summary.contract_valid = sum(1 for c in cases if c.contract_valid)
    summary.exact_match = sum(1 for c in cases if c.exact_match)
    for c in cases:
        if c.rejection_reason is not None:
            summary.rejections[c.rejection_reason] = (
                summary.rejections.get(c.rejection_reason, 0) + 1
            )
    summary.mean_latency_s = statistics.fmean(latencies)
    summary.p50_latency_s = latencies[len(latencies) // 2]
    # nearest-rank p95
    summary.p95_latency_s = latencies[min(len(latencies) - 1, int(0.95 * len(latencies)))]
    summary.peak_rss_mb = max(c.peak_rss_mb for c in cases)
    return summary
