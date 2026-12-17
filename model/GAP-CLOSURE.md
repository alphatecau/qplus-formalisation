# Q+ Working Model — Gap Closure Record

Every gap from the diagram assessment (24 claims), WS1's 14 adjudication items, WS2's 8 questions and WS3's 7 questions, closed by adopted definition + executed proof. "Adopted" = the model's definition (MODEL ASSUMPTION in MODEL-SPEC.md), not a claim about the original. Proof locations: `qplus_model.py` (QM), `experiments.py` (EX), `test_model.py` (TM).

| # | Gap | Adopted definition | Proof |
|---|---|---|---|
| 1 | A ± B = C² operators undefined | Residual R = A + σB − C², σ∈{−1,+1} recorded; equilibrium [R=0_num]; C relaxes to √(A+σB) at rate η | EX T3 (ratio 0.7500 exact; floor −3 exact); TM EquationTests |
| 2 | Φ (≡) undefined | Φ(C)=αC+β, α≠0, canonical α=1,β=0; invertible | TM test_phi_invertible |
| 3 | X and g slots undefined | X=(Φ(C),status); g = weighted evidence mean; consistency Φ(C)=g | TM test_weighted_g, test_evaluate_statuses |
| 4 | F, t undefined | F via relaxation dynamics, partial (0_U when A+σB<0); t discrete steps | EX T3; TM test_relaxation_* |
| 5 | "0" five meanings conflated | Typed zeros 0_num, [R=0_num], 0_U, 0_O, 0_L | Spec §3.1, §7; TM LayerTests |
| 6 | Matrix K undefined | K_adj / K_tr / K_rel / U_K distinct, named per use | TM KMatrixTests |
| 7 | ψ, ⊙, σ, ∞ in matrix | ψ_c=1/√3 (origin amplitude); ⊙=0 origin entry; σ=σ_±; ∞→Λ=10 finite cutoff (no finite limit exists) | Spec §3.4; TM test_diagram_decode |
| 8 | N matrix incomplete | N_c completion: φ,π exact positions, ellipses 0 (stated) | TM test_diagram_decode (D(S)=7.539345) |
| 9 | det M / magic claim | det M = 0 identically (row1 = 3·row3); not magic | EX diagram check; TM test_diagram_matrix_det_zero |
| 10 | 36⁰ "pattern break" | Cycle closure: s(n)=(n−26) mod 10; 0 = completion/reset event | TM test_blue_register_and_36_closure |
| 11 | Ring chart rules / radii 7–8 | Ring-major proven; radii 7–8 = history + transition rings (Option A); periodic boundary forced by unitarity | WS2 31 checks; TM LayerTests, GeometryTests |
| 12 | Time 6936 | T = 72·96+24 = 6936 steps, grand-cycle period (adopted; non-uniqueness recorded) | TM test_grand_cycle |
| 13 | 3,6,9,9,9 rule | Saturating a_n=3·min(n,3); used as coupling ramp κ∈{1/3,2/3,1} | TM test_sequences |
| 14 | 3-6-9 sector unreachable by doubling | Γ = index shift +2 (dr +2 mod 9); U_Γ(θ)=exp(iθH_Γ); ⟨D,Γ⟩ two 36-orbits meeting both sectors | EX T2 (24/48 map into S₃₆₉; orbits verified) |
| 15 | Triangle/square letter values conflict | One map λ=dr(position); A(3) etc. are system values f(p)=3p — distinct quantities; conflation corrected | TM test_letter_value_map |
| 16 | Inner red repeats a³/b⁶/c | Residue-class representatives at spokes; repeats ≠ states | Spec §1.3 |
| 17 | Centre Z/Y duplication | Blue-register entries (Y=25,Z=26), not states; no double-count | Spec §1.3; TM blue register |
| 18 | "Primes" legend, no rule | Prime states = 20 primes ≤72; prime phase U_P(π/3) inside walk | EX P3 (effect real vs no-phase, NOT prime-specific vs shuffled null — honest negative) |
| 19 | 3.14 / 4.15 | π exact (3.14 = truncation); 4.15 replaced by exact constants (mean distance 4.5, RMS 4.932883) | EX diagram; TM test_mean_and_rms_distance |
| 20 | Photo 51 / entropy / arrow | Photo 51 dropped (analogy only); entropy = walk von Neumann/Shannon; arrow = dephasing entropy production (monotone), closed model not monotone | EX T5 (44 decreasing steps; dephased 0.119→7.526 monotone) |
| 21 | "Chaos = QM" identity | Replaced by spectral prediction: eigenphase ⟨r⟩=0.618 ≈ CUE, not Poisson; distance preservation proved (no Lyapunov divergence) | EX P4, T1 |
| 22 | Light cone panel | Discrete light cone: bare walk speed 1 (0 violations); full model speed-2 up to coupling tails ≤6.9×10⁻³ | EX T4 |
| 23 | 27 nodes / 729 / 999² | 27 = Z₂₇ residue classes (partition the 72 states; 9 sector classes); 729=27² counting identity; 999² replaced by exact entropy maxima log₂72, log₂216 | TM MotifTests |
| 24 | Coin / shift / boundary (WS3 Q1–3) | Fourier coin canonical (Grover variant retained); shift as WS3; periodic boundary (forced) | EX T1; WS3 18 tests |
| 25 | Initial state (WS3 Q7) | State 31, symmetric coin (canonical preparation) | Spec §2.4 |
| 26 | 2.34-bit entropy (WS3 Q6) | Not identifiable (≥6 outcomes; two explicit distributions in WS3); original distribution remains Russell's to supply | WS3 §5; Spec §8 |
| 27 | Layer boundary D vs C (WS2 Q8) | C-within-D: convergence resolves states, coverage completes layers; 0_L only at 72/72 | TM LayerTests |
| 28 | 39 functions / 8 engines (WS4) | Historical register remains UNRECOVERED (not fillable by construction); model engine implements the defined operator set in QM | Spec §8 |
| 29 | evaluate_original() | Remains unwritten by design; model is evaluate() — Shannon's working model, originals preserved | Spec status line |

## WS1 adjudication items 1–14 → closure

1 σ policy → recorded per evaluation (canonical runs state σ). 2 Φ → Φ1 affine, α=1,β=0 canonical. 3 Φ/g → consistency condition. 4 g slots → evidence weights. 5 F → relaxation form, root sign via C sign recorded in state. 6 t → discrete. 7 Typed zeros → five-way split adopted. 8 E_A/E_B → [0,10]×[0,1] adopted. 9 (3)(6)(9) → labels. 10 Slash → separator. 11 K → variant named per use. 12 N_c → completion adopted (§3.4). 13 σ → σ_±. 14 Correspondence → D.

## Remaining genuinely Russell's

2017 source; section 28 test list; 40 MAT decisions; original 2.34-bit distribution; any N-matrix entries differing from the stated completion; correction of any assumption above. Each supersedes by version when supplied.
