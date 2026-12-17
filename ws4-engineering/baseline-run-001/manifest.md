# Baseline Run 001 — Manifest

Run identifier: baseline-run-001
Subject: Shannon Gill candidate engine (`evaluate_candidate.py`) and its
test suite (`test_evaluate_candidate.py`), Qplus-Engineering-Baseline-v1
Run start (UTC): 2026-12-17T03:44:31Z
Run end (UTC): 2026-12-17T03:44:38Z
Verdict: PASS — 29 tests run, 29 passed, 0 failed, 0 skipped, 0 errored;
unittest exit status 0.

## Source identification

Source and test files were copied into this run directory before
execution; the hashed bytes are the executed bytes.

| File | SHA-256 |
|---|---|
| evaluate_candidate.py | 5989a60f1f42564c23b6868b3da4da3b6d8cfc017479053a126b2c4a8c7c38e5 |
| test_evaluate_candidate.py | 54c23b51b317a1cac53da08320487756bcc6cd5b0b7061c758027af80936703c |

## Environment

- Operating system: Linux htch-runtime 7.0.0-57-generic x86_64 GNU/Linux
- Python: 3.12.3
- Environment type: fresh virtual environment created for this run
  (`python3 -m venv .venv` in the run directory); removed after the
  run, to be recreated on reproduction.
- Dependencies: standard library only. `pip list` in the environment
  showed only pip 24.0. `pip check`: No broken requirements found
  (exit 0). Full record: `environment.txt`, `pip-check.txt`.

## Commands executed

```bash
cp ../evaluate_candidate.py ../test_evaluate_candidate.py .
python3 -m venv .venv
.venv/bin/python -m pip check
.venv/bin/python -m unittest test_evaluate_candidate -v
```

## Results

- Tests run: 29
- Passed: 29
- Failed: 0
- Skipped: 0
- Errored: 0
- unittest exit status: 0
- Full output: `test-output.txt`
  (SHA-256 4764d4e49286432487bbcb6720de061658e76255cec1cddba8d47d4f2b08beff)

Coverage of the required cases: residual equilibrium and
non-equilibrium; σ rejection of invalid values (0, 2, −2, 100, and
non-integer types); weighted X including zero-denominator and
negative-weight rejection; embedding round-trip D(E(x)) = x for
multiple x and n; layer generation counts (72) and identifier
uniqueness (IDs 73–144 for layer 2); completion and next-layer rules;
invalid-input rejection (non-numeric, boolean, NaN, infinite).

## Run file hashes

| File | SHA-256 |
|---|---|
| evaluate_candidate.py | 5989a60f1f42564c23b6868b3da4da3b6d8cfc017479053a126b2c4a8c7c38e5 |
| test_evaluate_candidate.py | 54c23b51b317a1cac53da08320487756bcc6cd5b0b7061c758027af80936703c |
| test-output.txt | 4764d4e49286432487bbcb6720de061658e76255cec1cddba8d47d4f2b08beff |
| environment.txt | 0ed84985e9ee4a6c522af18bb0cb7dec3b1c81a843b70cd3bf38a193344dcd94 |
| pip-check.txt | a980452fb08fe2dbc067a7b1aa6e4166e715f60d6d2284b0587e4f16396cf54b |
| run-start-utc.txt | 8ffa495e1bae45c1e4a4c7b7215db8b0535f7552bc344c1ea415ee8e2c1f617d |
| run-end-utc.txt | 2a4d40d0e60a917b3b59f6382d5378f7ddef9583af267aded0fb6e4f00b35d32 |

## Independent reproduction

Status: NOT YET INDEPENDENTLY REPRODUCED. To reproduce: create a fresh
virtual environment in a copy of this run directory, verify the source
hashes above, run `.venv/bin/python -m unittest test_evaluate_candidate -v`,
and compare test counts and verdict. Record the reproduction as a dated
note in this directory with the reproducer's environment record.

## Scope of this verdict

This PASS validates the candidate implementation against its tests
only. It does not validate the original Q+ equation, any historical
engine or test count, or any physical claim.
