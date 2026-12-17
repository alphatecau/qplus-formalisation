# Q+ Formalisation — Working Model

By Shannon M. Gill. Diagram assessment: https://alphatecau.github.io/qplus-diagram-assessment/

This repository contains a complete mathematical working model of Q+ (`model/`, tag `v1.0-working-model`), built around the coined quantum walk as its dynamics, plus the four preserved workstreams it was built from (`ws1-formalisation/` … `ws4-engineering/`). The original equation and source material remain preserved and distinguishable from the model. Definitions adopted where the original was silent are the model's definitions, marked MODEL ASSUMPTION in `model/MODEL-SPEC.md` — not presented as the original specification.

## 1. The problems

1. The equation A ± B = C² has undefined operators; read literally it forces C = 0.
2. Φ (≡), X, F, t and the g slots are undefined; "0" conflates five different concepts.
3. Matrix K is undefined; the diagram's second matrix has missing entries and non-arithmetic entries (ψ, ⊙, ∞); M's determinant and magic claims are untested.
4. 36⁰ breaks the superscript pattern (Russell: deliberate, no rule stated).
5. Ring-chart rules are unstated; radii 7–8 (24 of 96 cells) have no assigned role; the boundary rule is unstated.
6. "Time 6936" has no derivation or units.
7. The sequence 3,6,9,9,9 has no stated generating rule.
8. Doubling mod 9 can never reach the 3-6-9 sector — the coupling operator is missing.
9. Letter values conflict: A(3)/B(6)/C(9) versus A(1)–E(5).
10. Inner red repeats (a³/b⁶/c) and centre Z/Y duplication are unexplained.
11. The legend promises primes; no prime rule is implemented in the diagram.
12. 3.14 and 4.15 are stated without derivation.
13. Entropy, the arrow of time, Photo 51 and the 2.34-bit figure are undefined or unsupported.
14. "Chaos Theory = Quantum Mechanics" is asserted as an identity.
15. 27 nodes, 729 and 999² are unmoored counts (the 3-6-9 sector of a 72-layer has 24 states, not 27).
16. Coin, shift rule, boundary and initial-state conventions are unstated; the layer-boundary rule is ambiguous (coverage vs convergence).
17. The historical 39-function register and 8 engines are unrecovered; the 2017 source, section 28 test list and 40 MAT decisions have not been supplied.

## 2. The answers

1. Residual form R = A + σB − C², σ ∈ {−1,+1} recorded; equilibrium is [R = 0]; C relaxes to √(A+σB) when attainable, and reports the exact residual floor when it is not.
2. Φ(C) = αC + β (α ≠ 0, canonical α=1, β=0); X = (Φ(C), status); g = weighted evidence mean; F = relaxation dynamics; t = discrete steps; five typed zeros (0_num, [R=0], 0_U, 0_O, 0_L).
3. K split into named variants (adjacency, transition, relevance, unitary — never interchanged); second matrix completed as N_c (φ, π exact; ⊙ = 0 origin entry; ψ_c = 1/√3; ∞ replaced by finite cutoff Λ=10; ellipses 0); det M = 0 proved, M is not magic; correspondence D(S) = tr(S)/3 = c².
4. Cycle closure: superscript s(n) = (n−26) mod 10; 0 at 36 = completion/reset event.
5. Ring-major mapping (proved against both orientation anchors); radii 7–8 = history ring + layer-transition ring; periodic boundary (forced by unitarity for coin-preserving shifts).
6. T = 72·96 + 24 = 6936 steps, adopted as the grand-cycle period (non-uniqueness of the arithmetic recorded).
7. Saturating rule a_n = 3·min(n,3); used as the coupling ramp κ ∈ {1/3, 2/3, 1, 1, …}.
8. Γ = index shift +2 (digital root +2 mod 9; 1→3, 4→6, 7→9), entering the walk as U_Γ(θ) = exp(iθH_Γ). Doubling D preserves sectors; Γ connects them.
9. One letter map: λ = digital root of alphabet position. A(3)/B(6)/C(9) are system values f(p)=3p — a different quantity; the conflation is corrected.
10. Inner red letters are residue-class representatives at spokes (repeats are not states); centre Z/Y are blue-register entries, not states. No double-counting.
11. Prime states = the 20 primes ≤ 72, carrying a phase coupling U_P(π/3) inside the walk.
12. π exact (3.14 is a truncation); 4.15 replaced by exact model constants (mean graph distance 4.5, RMS 4.932883).
13. Entropy = the walk's von Neumann/Shannon entropy; arrow of time = entropy production under dephasing (monotone), with the closed model's non-monotonicity reported honestly; Photo 51 dropped as analogy only; 2.34 bits shown non-identifying (≥6 outcomes required), original distribution still to be supplied.
14. Replaced by a testable spectral statement: eigenphase statistics are Wigner–Dyson, not Poisson; state distances are preserved exactly (no classical chaos in the closed model).
15. 27 nodes = residue classes modulo 27 (they partition the 72 states; 9 are the 3-6-9 classes); 729 = 27² counting identity; 999² replaced by exact entropy maxima (log₂72, log₂216).
16. Fourier coin canonical (Grover variant retained); WS3 shift rule; periodic boundary; canonical initial state (state 31, symmetric coin); layer boundary = C-within-D (convergence resolves states, 72/72 coverage completes layers, transition fires only at full coverage).
17. Not fillable by construction: the historical register stays UNRECOVERED and the missing source items stay listed as Russell's to supply; the model implements its own defined operator set and stands on its own evidence until they arrive.

Full definitions, justifications and proofs: `model/MODEL-SPEC.md`. Gap-by-gap record: `model/GAP-CLOSURE.md`.

## 3. What works (verified by execution)

- **Tests:** 58 model tests pass; workstream regressions pass — WS1 55/55 checks, WS2 31/31 checks, WS3 18/18 tests, WS4 29/29 tests.
- **Unitarity:** ‖U†U−I‖ = 3.9×10⁻¹⁴; probability conserved to 2.0×10⁻¹⁴ over 100 steps; state distance preserved exactly (0.206878 → 0.206878 over 50 steps).
- **Sectors:** doubling preserves sectors and never reaches 3-6-9 from units; Γ maps 24/48 unit states into the 3-6-9 sector; ⟨D,Γ⟩ has two 36-state orbits, each meeting both sectors.
- **Equilibrium:** residual decays at exactly 0.7500 per step (=1−η); unattainable floor exact (−3.000000); walk-driven equilibrium max|R| = 0.048 after t=20 (C\* = √10); varying-drive tracking RMS 0.470.
- **Light cone:** bare walk 0 violations of the speed-1 cone in 100 steps; full-model leakage beyond speed-2 cone peaks at 6.9×10⁻³.
- **Spread:** quantum partition-variance exponent 1.825 ± 0.036 (radius 1.799 ± 0.045) vs classical 1.000 exactly (48×24 diagnostic); 72-torus MSD ratio peaks at 1.73×; time-averaged participation ratio 47.7 vs classical 33.1.
- **Sector coupling:** MSD at t=20 is 1.29× coupling-off; 3-6-9 mass oscillates (max swing 0.205), time-averaged shift +0.0159 (z = 2.09 vs shuffled masks — modest); entropy gain +0.981 bits is generic delocalisation (random couplings +1.033 ± 0.003 (matched protocol)), not Γ-specific.
- **Prime coupling:** return probability 0.0138 vs 0.0279 without phase — but within 2σ of shuffled 20-state masks (0.0125 ± 0.0060, matched protocol): real effect, not prime-specific. Reported as an honest negative.
- **Entropy:** walk von Neumann entropy 1.477 → 1.530 → 1.567 bits (t=10/50/100; max 1.585); closed-model Shannon entropy decreases on 44/100 steps (not monotone); dephased entropy monotone 0.119 → 7.526 bits.
- **Spectral:** eigenphase ⟨r⟩ = 0.618 (CUE 0.603, Poisson 0.386).
- **Diagram arithmetic:** det M = 0; D(M+N_c) = 7.539345, c = 2.745787; mean graph distance 4.5 exact, RMS 4.932883; motif classes partition the 72 states exactly.

Reproduce: `cd model && python3 -m unittest test_model -v && python3 experiments.py` (writes `results.json`). Each directory carries `SHA256SUMS.txt`; verify with `sha256sum -c SHA256SUMS.txt`.

Package v1 (17 December 2026) ZIP SHA-256: `ab6e18d3d530cdc3f51228032fa86952a6305b51c9720e39729905cb167b2e39`
