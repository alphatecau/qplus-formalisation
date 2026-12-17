# Test Baseline — Qplus-Engineering-Baseline-v1

Author: Shannon Gill (Workstream 4)
Date: 17 December 2026
Status: Baseline procedure defined and executed once (baseline-run-001)
against the candidate engine. Historical test counts remain unverified
history; the baseline starts clean.

## Basis

The Aegis reply of 7 December 2026 (Q12) records that no single
historical test total can presently be certified, and that the solution
is to establish a new reproducible baseline rather than defend an
unsupported cumulative number. The required verification process is:
versioned source code and test manifest; clean environment
installation; execute identified tests and assertions; timestamped
results and cryptographic hashes; independent reproduction.

This document defines that baseline. A result counts as established
only when it has been produced under this procedure.

## Historical count register

Each figure below is recorded with the status given in the Aegis reply.
These figures cannot simply be added together: some may represent test
methods, assertions, parameter combinations, repeated executions or
cumulative totals (Aegis reply Q12). None is certified. The baseline
does not attempt to reconcile them into a total; reconciliation would
require the source code, test parameters and version history for each
figure.

| Figure | What it reportedly counts | Aegis-recorded status | Baseline treatment |
|---|---|---|---|
| 85 | Tests (suite identity in question) | Suite identity unverified (Q12); whether it is the same suite as the 138 test methods is unknown (Q17) | Historical, unverified. Recovery requires the test identifiers from that suite version. |
| 138 | Test methods | Test-method register unverified (Q12); relationship to the 85 unknown (Q17) | Historical, unverified. Recovery requires the test-method register with identifiers. |
| 5,106 | Reported executions/count | Execution evidence required (Q12) | Historical, unverified. Recovery requires execution logs tied to versioned source. |
| 27,312 | Reported executions/count | Execution evidence required (Q12) | Historical, unverified. Recovery as above. |
| 201,184 | Assertions | Assertion register requires reconciliation (Q12) | Historical, unverified. Recovery requires the assertion register. |
| 991,674 | Cumulative total | Cumulative claim requires audit (Q12) | Historical, unverified. Not used. Cumulative figures are not accepted under this baseline. |
| 87,529 at QP-056 | QP-series cumulative count | Reported cumulative count in QP-series research reports (Q12) | Historical, unverified. Recovery requires the QP-056 report and its counting rule. |
| 3,116 | Unknown | Unknown — cannot be established what the figure represents (Q14) | Unresolved register entry. Must not be classified as a pass or fail count. |
| 14,989 | Phase 11 shortfall | Unknown — insufficient evidence to establish whether omitted assertions, skipped tests, unavailable dependencies, scope change or reporting error (Q15) | Unresolved register entry. Must not be classified as a successful or failed test count. |
| 197,312 of 199,194 | Assertions re-executed (99.055%; 1,882 outstanding) | Discrepancy confirmed; reason unknown; re-execution is not necessarily successful execution — pass, fail, skip and error totals must be separately established (Q16) | Historical, unverified. The arithmetic (199,194 − 197,312 = 1,882) is confirmed; nothing else about the figure is. |
| 72,000 vs 1,440 state IDs; 10,000 vs 300 multiples of three | v2.0 report figures | Unresolved discrepancy (Q13). Both ID quantities are arithmetically possible (72×1000, 72×20), which is a possible explanation, not evidence | Historical, unresolved. Recovery requires source code, test parameters and version history. |

Counting rule under this baseline: a test count is reported only as
(number of test methods executed, number passed, number failed, number
skipped, number errored) for one identified source version in one
identified run. Assertions are counted separately from test methods
where reported. Cumulative totals across runs or versions are not
reported.

## Baseline procedure

### 1. Versioned source

- Every baseline run identifies its source by: package name, version
  label, and SHA-256 hash of every source and test file executed.
- Source under test is copied into the run directory before execution;
  the run executes the copies, so the hashed bytes are the executed
  bytes.
- Any change to a source or test file creates a new version label and
  a new run. Results are never carried across versions.

### 2. Test manifest

Each run produces a manifest (`manifest.md` in the run directory)
recording:

- Run identifier and UTC timestamp.
- Source version label and SHA-256 hash of each source and test file.
- Environment: operating system, Python version, interpreter path,
  environment type (clean virtual environment or equivalent), and
  installed dependency versions (or "standard library only").
- Exact commands executed.
- Results: tests run, passed, failed, skipped, errored; full test
  output saved to a file with its SHA-256 hash.
- Verdict: PASS only when every executed test passes and the executed
  set matches the manifest's test list.

### 3. Clean-environment installation

- Create a fresh virtual environment (or equivalent isolated
  environment) inside the run directory. The environment is created
  for the run and is not reused across runs.
- Install dependencies from the versioned requirements specification
  only. For standard-library-only packages, record that no installation
  step is required and verify the interpreter version.
- Record `pip check` output (or equivalent) where dependencies exist.

### 4. Execution

- Run the identified tests with the environment's interpreter.
- Save complete output (stdout and stderr) to a results file; record
  its SHA-256 hash and the process exit status.
- A run that cannot execute (missing dependency, import failure) is
  recorded as NOT EXECUTED with the failure output preserved. It is
  never recorded as a pass.

### 5. Timestamped results and hashes

- Every run directory contains: source copies, test copies, manifest,
  results file, environment record, and a `SHA256SUMS.txt` covering
  the run's files.
- Timestamps are UTC, recorded at run start and completion.

### 6. Independent reproduction

- A second party, given only the run directory, repeats steps 3–4 in a
  fresh environment and compares: source hashes, test counts, verdict,
  and results content (byte-identical where output contains no
  timestamps or machine-specific paths; otherwise identical test
  outcomes with differences itemised).
- Reproduction is recorded in the run directory as a dated note with
  the reproducer's environment record. A result is independently
  reproduced only when that note exists and matches.

## Baseline run 001 — candidate engine (worked example)

Run directory: `baseline-run-001/`

Subject: `evaluate_candidate.py` and `test_evaluate_candidate.py`
(Shannon's candidate engine, this workstream). Standard library only;
no third-party dependencies.

The run followed the procedure above: source and test files copied
into the run directory and hashed; fresh virtual environment created;
test suite executed with the environment interpreter; full output,
exit status, environment record and hashes recorded in
`baseline-run-001/manifest.md`.

Result: see `baseline-run-001/manifest.md` for the recorded outcome.
The verdict recorded there is the only verdict this baseline asserts
for the candidate engine.

## What the baseline does not establish

- It does not certify any historical count in the register above.
- A passing candidate-engine run validates the candidate
  implementation against its tests. It does not validate the original
  Q+ equation, any historical engine, or any physical claim.
- Security verification (SEC-BYPASS-001 in `security-design.md`) is
  part of the release baseline for any production implementation and
  remains outstanding until an implementation exists to test.
