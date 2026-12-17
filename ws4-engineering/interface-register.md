# Q+ Interface Register — Qplus-Engineering-Baseline-v1

Author: Shannon Gill (candidate register, Workstream 4)
Date: 17 December 2026
Status: CANDIDATE REGISTER. The 17 interfaces below are the candidate
register proposed in the Aegis reply of 7 December 2026 (Q32). They are
not a transcription of an existing 17 interfaces.

## Basis and outstanding reconciliation

The Aegis reply (Q32) records that the existing reference to 12+5
interfaces does not establish that they constitute 17 distinct
mathematical interfaces, and that a formal specification is outstanding.
The candidate register I01–I17 was newly proposed there.

Outstanding: reconciliation against the original 12+5 reference. That
reconciliation requires the original interface list (Class C — Russell
supplies). Until it is supplied, this register stands as Shannon's
candidate register: each interface has an input/output contract and an
executable check, so the candidate set is testable as written, but it
must not be presented as the original 17.

Contract conventions:

- Inputs and outputs are typed. Invalid input is rejected with a
  defined error; no interface silently coerces or guesses.
- Every state-changing interface requires authorisation at the resource
  (see `security-design.md`) and writes an audit record.
- Identifiers: global state ID N = 72(L−1) + s; layer L ≥ 1; local
  state s ∈ 1..72.
- "Executable check" names a test that can be run against an
  implementation. Where the candidate engine in
  `evaluate_candidate.py` already provides the check, the test is named;
  otherwise the check is specified for implementation and marked
  SPECIFIED, NOT YET IMPLEMENTED.

## Register

### I01 — Information ingestion

- Purpose: accept external information into the system as structured
  records with provenance.
- Input: source identifier; payload (structured record); provenance
  metadata (origin, timestamp, collector).
- Output: ingestion receipt (record identifier, payload hash,
  timestamp) or rejection with reason.
- Contract: payloads without provenance are rejected. Accepted payloads
  are stored immutably; corrections are new records, not edits.
- Errors: missing provenance; malformed payload; duplicate submission
  (idempotency key required).
- Executable check: SPECIFIED, NOT YET IMPLEMENTED — ingest a record
  with provenance (accept, hash matches), ingest without provenance
  (reject), resubmit with same idempotency key (no duplicate created).

### I02 — Agenda encoding

- Purpose: encode Agenda information as A (candidate E_A).
- Input: agenda record (intended action, actor, context).
- Output: encoded A value with stated type and scale, or rejection.
- Contract: encoding is deterministic for identical input; the
  measurement scale and uncertainty handling are stated with the
  output. Encoding rules remain a Workstream 1 candidate pending
  adjudication.
- Errors: missing required fields; unencodable values.
- Executable check: SPECIFIED, NOT YET IMPLEMENTED — encode a fixed
  agenda record twice (identical output); encode an incomplete record
  (reject).

### I03 — Behaviour encoding

- Purpose: encode Behaviour information as B (candidate E_B).
- Input: behaviour record (observed action, actor, context, observation
  source).
- Output: encoded B value with stated type and scale, or rejection.
- Contract: as I02. Observation source is mandatory so observed and
  reported behaviour are never conflated.
- Errors: missing observation source; unencodable values.
- Executable check: SPECIFIED, NOT YET IMPLEMENTED — encode with and
  without observation source (accept / reject).

### I04 — Operator selection

- Purpose: select σ ∈ {−1, +1} for a consequence evaluation, with the
  selection rule stated.
- Input: evaluation context (A, B, case metadata); selection rule
  identifier.
- Output: σ and the rule trace that produced it.
- Contract: σ is always exactly −1 or +1. The selection rule is a
  candidate pending adjudication (fixed arithmetic, dynamic operator or
  information-dependent selection — Aegis reply Q1). No silent default.
- Errors: unknown rule identifier; context insufficient for the rule.
- Executable check: IMPLEMENTED IN PART — `evaluate_candidate.py`
  rejects any σ other than −1/+1 (`ResidualTests`); the selection rule
  itself is SPECIFIED, NOT YET IMPLEMENTED.

### I05 — Consequence evaluation

- Purpose: evaluate the consequence relation for (A, B, C).
- Input: A, B, C (finite real numbers under the candidate); σ from I04.
- Output: residual R = A + σB − C²; equilibrium flag (|R| ≤ tol, tol
  stated); or the candidate consequence C = √(A + σB) when solving.
- Contract: candidate definitions only; this interface is
  `evaluate_candidate()`, never `evaluate_original()`. Non-finite or
  non-numeric input is rejected.
- Errors: invalid σ; non-finite input; A + σB < 0 when solving for C.
- Executable check: IMPLEMENTED — `ResidualTests` and
  `EvaluateCandidateTests` in `test_evaluate_candidate.py` (equilibrium
  3 + 6 − 3² = 0; non-equilibrium; σ rejection; negative-radicand
  rejection).

### I06 — Y information assessment

- Purpose: assess the Y (right-side) information input for a conclusion.
- Input: Y value with provenance; assessment criteria identifier.
- Output: assessed Y with evidence weight w_Y ≥ 0 and criteria trace.
- Contract: weights are non-negative finite numbers; criteria are
  versioned so historical assessments retain their original criteria
  (Aegis reply Q45).
- Errors: missing provenance; unknown criteria version; negative weight.
- Executable check: SPECIFIED, NOT YET IMPLEMENTED — assess with a
  known criteria version (weight ≥ 0 returned); unknown version
  (reject).

### I07 — Z information assessment

- Purpose: assess the Z (left-side) information input for a conclusion.
- Input: Z value with provenance; assessment criteria identifier.
- Output: assessed Z with evidence weight w_Z ≥ 0 and criteria trace.
- Contract: as I06. Z/Y division is not used at this interface; Z and Y
  are assessed separately so the division/directional ambiguity
  (Aegis reply Q35) cannot enter silently.
- Errors: as I06.
- Executable check: SPECIFIED, NOT YET IMPLEMENTED — as I06.

### I08 — Conclusion generation

- Purpose: generate conclusion X from assessed Y and Z.
- Input: assessed Z, Y and weights w_Z, w_Y from I06–I07.
- Output: X = (w_Z·Z + w_Y·Y)/(w_Z + w_Y) under the candidate
  aggregation, with inputs echoed for traceability.
- Contract: w_Z + w_Y ≠ 0. The aggregation is a candidate (Aegis reply
  Q4); alternative aggregations (time, provenance) are variants, not
  silent substitutions.
- Errors: zero weight sum; negative or non-finite weight.
- Executable check: IMPLEMENTED — `WeightedXTests` (equal weights,
  weighted result, single nonzero weight, zero-denominator and
  negative-weight rejection).

### I09 — State addressing

- Purpose: assign and resolve global state identifiers.
- Input: layer L ≥ 1; local state s ∈ 1..72. Or a global ID N for
  reverse resolution.
- Output: N = 72(L−1) + s; or (L, s) for reverse resolution.
- Contract: identifiers are unique across all layers; out-of-range
  input is rejected.
- Errors: L < 1; s outside 1..72; N < 1.
- Executable check: IMPLEMENTED — `LayerTests` (`global_state_id`
  values 1, 72, 73, 216; out-of-range rejection).

### I10 — Geometric mapping

- Purpose: map a state to its geometric cell (radius, partition).
- Input: local state s; mapping identifier (ring-major or
  sector-major candidate).
- Output: (radius, partition) under the named mapping.
- Contract: the mapping used is always named in the output; the two
  candidates are never mixed within one result. Canonical mapping
  remains outstanding (Aegis reply Q28; Workstream 2).
- Errors: unknown mapping identifier; s outside 1..72.
- Executable check: SPECIFIED, NOT YET IMPLEMENTED in this workstream —
  state 17 gives radius 2, partition 5 (ring-major) and radius 5,
  partition 3 (sector-major); orientation check: state 1 at 3 o'clock,
  state 10 at 12 o'clock. Implementation belongs to Workstream 2.

### I11 — Relevance assessment

- Purpose: assess relevance between information states.
- Input: two state identifiers; relevance criteria identifier.
- Output: relevance result (value and type stated by the criteria) with
  criteria trace.
- Contract: criteria may combine numerical and information-based
  conditions and may evolve; the criteria version used is recorded
  (Aegis reply Q26, U-003). Matrix K, if used, must state whether it is
  stochastic or unitary — the two are not interchangeable (Q33).
- Errors: unknown state; unknown criteria version.
- Executable check: SPECIFIED, NOT YET IMPLEMENTED — assess a known pair
  (result with criteria version recorded); unknown state (reject).

### I12 — Connection management

- Purpose: create, modify and withdraw connections between states and
  branches.
- Input: source and target identifiers; connection type; operation
  (create / modify / withdraw); authorisation credential.
- Output: connection record with history, or denial.
- Contract: connections operate at state and branch level; type changes
  preserve history; authorisation withdrawal prevents further access
  (Aegis reply Q26, U-003). Every operation is authorised at the
  resource and audited.
- Errors: unauthorised operation; unknown state or branch; withdrawn
  authorisation.
- Executable check: SPECIFIED, NOT YET IMPLEMENTED — create with valid
  scope (allow), create without scope (deny), withdraw authorisation
  then attempt access (deny). Security cases follow SEC-BYPASS-001 in
  `security-design.md`.

### I13 — Temporal evolution

- Purpose: advance state versions through time steps.
- Input: current state version; step input (new evidence or transition
  request); time representation identifier.
- Output: new state version with predecessor link, or rejection.
- Contract: history is preserved; a new version never overwrites its
  predecessor. The time representation (discrete step, event order,
  version sequence) is named; the candidate default is a discrete step
  index (Aegis reply Q5). Feedback, where used, follows a stated
  candidate such as A_{t+1} = H(A_t, X_t, E_t) with stability
  conditions stated (Q31) — currently undefined, so feedback is
  disabled until defined.
- Errors: unknown predecessor version; unnamed time representation.
- Executable check: SPECIFIED, NOT YET IMPLEMENTED — advance a version
  (predecessor retrievable unchanged); advance from an unknown version
  (reject).

### I14 — Layer transition

- Purpose: determine layer completion and generate the next layer.
- Input: the 72 state records of a layer, each with a recorded result
  or status.
- Output: completion verdict; on completion, 72 fresh states for layer
  L+1 with global IDs 73..144 for L = 1, and so on.
- Contract: completion requires exactly 72 states with unique,
  consecutive identifiers and a recorded status for every state.
  Unresolved and active-pending states satisfy completion and carry
  forward with their original criteria. Incomplete layers cannot
  generate a next layer. The mathematical role of Singularity Zero at
  the boundary remains undefined (Aegis reply Q45); the discrete
  completion rule above is the candidate operational form.
- Errors: wrong state count; duplicate identifiers; missing status.
- Executable check: IMPLEMENTED — `LayerTests` (counts, uniqueness,
  completion, carry-forward, incomplete-layer rejection).

### I15 — Authorisation

- Purpose: verify credentials and enforce scope at the protected
  resource.
- Input: credential; requested operation, state and branch.
- Output: allow or deny with reason code; audit record in both cases.
- Contract: verification order and deny-by-default behaviour as
  specified in `security-design.md`. Host identity never grants access.
- Errors: any verification failure is a denial, not an error state.
- Executable check: SPECIFIED, NOT YET IMPLEMENTED — SEC-BYPASS-001
  (cases 1–8 deny, case 9 allow) in `security-design.md`.
  Release-blocking until implemented and independently verified.

### I16 — Historical preservation

- Purpose: store and retrieve historical state versions, assessments
  and audit records without alteration.
- Input: record to preserve (with hash); or a retrieval request
  (identifier, version).
- Output: preservation receipt (identifier, hash, timestamp); or the
  exact preserved record.
- Contract: preserved records are immutable; retrieval returns
  byte-identical content or fails. Carried-forward assessments retain
  their original evaluation criteria.
- Errors: hash mismatch on retrieval; unknown identifier.
- Executable check: SPECIFIED, NOT YET IMPLEMENTED — preserve a record,
  retrieve it (bytes identical, hash matches), tamper with storage,
  retrieve again (failure reported, tampered bytes not returned as
  valid).

### I17 — Mathematical verification

- Purpose: verify consistency and reproducibility of mathematical
  results.
- Input: a result package (code version, inputs, parameters, seeds,
  outputs, hashes) in the test-manifest format of `test-baseline.md`.
- Output: verification verdict (reproduced / not reproduced) with the
  reproduced values and hash comparison.
- Contract: verification re-executes; it does not trust reported
  passes. A result that cannot be re-executed from its package is
  NOT REPRODUCED, with the missing element named.
- Errors: incomplete package; hash mismatch; execution failure.
- Executable check: IMPLEMENTED FOR THE CANDIDATE ENGINE —
  baseline-run-001 re-executes the candidate test suite from a clean
  environment and records hashes (see `test-baseline.md`). General
  package verification beyond the candidate engine is SPECIFIED, NOT
  YET IMPLEMENTED.

## Reconciliation status

- Candidate register I01–I17: defined above with contracts; checks
  implemented for I04 (partial), I05, I08, I09, I14, I17 (candidate
  engine scope).
- Original 12+5 interfaces: NOT RECOVERED. Reconciliation of the
  candidate register against the original list is outstanding and
  requires the original list from Russell.
- No interface in this register is presented as an original Q+
  interface. On reconciliation, each candidate interface is marked
  MATCHED, RENAMED, SPLIT, MERGED or NO ORIGINAL COUNTERPART, with the
  evidence recorded.
