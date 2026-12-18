# generator/ — case generation (scaffold, no code yet)

Contract:
- Inputs: a feature recipe (plain English + structured requirements, schema
  excerpt, prerequisites, scope, allowed overrides, explicit permission
  flags), a family definition (F1 access+voice, F2 routed L3), and a
  direction flag (backward desired-first or forward independent-start).
- Outputs: case records {request, recipe, starting state, metadata} —
  starting states and requests ONLY. The generator never emits expected
  states or decisions; those belong to the oracle.
- Independence rule: shares no definitions with grader/ beyond the schema
  and the case-record format. It must not import oracle/ or grader/ code,
  and must not encode the expected outcome in the case metadata.
