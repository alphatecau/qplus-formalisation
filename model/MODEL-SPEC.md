# Q+ Working Model v1.0 — Mathematical Specification

**Author:** Shannon M. Gill
**Date:** 18 December 2026
**Status:** A complete mathematical working model of Q+, built around the coined quantum walk as its dynamics. Where the source material left a symbol or rule undefined, this specification adopts exactly one definition, states the justification, and marks it **MODEL ASSUMPTION**. Adopted definitions are the model's definitions; they are not presented as the original specification. The original material is preserved unchanged in `ws1-formalisation/` … `ws4-engineering/` and in the diagram assessment (https://alphatecau.github.io/qplus-diagram-assessment/).

**Implementation:** `qplus_model.py` (stdlib + NumPy). **Tests:** `test_model.py` (58 tests). **Experiments:** `experiments.py` → `results.json`. Every number in this specification is produced by those files.

---

## 1. State space

### 1.1 States and geometry

A layer has 72 states, s ∈ {1, …, 72}, with global identifier N = 72(L−1) + s for layer L ≥ 1. States sit on a 12 × 8 grid (96 cells) under the **ring-major** mapping

> r(s) = ⌊(s−1)/12⌋ + 1 ∈ {1,…,6},  p(s) = ((s−1) mod 12) + 1 ∈ {1,…,12},

partition 1 at east (3 o'clock), partitions increasing clockwise, θ(k) = (−30(k−1)) mod 360. Ring-major is the unique mapping satisfying both confirmed orientation anchors (s=1 east, s=10 north) and matches the diagram's green annuli exactly (WS2, 31 checks).

**Boundary (MODEL ASSUMPTION, forced).** The walk lives on radii 1–6 with periodic boundary in both coordinates. For a coin-preserving conditional shift, unitarity forces the radial map to be the cyclic shift (WS3 §1): a reflecting radial map is not a permutation and cannot appear in a unitary shift. Radii 7–8 hold no states and are not part of the Hilbert space; they are record rings (§7).

### 1.2 Residue structure

Every state carries a digital root dr(s) = 1 + ((s−1) mod 9) ∈ {1,…,9} (residue 0 mod 9 written 9). This partitions the 72 states into:

- **Unit sector** U = {s : dr(s) ∈ {1,2,4,5,7,8}} — 48 states;
- **3-6-9 sector** S₃₆₉ = {s : dr(s) ∈ {3,6,9}} — 24 states.

Each residue class contains exactly 8 states (72 = 8·9). Because 72 ≡ 0 (mod 9), dr(N) = dr(s) in every layer: layers are residue-identical and differ only through their records and statuses (§7).

**Prime states** P = {s ≤ 72 : s prime}, |P| = 20. Under ring-major every prime > 3 lies in partitions {1,5,7,11} (the mod-12 wheel); 2 and 3 sit in partitions 2 and 3.

### 1.3 Registers

- **Blue register:** blue spoke numbers 1–36, circle c, spoke k → 12(c−1)+k; mark = alphabet position for 1–26, and (n−26) mod 10 for 27–36. Decodes the diagram's 16 sampled marks exactly (WS2).
- **36⁰ (MODEL ASSUMPTION — cycle closure).** Superscript s(n) = (n−26) mod 10 for n ∈ 27..36 gives 1,2,…,9,0. The 0 at 36 = 4·9 denotes **cycle completion**: the blue counter resets and the completion event 0_L is eligible to fire (§7). This is the coherent reading of Russell's statement that "36 and 0 is deliberate": 0 is the reset value of a mod-10 counter, not a pattern break.
- **Letter values (MODEL ASSUMPTION — one map).** λ(letter) = dr(alphabet position): A=1,…,I=9,J=1,…,R=9,S=1,…,Z=8. The diagram's A(3)/B(6)/C(9) are **system values** f(p) = 3p at sequence positions p = 1,2,3 (§4.3), not letter values; the diagram conflates the two. The model distinguishes them everywhere: λ(A)=1 while f(1)=3. The A(1)–E(5) inner reading and the A(3)/B(6)/C(9) reading are thereby reconciled as two different quantities, and the conflation is recorded as a corrected diagram defect.
- **Inner red letters (MODEL ASSUMPTION).** An inner letter ℓ with superscript m ∈ {3,6,9} denotes the residue-class-m representative at that spoke. Repeats (a³, b⁶, c) are the same residue class appearing at several spokes, not distinct states; the state count is unaffected.
- **Centre Z/Y (MODEL ASSUMPTION).** Centre letters are blue-register entries (Y = 25, Z = 26 on circle 3; the doubled appearance is letter reuse across circles), not states. States are the green 72 only; there is no double-counting.
- **27-node motif (MODEL ASSUMPTION).** Nodes are residue classes modulo 27, indexed by base-3 digits (a,b,c) with ρ = a+3b+9c. The 9 nodes with a = 0 are the 3-6-9 classes. Each node stands for the class {s : s ≡ ρ (mod 27)} (2–3 states); the 27 classes partition the 72 states. Adjacency: nodes differing in exactly one base-3 digit (6-regular). The 729 tertiary count is retained as 27² (ordered node pairs); it is a counting identity, not a state space. Note the correction this forces: the 3-6-9 sector of one 72-layer has 24 states, so "27 nodes" cannot be that sector — the motif is the Z₂₇ class structure above.

---

## 2. The walk operator (the dynamics)

The model's dynamics is the coined quantum walk on ℋ = ℂ⁷² ⊗ ℂ³, dim 216, basis |s, c⟩, s = 0..71 (0-based), coin c ∈ {0,1,2}. The classical random walk on the same geometry is retained **only** as the null-model comparison (§6).

### 2.1 Coin and shift

Fourier coin C₃ = (1/√3)[[1,1,1],[1,ω,ω²],[1,ω²,ω]], ω = e^{2πi/3} (Grover coin G = (2/3)J − I retained as a variant). Conditional shift S (coin-preserving permutation):

- c=0: partition +1 (clockwise);  c=1: radius +1 (outward, cyclic);  c=2: partition −1.

U_walk = S (I₇₂ ⊗ C₃).

### 2.2 Sector-coupling operator Γ (the missing operator, supplied)

Doubling D: x ↦ 2x on the Z₉ residue component (via CRT on Z₇₂ ≅ Z₈ × Z₉, identity on Z₈) is a permutation of the 72 states that **preserves each sector**: units cycle 1→2→4→8→7→5→1, 3↔6, 9 fixed. Multiplication by 2 (coprime to 3) can never move a unit into the 3-6-9 sector. A Q+ model that wants 3-6-9 dynamics therefore needs a second operator. The model supplies it:

> **Γ: index shift +2 on Z₇₂**, i.e. s ↦ s+2 (mod 72). Γ shifts the digital root by +2 mod 9, mapping dr 1→3, 4→6, 7→9. Exactly 24 of the 48 unit states map into S₃₆₉.

Γ enters the walk as the unitary U_Γ(θ) = exp(iθH_Γ) ⊗ I₃, H_Γ = (Γ + Γ†)/2, with coupling strength ramped by the adopted 3,6,9,9,9 rule (§4.3): θ_t = θ_max·κ_t, κ_t = min(t,3)/3, θ_max = 0.5 rad (MODEL ASSUMPTION for the canonical strength; θ is a model parameter).

**Theorem (executed).** ⟨D, Γ⟩ has exactly two orbits of 36 states (index parity classes; D fixes the Z₈ component and Γ shifts it by 2), each orbit meeting both sectors. Doubling alone never reaches S₃₆₉ from U; Γ is what connects the sectors.

### 2.3 Prime-coupling operator

U_P(φ) = diag(e^{iφ} on prime states, 1 else) ⊗ I₃, canonical φ = π/3 (MODEL ASSUMPTION). Prime states are thereby **phase-coupling sites** inside the walk. Its measured effect is reported in §6 — including the honest negative result that the effect is not distinguishable from an arbitrary 20-state phase mask.

### 2.4 Full step and initial state

> U_step(t) = U_P(φ) · U_Γ(θ_t) · U_walk,  t = 1, 2, …

Canonical initial state: localised at state 31 (r=3, p=7), symmetric coin (1,1,1)/√3. Position distribution P_t(s) = Σ_c |ψ_t(s,c)|².

**Theorem T1 (unitarity, executed).** ‖U†U − I‖_F = 3.9×10⁻¹⁴; probability conserved to 2.0×10⁻¹⁴ over 100 steps. Hilbert-space distance between any two states is preserved exactly (0.206878 at t=0 and t=50): **the closed model has no Lyapunov divergence and therefore no classical chaos** — the diagram's title identity is replaced by the spectral statement in §5 (P4).

**Theorem T4 (light cone, executed).** The bare walk moves at most one graph step per step: P_t(s) = 0 for graph distance d(s, start) > t (0 violations in 100 steps). The full model adds Γ coupling (index shift +2) exponentiated, which carries exponentially small tails: leakage beyond the speed-2 cone peaks at 6.9×10⁻³ and is 0 at t=10. Γ hops themselves have graph distance ≤ 3 (distance-3 hops occur at the partition 11/12 wrap), so the speed-2 cone is a reference cone: the model's causal cone is speed 1 for the bare walk, and speed 2 up to coupling tails of order 10⁻² or smaller.

---

## 3. The equilibrium constraint (tested against the walk)

### 3.1 Definitions

> R(A, B, C) = A + σB − C²,  σ ∈ {−1, +1} (sector selector, recorded per evaluation)
> Equilibrium: [R = 0_num].  C* = √(A + σB) when A + σB ≥ 0 (attainable); otherwise no real C equilibrates.

A, B, C are dimensionless with [A] = [B] = [C]². Encodings (WS1, adopted): A = priority × confidence, B = intensity × reliability, each in [0,10], records retained. Consequence dynamics: C_{t+1} = C_t + η(C* − C_t), η = 0.25 canonical. Conclusion: Φ(C) = αC + β (canonical α=1, β=0; α ≠ 0 required for invertibility), X = (Φ(C), status), consistency condition Φ(C) = g(Z, w_Z, Y, w_Y) with g the weighted evidence mean. The slash in (²Z/¹Y) is an input separator, not division (adopted). (3),(6),(9) are system-value labels f(p), not coefficients (adopted).

**Typed zeros.** 0_num (numerical zero); [R = 0_num] (equilibrium condition); 0_U (unresolved status); 0_O (origin state — the canonical initial state of §2.4); 0_L (layer-transition event, §7). The equation's final "= 0" is [R = 0_num].

### 3.2 Walk-driven equilibrium

The constraint is tested against walk evolution by driving A and B from the walk itself:

> A_t = 10·(1 − m₃₆₉(t)),  B_t = 10·m₃₆₉(t),  m₃₆₉(t) = Σ_{s∈S₃₆₉} P_t(s).

**Theorem T3 (executed).** (i) Constant drive: R_t → 0 geometrically with asymptotic ratio exactly 1−η = 0.75 (measured 0.7500; R₆₀ = 5.7×10⁻⁷). (ii) Unattainable drive (A + σB < 0): C decays to 0 and R → A + σB exactly (measured −3.000000 for A−B = −3) — the residual floor is the drive deficit, and the state is recorded 0_U, never assigned a fabricated C. (iii) Walk-driven, σ=+1: A_t + B_t = 10 identically, C* = √10, and max|R| for t ≥ 20 is 0.048 — the residual sits at its relaxation transient (this branch tests the relaxation, since A_t + B_t = 10 for any distribution; the genuinely walk-dependent test is (iv)). (iv) Varying drive — A from unit-sector mass, B from prime-state mass, so the target C*_t moves with the walk: C tracks it with RMS residual 0.470 and max|R| = 1.166 for t ≥ 20, inside the derived tracking bound |R| ≤ (max|ΔC*|/η)(2·maxC* + max|ΔC*|/η). Under σ=−1 with the sector drive, unattainability requires m₃₆₉ > 1/2; in 200 steps of the canonical walk this never occurs (max m₃₆₉ = 0.437 coupling on, 0.478 off), so the σ=−1 branch remains attainable throughout — a measured property of the walk, stated so it can fail for other preparations (a preparation localised in S₃₆₉ does enter 0_U at t=0 and is handled without NaN).

### 3.3 Sequence, ramp, and time

p(n) = 1 + ((n−1) mod 3), f(n) = 3p(n) (superscripts are positions, parentheticals are values). The sequence 3,6,9,9,9 is adopted as **saturating multiples of 3**: a_n = 3·min(n,3), used as the coupling ramp κ_n = a_n/9 ∈ {1/3, 2/3, 1, 1, …} in §2.2.

**Time 6936 (MODEL ASSUMPTION).** T = 72·96 + 24 = 6936 model steps is adopted as the **grand-cycle period**: one full sweep in which each of the 72 states is audited against each of the 96 cells (72·96) plus the 24 reserved-cell records. Units: model steps. Grand-cycle phase = t mod 6936. The representation is not unique arithmetically (11,160 small-coefficient representations exist, WS2); it is adopted as a definition because it is the only candidate built solely from the model's own counts (72 states, 96 cells, 24 reserved), and it is computable in the engine (`grand_cycle_phase`).

### 3.4 Diagram matrices

M = [[3,6,9],[y,z,x],[1,2,3]]: row 1 = 3 × row 3, so **det M = 0 for all x,y,z** (proved by cofactor expansion; executed). M is singular, rank ≤ 2, not a magic square (row sums 18, x+y+z, 6).

Second matrix, adopted completion N_c ∈ ℝ³ˣ³: φ = (1+√5)/2 at (1,1), π exact at (1,3), centre ⊙ := 0 (origin entry — the additive identity at the centre position, adopted), ψ_c := Re ψ at the origin of the canonical initial state = 1/√3, placed at entry (3,1); ∞ replaced by the finite cutoff Λ = 10 at entry (3,3) (D(S) depends on Λ being diagonal: tr(S) includes it) (∞ is not a field element; D(M+N_c) grows linearly in Λ with no finite limit, so no working model can carry the ∞ entry — the cutoff is a stated parameter), ellipsis entries 0 (stated completion). Diagram σ := σ_±, so 0|σ| = 0_num. Correspondence: D(S) = tr(S)/3 = c² with S = M + N_c; canonical evaluation D(S) = 7.539345, c = 2.745787. K variants (kept distinct): K_adj (torus adjacency, degree 4), K_tr = K_adj/4 (row-stochastic), K_rel(i,j) = e^{−d(i,j)/2}, and U_K := U_walk (the unitary connection, §2.1; complex entries, norm-preserving — not stochastic) — each use names its variant; stochastic and unitary are never interchanged.

### 3.5 Constants 3.14 and 4.15

The model carries exact constants: π and φ as themselves (3.14 is a truncation of π, recorded as such). 4.15 has no derivation from the diagram and is **replaced** by the model's exact geometric constants: mean graph distance on the 72-torus = 4.5 exactly, RMS graph distance = √24.3̄3 = 4.932883, diameter 9, uniform MSD = 24.3333. Any future claim for 4.15 must derive it from stated quantities; until then it is an unsupported diagram value, and the model does not use it.

---

## 4. Entropy and the arrow of time

Model entropy is the walk's entropy: Shannon entropy H(P_t) of the position distribution, and von Neumann entropy S(ρ_coin) of the reduced coin state (equal to the reduced position entropy for the pure walk state; max log₂3 = 1.585 bits). Canonical walk: S = 1.477 bits at t=10, 1.530 at t=50, 1.567 at t=100 — the walk approaches maximal coin–position entanglement. H(P₁₀₀) = 5.892 bits against the classical 5.170 (= log₂36, parity-class uniform) and the absolute maximum log₂72 = 6.170.

**Theorem T5 (executed, includes an honest negative).** In the closed unitary model, H(P_t) is **not** monotone: it decreases on 44 of 100 steps (interference refocuses the distribution). There is no entropy-production arrow in closed dynamics. Under position-basis dephasing applied each step, von Neumann entropy is monotone non-decreasing (0.119 → 7.526 bits over 30 steps, post-step values), as pinching theorems require. **The model's arrow of time is therefore stated precisely: entropy production is a decoherence phenomenon; the closed walk has none.** The "999² entropy budget" is replaced by the exact maxima above (log₂72 ≈ 6.170 bits position, log₂216 ≈ 7.755 bits full space); 999² = 998001 is retained only as an arithmetic identity. Photo 51 is removed from the claim set: it shares a visual X motif with the light-cone sketch and no equation, mechanism or scale; the cone sketch is retained as the schematic of the model's discrete light cone (§2, T4). The 2.34-bit figure requires ≥ 6 outcomes and does not identify a distribution (WS3); the original probabilities remain unrecovered (§8).

---

## 5. Predictions (falsifiable, executed)

**P1 — Ballistic spread.** On a 48×24 diagnostic torus (boundary-free window), coordinate-variance growth exponents (window t=2..12): quantum partition variance **1.825 ± 0.036**, quantum radius variance **1.799 ± 0.045**, classical **1.000** exactly in both coordinates. Falsified if the quantum exponent ≤ 1.3 under the stated protocol. On the 72-torus the same distinction appears compressed: MSD ratio (quantum/classical) peaks at 1.73.

**P2 — Sector coupling.** With Γ coupling on, MSD at t=20 is **1.29×** the coupling-off value (falsified below 1.2×). Sector mass m₃₆₉ oscillates with max |Δ| = 0.205 against coupling-off; its time-averaged shift is +0.0159 (z = 2.09 against shuffled-sector masks — modest, reported as such). Entropy gain from coupling (+0.981 bits time-averaged) is **generic delocalisation**: random couplings of identical cycle structure under the matched ramped protocol give +1.033 ± 0.003 bits, so Γ's structure delocalises slightly *less* than random. The model claims the MSD and sector-oscillation effects for Γ; it does not claim a Γ-specific entropy effect.

**P3 — Prime coupling (honest negative).** Prime phase φ=π/3 changes return probability at t=100 from 0.0279 (no phase) to 0.0138. But against 30 shuffled 20-state phase masks under the matched ramped protocol (mean 0.0125 ± 0.0060), the prime mask lies **within 2σ**: the effect is real against no-phase and **not prime-specific**. The model retains prime coupling as a defined operator and claims no special prime dynamics on current evidence. Falsification path for any future prime claim: beat the shuffled-mask null at |z| > 3 on a pre-registered observable.

**P4 — Spectral statistics (the chaos replacement).** Eigenphase spacing ratio of U_step: **⟨r⟩ = 0.618**, against Poisson 0.386 and CUE (Wigner–Dyson) 0.603. The model's testable replacement for "Chaos Theory = Quantum Mechanics" is: *the walk unitary's eigenphase statistics are Wigner–Dyson, not Poisson* — currently satisfied. A single 216-dimensional unitary gives suggestive, not decisive, statistics; the statement is about the model, not about nature.

**P5 — Equilibrium rate.** Residual decay ratio under constant drive tends to 1−η asymptotically (0.7500 measured at η=0.25 over t=40..59; finite-t ratios approach it from above); walk-driven σ=+1 equilibrium holds with max|R| = 0.048 after t=20, and varying-drive tracking RMS residual is 0.470 (T3(iv)). Falsified by any deviation beyond numerical tolerance under the stated protocol.

---

## 6. Null-model comparison (summary)

| Observable | Q+ walk | Classical null | Shuffled/random nulls |
|---|---|---|---|
| Variance exponent (diagnostic) | 1.825 ± 0.036 | 1.000 exact | — |
| MSD ratio peak (72-torus) | 1.73× classical | 1 (reference) | — |
| Time-averaged participation ratio | 47.7 | 33.1 | quantum walk stays ~44% more delocalised on average |
| PR of time-averaged distribution | 70.5 | 70.2 | both near-uniform in time average |
| Return prob. t=100 | 0.0138 | 0.0278 | prime mask within shuffled null |
| H(P₁₀₀) | 5.892 bits | 5.170 bits | — |
| Sector-mass time-avg shift (coupling) | +0.0159 | 0 (uniform stationary) | z = 2.09 vs shuffled masks |
| Entropy gain from coupling | +0.981 bits | — | +1.033 ± 0.003 random couplings (matched protocol): **not Γ-specific** |

Where Q+ structure adds measurable difference: ballistic spread (P1), MSD enhancement and sector oscillation under Γ (P2), spectral statistics (P4), equilibrium behaviour (P5). Where it does not: prime specificity (P3) and Γ-specific entropy gain. (Participation ratio does differ: time-averaged PR 47.7 vs 33.1 — an earlier draft mislabelled PR-of-the-mean as time-averaged PR; corrected.)

---

## 7. Layers, records, and the boundary event

Radii 7–8 adopted as **Option A** (WS2): radius 7 = append-only history/version ring (snapshots immutable under later change and reopening); radius 8 = layer-transition ring recording completion. Layer boundary is **C-within-D**: a state's consequence resolves by convergence (|R| ≤ tol under §3 dynamics, Variant C with metric |·| on ℝ and tolerance stated per run), and the layer completes by coverage (Variant D: all 72 states recorded, resolved or pending). The transition 0_L fires only at 72/72 coverage — never at 71/72 (executed) — snapshots history to radius 7, and carries pending states forward under their original criteria. The blue-cycle closure at 36 (§1.3) is the register-level reset that makes a layer eligible for its transition audit; it does not by itself complete a layer.

---

## 8. Assumptions and limitations (honest list)

**Model assumptions adopted where the original was undefined** (each stated in place above): σ recorded per evaluation; Φ affine with canonical α=1, β=0; g slots = evidence weights; F uncoupled with recorded root sign; t discrete; typed-zero split; E_A/E_B scales [0,10]×[0,1]; (3),(6),(9) labels; slash = separator; K variants named per use; N_c completion (⊙=0, ψ_c=1/√3, Λ=10, ellipses 0); diagram σ = σ_±; D correspondence; 36⁰ cycle closure; letter map λ = dr(position); inner-red and centre readings; 27-node motif as Z₂₇ classes; saturating 3,6,9,9,9 rule; T=6936 grand cycle; periodic boundary; radii 7–8 Option A; C-within-D boundary; θ_max=0.5, φ=π/3, η=0.25 canonical parameters; 4.15 replaced by exact constants; Photo 51 dropped; chaos identity replaced by P4.

**What remains genuinely Russell's to supply** (not fillable by construction): the 2017 source document; the section 28 test list; the 40 MAT decisions; the original 2.34-bit distribution; the intended N-matrix entries if they differ from the stated completion; confirmation or correction of any assumption above. Any of these, supplied, supersedes the corresponding assumption by version, not by silent edit.

**Limitations.** (1) This is a mathematical model, simulated classically; nothing here has run on quantum hardware and nothing here is evidence about physical reality. (2) The 72-state torus saturates within ~10 steps; asymptotic exponents come from the diagnostic lattice, not the torus. (3) Prime coupling shows no prime-specific effect (P3); Γ's entropy effect is generic (P2). (4) Layers are residue-identical (§1.2); layer novelty lives in records/statuses only. (5) The walk's parameters (coin, shift, θ, φ, η, initial state) are model choices; different choices give measurably different numbers (Grover coin localises more strongly, WS3), and the spec's predictions are tied to the canonical set. (6) No claim is made that this model is the original Q+ specification.

---

## 9. Reproduction

```
python3 -m unittest test_model -v     # 58 tests
python3 experiments.py                # theorems + predictions -> results.json
```

Regression: WS1 verification 55/55, WS2 geometry 31/31, WS3 quantum walk 18/18, WS4 candidate engine 29/29 — all still pass; the model supersedes WS1–WS4 candidates only where §8 lists an adopted assumption, with the reason stated in place.
