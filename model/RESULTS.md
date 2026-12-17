# Q+ Working Model v1.0 — Report

By Shannon M. Gill, 18 December 2026. Detail behind these lists: `MODEL-SPEC.md`. Numbers: `results.json` (seed 20261218), produced by `experiments.py`.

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

## 3. What works (verified by execution)

- **Tests:** 58/58 model tests; WS1 55/55, WS2 31/31, WS3 18/18, WS4 29/29.
- **T1 Unitarity:** ‖U†U−I‖ = 3.9×10⁻¹⁴; probability error ≤ 2.0×10⁻¹⁴ (100 steps); distance preserved 0.206878 → 0.206878 (50 steps).
- **T2 Sectors:** D preserves sectors, never reaches 3-6-9 from units; Γ maps 24/48 unit states into S₃₆₉; ⟨D,Γ⟩ = two 36-state orbits meeting both sectors.
- **T3 Equilibrium:** decay ratio 0.7500 exactly (=1−η); floor −3.000000 exact; walk-driven max|R| = 0.048 (t≥20), C\* = √10; varying-drive tracking RMS 0.470, max|R| 1.166 within derived bound.
- **T4 Light cone:** bare walk 0 violations (speed 1, 100 steps); full-model leakage beyond speed-2 max 6.9×10⁻³, 0 at t=10.
- **T5 Entropy:** closed H decreases 44/100 steps (not monotone); dephased S monotone 0.119 → 7.526 bits; walk von Neumann S = 1.477 / 1.530 / 1.567 bits at t=10/50/100 (max 1.585); H(P₁₀₀) = 5.892 vs classical 5.170.
- **P1 Spread:** quantum partition-variance exponent 1.825 ± 0.036, radius 1.799 ± 0.045, vs classical 1.000 (48×24, t=2..12); torus MSD ratio peak 1.73×.
- **P2 Coupling:** MSD t=20 ratio 1.290×; sector-mass time-avg +0.0159 (z=2.09, modest), max |Δ| 0.205; entropy gain +0.981 bits generic (random +1.033 ± 0.003, matched protocol).
- **P3 Prime:** return prob. 0.0138 vs 0.0279 no-phase; shuffled null 0.0125 ± 0.0060 (matched protocol) → not prime-specific (honest negative).
- **P4 Spectral:** ⟨r⟩ = 0.618 (CUE 0.603, Poisson 0.386).
- **Classical null:** exponent 1.000, return prob. t=100 0.0278, time-averaged participation ratio 33.1 vs quantum 47.7; PR of time-averaged distribution 70.2 vs 70.5.
- **Diagram:** det M = 0; D(S) = 7.539345; c = 2.745787; mean distance 4.5; RMS 4.932883.
