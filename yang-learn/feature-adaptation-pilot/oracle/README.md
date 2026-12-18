# oracle/ — expected-state oracle (scaffold, no code yet)

Contract:
- Inputs: a case record from generator/ (request, recipe, starting state).
- Outputs: the expected outcome — decision (edit / clarify / no-op), the
  expected final state, and negative controls (plausible-but-wrong states,
  each labeled with what it breaks). Every expected state is validated
  against the scoped YANG library with yangson before it leaves the oracle.
- Independence rule: the oracle computes expected states from the recipe
  and the schema, never from generator construction internals. It shares
  no definitions with grader/ beyond the schema and the case-record
  format. Permission decisions come from the recipe's explicit flags,
  never inferred from YANG validity.
