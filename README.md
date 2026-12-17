# Q+ Working Model

A mathematical working model of the Q+ framework, by Shannon M. Gill.

The coined quantum walk on the 72-state ring geometry is the model's dynamics; the classical walk is retained as the null-model comparison. Every gap in the source material is closed by an adopted definition with executed proof. Definitions adopted where the original was silent are marked MODEL ASSUMPTION in the specification and are not presented as the original specification. The original material is preserved in the workstream directories (`ws1-formalisation/` … `ws4-engineering/`) and remains distinguishable from this model.

Diagram assessment: https://alphatecau.github.io/qplus-diagram-assessment/

## 1. The problems

1. A ± B = C² has undefined operators and, read literally, forces C = 0.
2. Φ, X, F, t, the g slots and "0" are undefined or conflated.
3. K is undefined; the second diagram matrix is incomplete with non-arithmetic entries (ψ, ⊙, ∞); M's claims are untested.
4. 36⁰ breaks the superscript pattern.
5. Ring rules, radii 7–8 and the boundary rule are unstated.
6. Time 6936 has no derivation or units.
7. 3,6,9,9,9 has no stated generating rule.
8. Doubling mod 9 can never reach 3-6-9 — the coupling operator is missing.
9. Letter values conflict (A(3)/B(6)/C(9) vs A(1)–E(5)).
10. Inner red repeats and centre Z/Y duplication are unexplained.
11. Primes are promised by the legend but not implemented.
12. 3.14 and 4.15 are underived.
13. Entropy, arrow of time, Photo 51 and 2.34 bits are undefined or unsupported.
14. "Chaos Theory = Quantum Mechanics" is asserted as an identity.
15. 27 / 729 / 999² are unmoored counts.
16. Coin, shift, boundary, initial state and layer-boundary rules are unstated or ambiguous.
17. The 39-function register, 2017 source, section 28 list and 40 MAT decisions are unrecovered.

## 2. The answers

1. Residual R = A + σB − C²; equilibrium [R=0]; C relaxes to √(A+σB); unattainable cases report the exact floor and status 0_U.
2. Φ(C)=αC+β (canonical α=1,β=0); X=(Φ(C),status); g = weighted evidence mean; F = relaxation; t discrete; five typed zeros.
3. K variants named per use; N_c completion (⊙=0, ψ_c=1/√3, Λ=10 replacing ∞, ellipses 0); det M = 0 proved; D(S)=tr(S)/3=c².
4. s(n)=(n−26) mod 10; 0 at 36 = cycle completion/reset.
5. Ring-major (proved); radii 7–8 = history + transition rings; periodic boundary (forced by unitarity).
6. T = 72·96+24 = 6936 steps, grand-cycle period (adopted definition).
7. a_n = 3·min(n,3), used as the coupling ramp.
8. Γ = index shift +2 (dr +2 mod 9), unitary U_Γ(θ)=exp(iθH_Γ) inside the walk.
9. λ(letter) = dr(alphabet position); A(3) etc. are system values f(p)=3p — distinct quantities.
10. Inner red = residue-class representatives; centre Z/Y = blue-register entries, not states.
11. Prime states = 20 primes ≤ 72 with phase coupling U_P(π/3).
12. π exact; 4.15 replaced by exact constants (mean distance 4.5, RMS 4.932883).
13. Entropy = walk von Neumann/Shannon entropy; arrow = dephasing entropy production; Photo 51 dropped; 2.34 bits non-identifying.
14. Spectral replacement: eigenphase statistics Wigner–Dyson vs Poisson; distances preserved exactly.
15. 27 = Z₂₇ residue classes partitioning the 72 states; 729 = 27²; 999² replaced by log₂72 / log₂216 maxima.
16. Fourier coin, WS3 shift, periodic boundary, canonical initial state, C-within-D layer boundary.
17. Left open honestly: historical items remain Russell's to supply and supersede assumptions by version.

## 3. All that works (verified by execution)

| Check | Result |
|---|---|
| Tests | 58/58 model tests; WS1 55/55, WS2 31/31, WS3 18/18, WS4 29/29; experiments 16/16 |
| T1 Unitarity | ‖U†U−I‖ = 3.9×10⁻¹⁴; probability error ≤ 2.0×10⁻¹⁴ (100 steps); distance preserved 0.206878 → 0.206878 (50 steps) |
| T2 Sectors | D preserves sectors, never reaches 3-6-9 from units; Γ maps 24/48 unit states into S₃₆₉; ⟨D,Γ⟩ = two 36-state orbits meeting both sectors |
| T3 Equilibrium | decay ratio 0.7500 exactly (=1−η); floor −3.000000 exact; walk-driven max\|R\| = 0.048 (t≥20); varying-drive tracking RMS 0.470, max\|R\| 1.166 within derived bound |
| T4 Light cone | bare walk 0 violations (speed 1, 100 steps); full-model leakage beyond speed-2 max 6.9×10⁻³ |
| T5 Entropy | closed H decreases 44/100 steps (not monotone — reported honestly); dephased S monotone 0.119 → 7.526 bits; walk von Neumann S = 1.477 / 1.530 / 1.567 bits at t=10/50/100 (max 1.585) |
| P1 Spread | quantum partition-variance exponent 1.825 ± 0.036, radius 1.799 ± 0.045, vs classical 1.000; torus MSD ratio peak 1.73× |
| P2 Coupling | MSD t=20 ratio 1.290×; sector-mass time-avg +0.0159 (z=2.09, modest); entropy gain +0.981 bits generic (random +1.033 ± 0.003) |
| P3 Prime | return prob. 0.0138 vs 0.0279 no-phase; shuffled null 0.0125 ± 0.0060 → not prime-specific (honest negative) |
| P4 Spectral | ⟨r⟩ = 0.618 (CUE 0.603, Poisson 0.386) |
| Classical null | exponent 1.000; time-averaged participation ratio 33.1 vs quantum 47.7 |
| Diagram | det M = 0; D(S) = 7.539345; c = 2.745787; mean distance 4.5; RMS 4.932883 |

## Install and run

Requires Python 3.12 and NumPy.

```bash
git clone https://github.com/alphatecau/qplus-formalisation.git
cd qplus-formalisation
pip install -e .
python -m qplus                       # headline experiments + results summary
python -m unittest discover -s tests  # full test suite (model + regressions)
python examples/run_model.py          # worked example
```

`python -m qplus` runs every quantitative claim, writes `results.json`, and prints the headline numbers (unitarity, spread exponent, spectral ⟨r⟩, equilibrium decay, checks passed). The example walks the 72-state geometry for 100 steps and prints spread, entropy and equilibrium numbers; its verified output is committed at `examples/example-output.txt`.

## Repository layout

- `qplus/` — the installable package: `constants`, `geometry`, `residues`, `equation`, `matrices`, `operators`, `evolution`, `metrics`, `layers`, `experiments`.
- `tests/` — 58 model tests plus WS1–WS4 regression tests; CI runs the suite on every push.
- `examples/` — runnable example with committed verified output.
- `model/` — the v1.0 specification and records: [MODEL-SPEC.md](model/MODEL-SPEC.md), [GAP-CLOSURE.md](model/GAP-CLOSURE.md), [RESULTS.md](model/RESULTS.md), `results.json` (seed 20261218).
- `ws1-formalisation/` … `ws4-engineering/` — the four workstreams the model integrates (formalisation, geometry, quantum walk, engineering baseline), each with its own `SHA256SUMS.txt`.

## Limitations

- Nothing here is presented as the original Q+ specification. Every adopted definition is marked MODEL ASSUMPTION in [MODEL-SPEC.md](model/MODEL-SPEC.md) and is superseded by version when the original is supplied.
- Still Russell's to supply: the 2017 source, the section 28 test list, the 40 MAT decisions, the original 2.34-bit distribution, and any matrix entries differing from the stated completion.
- Two honest negatives are part of the record: the prime-phase effect is real but not prime-specific against shuffled nulls, and Γ's entropy gain is generic rather than Γ-specific. Closed-model entropy is not monotone; the arrow of time holds under dephasing only.
- The model is mathematics, executed and tested. It makes no physical claim beyond its stated predictions, each of which carries its falsification condition in the specification.

Package v1 (17 December 2026) ZIP SHA-256: `ab6e18d3d530cdc3f51228032fa86952a6305b51c9720e39729905cb167b2e39`
