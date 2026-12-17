# Qplus-Quantum-Walk-Results-v1 — Findings

Workstream 3 of the Q+ gap-filling plan. Candidate implementation and analysis by Shannon Gill, for Russell White's adjudication. The original specification is preserved unchanged; nothing here is presented as the original meaning, and nothing here is a physical quantum system. This is a classical numerical simulation of a candidate quantum model, built to the research programme set out in the Aegis reply (Q21–23): NumPy reference implementation, unitarity and probability-conservation tests, comparison against a classical random walk, Qiskit Aer cross-check, reproducible parameters and results.

All headline numbers are in `results.json`; run outputs are saved alongside the code. 18 unit tests pass (`test-output.txt`).

## 1. Setup

**Hilbert space.** ℋ = ℂ⁷² ⊗ ℂ³, dimension 216, as proposed in the Aegis reply (Q21).

**Geometry.** The 72 states on the ring-major grid verified in Workstream 2: state *s* at radius *r* = ⌊(s−1)/12⌋+1 (1–6) and partition *p* = ((s−1) mod 12)+1 (1–12), partition 1 at east, partitions increasing clockwise. Basis index = position×3 + coin.

**Coins.** Fourier coin C₃ = (1/√3)[[1,1,1],[1,ω,ω²],[1,ω²,ω]], ω = e^{2πi/3} (phases 0, 2π/3, 4π/3), the candidate proposed in the Aegis reply (Q22). Grover coin G = (2/3)J − I run as a variant, as Q22 suggests comparing candidate coins experimentally.

**Conditional shift S (candidate rule, stated explicitly).**

- coin 0: advance one partition clockwise, same radius;
- coin 1: move one radius outward;
- coin 2: advance one partition anticlockwise.

**Boundary rule: periodic (wraparound) in both coordinates.** The partition direction is a ring by construction, so wraparound there is geometric. For the radius, wraparound is forced by unitarity for this coin set: S must be a permutation of the 216 basis states; coins 0 and 2 already map bijectively onto their own sectors, so coin 1 must map bijectively onto the coin-1 sector, and the only outward radial map with that property is the cyclic shift. A reflecting map (r → r+1, with 5 → 4) collides at r = 4 and leaves r = 0 unhit, so it is not a permutation and cannot appear in a unitary shift that preserves the coin index. A reflecting boundary remains available through a different construction (for example Workstream 2's Option C boundary-condition ring, or a shift that changes coin state at the boundary); which boundary the architecture intends is listed for adjudication in §8.

S preserves the coin index and is a permutation matrix, hence unitary: proved by construction and verified numerically (§2).

**Evolution.** U = S(I₇₂ ⊗ C); one step applies the coin at every position, then the shift. 100 steps per run.

**Initial states.** Position localised at state 31 (radius 3, partition 7). Two coin preparations: symmetric (1,1,1)/√3 (primary run) and localised |0⟩ (variant). Note C₃ maps (1,1,1)/√3 to |0⟩, so the symmetric run's first step is a single clockwise move; the two runs differ from step 2 onward.

**Classical comparison.** Random walk on the same 72-state torus with probability 1/3 to each of the three moves above (same boundary rule). Its transition matrix is row-stochastic (verified exactly).

**Spread measure.** Mean squared graph distance from the start state (MSD), graph distance on the 12×6 torus with partition ±1 / radius ±1 adjacency (maximum distance 9). The uniform distribution has MSD 24.3333, used as the saturation reference. Exponents are fitted on log–log axes over stated windows, with sensitivity across windows reported (§3).

**Seed.** 20261217 (governs only the random test vectors in the unitarity spot-checks; the evolution itself is deterministic).

## 2. Verification: unitarity and probability conservation

| Check | Fourier coin | Grover coin |
|---|---|---|
| ‖C†C − I‖_F | 3.964×10⁻¹⁶ | 1.360×10⁻¹⁶ |
| ‖U†U − I‖_F | 3.520×10⁻¹⁵ | 1.154×10⁻¹⁵ |
| Worst norm deviation, 20 random unit vectors | 4.441×10⁻¹⁶ | 4.441×10⁻¹⁶ |
| Max probability-conservation error, 100 steps | 2.287×10⁻¹⁴ (symmetric), 2.309×10⁻¹⁴ (localised coin) | 1.310×10⁻¹⁴ |

The shift is a permutation of the 216 basis states (asserted). Dense-matrix evolution and step-by-step application agree exactly (difference 0.0 over 10 steps). The candidate is therefore a valid closed-system quantum evolution on the Workstream 2 geometry: U is unitary and probability is conserved at every step to numerical precision.

**Independent cross-checks (both pass):**

- **Qiskit Aer** (Qiskit 2.6.3, Aer 0.18.4, statevector simulation; U embedded in 8 qubits by direct sum with the identity on the 40 unused basis states): max statevector difference vs the NumPy reference 6.2×10⁻¹⁷ at 10 steps and 2.4×10⁻¹⁶ at 100 steps; max distribution difference 2.8×10⁻¹⁷ and 5.6×10⁻¹⁷; leakage into the unused subspace exactly 0.
- **Pure-Python reimplementation** (standard library only, coin built from `cmath`, geometry and shift recomputed from the definitions; NumPy used only to load the reference distributions): max distribution difference 1.4×10⁻¹⁷ at steps 10, 50 and 100; coin unitarity and the permutation property independently re-verified.

Three independent implementations agree. What this establishes is that the candidate mathematics is implemented correctly; it does not establish anything about physical quantum hardware, on which nothing here has run (Aegis Q21–23 draw the same distinction).

## 3. Quantum vs classical spread on the 72-state torus

The torus is small (maximum graph distance 9), so boundary saturation begins within a few steps and any single fit window can mislead. The full step-by-step MSD table is in `spread-analysis.json`; the salient features:

- At t = 1 both walks have MSD 1. The classical MSD is initially ahead (t = 2–4: ratio quantum/classical 0.84–0.95), then the quantum MSD overtakes (ratio 1.08 at t = 5), peaks at ratio 1.62 (t = 12), and the quantum MSD overshoots the uniform value (30.39 at t = 12 against uniform 24.33) before oscillating downward — the ballistic front piling up on the far side of the torus, then interfering. The classical MSD approaches the uniform value and stays there (plateau over t = 80–100: 24.328 against uniform 24.3333).
- Window fits (log MSD vs log t):

| Window | Quantum (Fourier, symmetric) | Classical |
|---|---|---|
| t = 1..5 | 1.502 ± 0.057 | 1.477 ± 0.044 |
| t = 2..8 | 1.611 ± 0.037 | 1.232 ± 0.048 |
| t = 2..10 | 1.548 ± 0.043 | 1.124 ± 0.064 |
| t = 1..10 | 1.517 ± 0.030 | 1.271 ± 0.064 |
| t = 2..15 | 1.233 ± 0.100 | 0.862 ± 0.082 |

The t = 1..5 window shows no separation: at very short times both MSDs are dominated by graph-distance geometry (MSD = 1 at t = 1 for both, probability reaching distance-2 states contributing 4× its mass). Separation is clear from t = 2..8 onward, and both exponents bend down in longer windows as saturation sets in — the quantum exponent because the front has wrapped the torus, the classical because it is converging to uniform. Neither walk shows a clean asymptotic t²-vs-t separation *on this torus*; the torus is too small for asymptotics. The diagnostic in §4 separates the walk's intrinsic behaviour from the boundary effect.

- **Time-averaged distributions.** The quantum time-averaged distribution (t = 1..100) has MSD 22.00, participation ratio 61.5 and return probability 0.0343, against the classical stationary (uniform) values 24.33, 72 and 0.0139. The quantum walk does not converge to uniform: interference structure persists in the time average. The classical walk converges to uniform, as a mixing Markov chain on a connected graph must.
- **Return probability and participation ratio.** Return probability is exactly 0 at odd steps for every run: the 12×6 torus is bipartite, so return to the start state requires an even number of steps. At t = 100: quantum return probability 0.0404 (Fourier, symmetric) against classical 0.0278 (= 2/72, uniform over the 36-state parity class); participation ratio 20.9 against classical 36.0 (uniform over the parity class). The Grover coin localises more strongly (participation ratio 13.4 at t = 100; return probability 0.1043 at t = 20). The localised-coin Fourier run tracks the symmetric run closely (plateau MSD 22.01 against 22.21).

## 4. Larger-lattice diagnostic: intrinsic spread behaviour

To separate "the walk is not ballistic" from "the 72-state boundary hides the ballistic regime", the same coin and shift rules were run on a 48×24 torus (1,152 positions), where the wavefront does not reach the boundary during the fit window (max wrap-boundary probability mass in the window: 7.4×10⁻³⁸ quantum, 1.9×10⁻⁶ classical). This diagnostic characterises the walk rules; the Q+ geometry remains the 72-state torus.

Graph-distance MSD exponents (t = 2..20): quantum 1.881 ± 0.020, classical 1.520 ± 0.009. The classical figure is inflated by drift: the shift structure is asymmetric (outward-only radial moves), so the classical walk's mean radius drifts at t/3 and squared graph distance picks up a drift (t²) component. The drift-free measure is the variance of signed coordinate displacements:

| Window | Quantum partition variance | Classical partition variance | Quantum radius variance | Classical radius variance |
|---|---|---|---|---|
| t = 2..10 | 1.791 ± 0.043 | 1.000 ± 0.000 | 1.759 ± 0.054 | 1.000 ± 0.000 |
| t = 2..12 | 1.825 ± 0.036 | 1.000 ± 0.000 | 1.799 ± 0.045 | 1.000 ± 0.000 |
| t = 3..12 | 1.885 ± 0.039 | 1.000 ± 0.000 | 1.870 ± 0.051 | 1.000 ± 0.000 |

The classical variances are exactly diffusive (partition variance = (2/3)t exactly, verified at every step; exponent 1.000 with zero fit error). The quantum variances grow with exponents 1.8–1.9 over these windows — ballistic spread (exponent 2 asymptotically; finite-window fits of coined walks approach 2 from below as the asymptotic regime establishes). The quantum walk also drifts under interference (mean displacement at t = 12: partition +3.28, radius +2.91, against classical 0 and +4.00), but drift does not affect the variance comparison.

**Finding:** the candidate walk exhibits quantum spread behaviour distinct from the classical walk — ballistic variance growth against exact diffusion — on the diagnostic lattice, and the same distinction is present in compressed form on the 72-state torus (MSD ratio peak 1.62, overshoot beyond uniform, non-uniform time-averaged distribution, higher return probability, lower participation ratio). The 72-state torus alone cannot exhibit clean asymptotic exponents; that is a property of its size, recorded as such.

## 5. Entropy

Shannon entropy H(P) = −Σ pᵢ log₂ pᵢ of the position distributions:

| Step | Quantum (Fourier, symmetric) | Classical |
|---|---|---|
| 0 | 0.0000 | 0.0000 |
| 1 | 0.0000 | 1.5850 |
| 2 | 1.5850 | 2.5033 |
| 3 | 2.5033 | 3.1238 |
| 5 | 3.4320 | 3.9334 |
| 10 | 4.6370 | 4.7998 |
| 20 | 4.8149 | 5.1256 |
| 50 | 4.9233 | 5.1698 |
| 100 | 4.7578 | 5.1699 |

Reference values: uniform over 72 states, H = log₂ 72 = 6.169925 bits (the Aegis Q43 maximum). The classical entropy plateaus at 5.1699 = log₂ 36: at even steps the classical distribution is uniform over the 36-state parity class. The quantum entropy oscillates below the classical (interference keeps the distribution structured); the quantum time-averaged distribution has H = 6.0685 bits, near but below the uniform maximum. (Quantum H = 0 at t = 1 reflects C₃ mapping the symmetric coin to |0⟩, so the first step is a single move.)

**The 2.34-bit figure (Aegis Q43).** H ≤ log₂ n for n outcomes, and log₂ 5 = 2.321928 < 2.34, so at least six outcomes are required; log₂ 6 = 2.584963 ≥ 2.34, so six suffice. Two structurally different distributions over the 72 states attain H = 2.340000 bits exactly:

- six outcomes: p = (0.355848, 0.225453, 0.161038, 0.115947, 0.077298, 0.064415), zero elsewhere;
- geometric over all 72 states: p_k ∝ q^k with q = 0.580719 (largest probabilities 0.4193, 0.2435, 0.1414, 0.0821, …).

The value 2.34 therefore does not identify a distribution. The original probabilities remain unrecovered (Class C): settling the figure requires the original calculation or its inputs from Russell. Nothing in the walk's own entropies singles out 2.34 (the quantum walk passes through that neighbourhood between steps 2 and 3, as any spreading distribution must pass through every intermediate entropy).

## 6. Claim assessment: "Chaos Theory = Quantum Mechanics"

**What quantum chaos means in established physics.** Quantum chaos (Berry's "quantum chaology") is the study of signatures of classical chaos in quantum systems whose classical counterparts are chaotic: Wigner–Dyson level repulsion in energy spectra (against Poisson statistics for integrable systems), Gutzwiller's trace formula connecting quantum spectra to classical periodic orbits, quantum ergodicity and eigenfunction scarring. The connection runs through the correspondence principle: classical mechanics is recovered as ħ → 0 (action ≫ ħ), and quantum chaos asks which chaos signatures survive that limit. It is not chaos inside quantum mechanics in the classical sense.

**Why the identity as stated does not hold.** Classical chaos is exponential divergence of nearby trajectories (positive Lyapunov exponent). Closed-system quantum evolution is linear and unitary, so inner products are preserved exactly: ⟨ψ(t)|φ(t)⟩ = ⟨ψ(0)|φ(0)⟩. Two states that start close remain exactly as close in Hilbert-space distance for all time; there is no Lyapunov divergence to equate with classical chaos. The established relationship is therefore almost the reverse of an identity: quantum mechanics forbids literal classical chaos, and quantum chaos is the discipline of reconciling that fact with the correspondence principle (decoherence, Ehrenfest-time limits, spectral statistics).

**Testable candidate statement for Q+.** The identity can be replaced by a claim this workstream's machinery can actually test: *the eigenphase statistics of the Q+ evolution unitary U follow circular-unitary-ensemble (Wigner–Dyson) spacing statistics rather than Poisson statistics.* U is a fixed 216×216 unitary; its 216 eigenphases and their nearest-neighbour spacing distribution are computable exactly, and the two candidate statistics make different, checkable predictions. Two cautions are part of the candidate: a single finite unitary gives suggestive, not decisive, statistics; and the test characterises the candidate walk, not nature. A second, already-answered candidate is the spread test of §3–4: ballistic variance growth against classical diffusion, which the candidate walk passes. Either candidate, stated in advance with its failure condition, converts the title from an identity assertion into a testable claim. The alternative is to withdraw the identity and state the standard quantum-chaos relationship.

## 7. Claim assessment: light cones and Photo 51

**What is sound.** The panel's two triangles meeting at a centre point (Present, with Past below and Future above) are a recognisable two-dimensional sketch of a light cone: in special relativity the light cone of an event is the null surface s² = c²t² − x² − y² − z² = 0, bounding its causal future and past, with the spacelike "elsewhere" outside. As a schematic of causal structure the sketch is fair (a complete treatment would draw the elsewhere region and note the cone is a 3-D sphere expanding in time).

**What is not established.** Photo 51 is Rosalind Franklin and Raymond Gosling's May 1952 X-ray diffraction image of B-form DNA: its cross-shaped pattern of reflections revealed the helical geometry (pitch ≈ 34 Å, base-pair rise ≈ 3.4 Å). The X in Photo 51 arises from diffraction by a helical lattice (Bessel-function layer lines); the X in a light-cone diagram arises from the two null directions ct = ±x. The two share a visual motif and no equation, mechanism or scale.

**What a defined mapping would require.** (i) The quantity on each side (for example: diffraction layer-line spacing ↔ a stated cone quantity); (ii) units on both sides and the conversion between them (ångströms against spacetime interval); (iii) the encoding rule (which feature of the diffraction pattern maps to which feature of the cone, by what formula); (iv) one numerical consequence that could fail (a predicted spacing, angle or interval, stated in advance). Until those exist, the connection is undefined. The alternatives are exactly two: supply the mapping (Class C — only Russell can state what was intended), or remove Photo 51 from the scientific claim set and retain the cone sketch as a schematic of causal structure only. "(Search)" as a caption does not specify a procedure, dataset or criterion, and is recorded as undefined with it.

## 8. What is established, what is not, and questions for adjudication

**Established by this workstream:**

- A candidate coined quantum walk on ℋ = ℂ⁷² ⊗ ℂ³ over the Workstream 2 geometry, with the Aegis-proposed Fourier coin, is a valid closed-system quantum evolution: shift a permutation, U unitary (‖U†U − I‖_F ≈ 10⁻¹⁵), probability conserved to ≈ 10⁻¹⁴ over 100 steps.
- Three independent implementations (NumPy reference, Qiskit Aer statevector, pure-Python reimplementation) agree to ≈ 10⁻¹⁶.
- The candidate walk spreads ballistically where the classical walk diffuses: coordinate-variance exponents 1.8–1.9 against exactly 1.000 on the diagnostic lattice; on the 72-state torus, MSD ratio peaking at 1.62, overshoot beyond the uniform MSD, a non-uniform time-averaged distribution (participation ratio 61.5 against 72), and return probability roughly 1.5× the classical value at t = 100.
- Entropies are computed and tabulated; the 2.34-bit figure requires at least six outcomes and does not identify a distribution (two explicit examples given).
- In Aegis Q39's terms, the quantum-information and information-theory connections are now demonstrated in the required form: a stated mapping (walk on the 72-state geometry; entropy of its distributions), a hypothesis (ballistic spread; unitary validity), an experimental protocol (this simulation suite), and validation evidence (cross-checks and hashes).

**Not established:**

- No validation of the Omnium hypothesis. Passing these tests validates a candidate mathematical implementation, exactly as the Aegis reply (Q23) states; it does not validate the original equation, the diagram's claims, or any physical claim.
- No quantum hardware execution: everything here is classical simulation (Aegis Q21's "quantum simulator" category).
- The coin, shift rule, boundary rule and initial-state conventions are Shannon's candidates. Whether they represent Q+ is Russell's adjudication, not a result of this workstream.
- Asymptotic spread exponents are inferred from the diagnostic lattice, not measured on the 72-state torus, whose size (maximum graph distance 9) saturates within ~10 steps.
- The original 2.34-bit probabilities remain unrecovered.

**Questions reserved for Russell's adjudication:**

1. Coin: adopt the Fourier coin C₃ (phases 0, 2π/3, 4π/3) as the candidate, the Grover coin, or another? The two differ measurably (Grover localises more strongly).
2. Shift rule: confirm coin 0 = clockwise, coin 1 = outward, coin 2 = anticlockwise, or state the intended moves.
3. Boundary: adopt periodic boundaries (forced for coin-preserving shifts, §1), Workstream 2's Option C boundary ring, or a coin-changing reflecting shift? This interacts with Workstream 2's radii 7–8 question: should the walk ever occupy the reserved cells?
4. Title claim: adopt the eigenphase-statistics candidate (§6) as the testable replacement, restate the claim in standard quantum-chaos terms, or withdraw the identity?
5. Light cones / Photo 51: supply the mapping (quantity, units, formula, one falsifiable consequence), or remove Photo 51 from the claim set?
6. Entropy: supply the original 2.34-bit distribution or calculation?
7. Initial-state convention for future runs (localised state and coin preparation), if a canonical preparation is wanted.

## Reproduction

Environment: Python 3.12.3; NumPy 1.26.4 (reference implementation); deliverable venv with Qiskit 2.6.3, Qiskit Aer 0.18.4, NumPy 2.5.5 (cross-check). Seed 20261217.

- `python3 quantum_walk.py` — reference run; writes `results.json` (before merge) and `distributions.npz`.
- `python3 -m unittest test_quantum_walk -v` — 18 tests.
- `python3 spread_analysis.py` — MSD table, window fits, time-averaged comparison, large-lattice diagnostic; writes `spread-analysis.json`.
- `python3 entropy.py` — entropy table and the 2.34-bit analysis; writes `entropy-results.json`.
- `python3 pure_python_check.py` — independent pure-Python cross-check.
- `./venv/bin/python qiskit_crosscheck.py` — Qiskit Aer cross-check.

`results.json` consolidates all machine-readable results (parameters, seed, unitarity errors, exponents, return probabilities, participation ratios, entropies, cross-check outcomes). `SHA256SUMS.txt` hashes every deliverable file except the venv (the execution environment, recorded by version above) and itself.
