# Q+ Formalisation

Candidate formalisation work for the Q+ framework, by Shannon M. Gill.

Prepared under the terms of the Aegis reply of 7 December 2026: the original equation and source material remain preserved; candidate interpretations are separately versioned and attributed to Shannon Gill for Russell White's adjudication. Mathematical and scientific validity is determined by evidence.

Diagram assessment: https://alphatecau.github.io/qplus-diagram-assessment/

## Contents

- `ws1-formalisation/` — Qplus-Candidate-Formalisation-v1: symbol register, candidate definitions with worked evaluations, type-consistent equation, verification script (55 checks, 0 failures).
- `ws2-geometry/` — Qplus-Geometry-Model-v1: executable geometry model (31 asserted checks passed), geometry report with eight adjudication questions.
- `ws3-quantum/` — Qplus-Quantum-Walk-Results-v1: coined quantum walk on the 72-state geometry (NumPy reference, Qiskit Aer and pure-Python cross-checks agreeing), classical comparison, entropy analysis, claim assessments.
- `ws4-engineering/` — Qplus-Engineering-Baseline-v1: 39-function register, candidate engine with 29 tests, reproducible test baseline (run 001: 29/29 pass), security design, interface register, build-evidence statement.

Each directory carries its own `SHA256SUMS.txt`. Verification: run `sha256sum -c SHA256SUMS.txt` in each directory.

Package v1 (17 December 2026) ZIP SHA-256: `ab6e18d3d530cdc3f51228032fa86952a6305b51c9720e39729905cb167b2e39`

## Status

Candidates for adjudication. Nothing in this repository is presented as the original Q+ specification. Items requiring adjudication or source documents are listed in each deliverable (WS1: 14 items; WS2: 8 questions; WS3: 7 questions; WS4: Class C recovery requests).
