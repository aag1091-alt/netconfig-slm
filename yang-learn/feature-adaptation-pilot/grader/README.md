# grader/ — independent scoring (scaffold, no code yet)

Contract:
- Inputs: a case record, the oracle's expected outcome, and a candidate
  output (model-only or end-to-end, labeled as such).
- Outputs: per-case scores (exact intent AND preservation, clarification /
  no-op correctness with zero partial changes, unnecessary edits, output
  length, failure class) and whole-contrast-group pass/fail, including the
  replan-to-no-op second pass.
- Independence rule: the grader re-derives comparisons from the states
  themselves; it shares no definitions with generator/ or oracle/ beyond
  the schema and the case-record format, and never imports their code.
  YANG validity is reported but never gates a pass on its own.
