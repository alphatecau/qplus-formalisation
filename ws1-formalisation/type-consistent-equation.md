# Q+ Candidate Formalisation v1 — Type-Consistent Equation

**Author:** Shannon Gill
**Date:** 17 December 2026
**Status:** Candidate rewrite for Russell White's adjudication. The original notation is preserved in §1 for reference; the rewrite in §2 is Shannon's candidate and is not presented as the original specification.
**Companion files:** `symbol-register.md`, `candidate-definitions.md`, `verification.py`. Every numerical evaluation below is executed by `verification.py`.

## 1. The original notation and where its types break

Original equation, preserved:

> Q+ = ¹A(3) ± ²B(6) = ³C(9)² ≡ ³X (²Z/¹Y) = 0

Diagram equation, preserved:

> a ± b = c² ≡ (3 6 9 / y z x / 1 2 3) + (φ … π / ⊙ / ψ … ∞) = 0 |σ|

Type breaks in the original notation, each repaired in §2 or §3:

1. **± is two operations in one symbol.** An evaluation cannot proceed until one sign is chosen. Repair: explicit σ_± ∈ {−1, +1} (§2, line 3).
2. **The equality chain forces C = 0.** "… = ³C(9)² ≡ … = 0" read literally gives C² = 0, hence C = 0. Repair: the chain is replaced by the residual condition R = 0_num, which permits non-zero C (§2, line 5).
3. **≡ joins unlike types.** In the original it joins a consequence to a conclusion construction without a stated mapping; in the diagram it joins a scalar (c²) to a matrix sum. Repair: ≡ is given two defined meanings, one per equation, each type-correct: Φ: 𝒞 → 𝒳 in §2, and the decoding D: ℝ³ˣ³ → ℝ in §3. The two are recorded as distinct so they are not conflated.
4. **Z/Y overloads the slash.** Division and directional input separation are different operations. Repair: Z and Y enter g as two inputs; no division occurs (§2, line 7).
5. **Matrix addition over non-field entries.** ∞, ψ as a wavefunction, and ⊙ are not real numbers, and the second matrix's size and several entries are unspecified, so the addition is undefined as drawn. Repair: the candidate completion N_c ∈ ℝ³ˣ³ with every entry named (§3).
6. **Scalar = matrix = scalar.** c², the matrix sum and 0|σ| cannot stand in one equality chain. Repair: the matrix side is decoded to a scalar by D before any equality with c² is asserted (§3).
7. **"0" names five concepts.** Numerical zero, equilibrium, unresolved information, origin state and layer boundary are different types. Repair: typed zeros 0_num, [R = 0_num], 0_U, 0_O, 0_L (`candidate-definitions.md` §5.3).

## 2. Type-consistent rewrite of the original equation

### 2.1 The rewrite

Types used: ℝ (real scalar), ℕ₀ (step index), W = ℝ≥0 (weight), Status = {Recorded, Carried, 0_U}, Record (structured evidence record). All scalars are dimensionless in v1, satisfying [A] = [B] = [C]².

```
(1)  A_rec = E_A(agenda record)        : Record
     A     = proj(A_rec)               : ℝ
(2)  B_rec = E_B(behaviour record)     : Record
     B     = proj(B_rec)               : ℝ
(3)  σ_±                               : {−1, +1}     (recorded input)
(4)  C     = F(A, B, Z, Y, t)          : ℝ   (partial; undefined when A + σ_±·B < 0)
(5)  R     = A + σ_±·B − C²            : ℝ
     equilibrium condition:  R = 0_num : Boolean
(6)  X_num = Φ(C) = α·C + β           : ℝ   (α ≠ 0)
(7)  G     = g(Z, w_Z, Y, w_Y)
           = (w_Z·Z + w_Y·Y)/(w_Z + w_Y) : ℝ  (undefined when w_Z + w_Y = 0)
(8)  consistency condition:  X_num = G : Boolean
(9)  X     = (X_num, status)           : ℝ × Status
```

Sequence positions from the original superscripts attach as labels, not as arithmetic: A carries position p = 1 (system value f = 3), B position 2 (f = 6), C position 3 (f = 9), X position 3, Z position 2, Y position 1, under p(n) = 1 + ((n−1) mod 3), f(n) = 3·p(n).

The status in line 9 is determined as follows: if F is undefined at line 4 or g is undefined at line 7, status = 0_U and X_num does not exist (X is then the status alone, recorded as such); otherwise status = Recorded when the equilibrium condition holds, and Recorded with the residual value attached, or Carried under the layer rules, when it does not. The residual value is never discarded.

### 2.2 Type of each sub-expression

| Sub-expression | Type | Why |
|---|---|---|
| agenda record, behaviour record | Record | Input evidence, retained in full (`candidate-definitions.md` §6). |
| E_A(·), E_B(·) | Record | Encodings produce structured records. |
| proj(·) | ℝ | Scalar projection priority × confidence (resp. intensity × reliability). |
| A, B | ℝ | Projections of the records. |
| σ_± | {−1, +1} ⊂ ℝ | Recorded sign selector. |
| σ_±·B | ℝ | Product of two reals. |
| A + σ_±·B | ℝ | Sum of two reals; units match by [A] = [B]. |
| C = F(A, B, Z, Y, t) | ℝ (when defined) | F: ℝ × ℝ × ℝ × ℝ × ℕ₀ → ℝ, partial. |
| C² | ℝ | Square of a real; [C²] = [A] by the dimensional constraint. |
| R = A + σ_±·B − C² | ℝ | Sum/difference of three reals with common units. |
| R = 0_num | Boolean | Equality between two reals, asserted or not. |
| Φ(C) = α·C + β | ℝ | Affine map ℝ → ℝ, α ≠ 0. |
| w_Z·Z, w_Y·Y | ℝ | Products of reals. |
| w_Z + w_Y | ℝ>0 (when defined) | Sum of non-negative weights, guarded against zero. |
| g(Z, w_Z, Y, w_Y) | ℝ (when defined) | Quotient of two reals with non-zero denominator. |
| X_num = G | Boolean | Equality between two reals. |
| X = (X_num, status) | ℝ × Status | Pair of a real and a status value. |
| p(n), f(n) | {1, 2, 3}, {3, 6, 9} | Sequence position and system value; labels, not operands. |

Every equality in the rewrite joins two objects of the same type: ℝ with ℝ (lines 5 and 8, as Boolean conditions), and no equality joins a scalar to a matrix, a number to a status, or a name to a value. The original's first "=" after Q+ is treated as presentation of the equation under its name, not as an equality, and does not appear in the rewrite.

### 2.3 Full-chain worked evaluation

Inputs: Agenda record (priority 6, confidence 0.5) → A = 3. Behaviour record (intensity 8, reliability 0.75) → B = 6. σ_± = +1, s₀ = +1, t = 0. Z = 10, Y = 4, w_Z = w_Y = 1. Φ parameters α = 2, β = 1.

```
(1)  A = 6 × 0.5 = 3
(2)  B = 8 × 0.75 = 6
(4)  A + σ_±·B = 3 + 6 = 9 ≥ 0  →  C = +√9 = 3
(5)  R = 3 + 6 − 9 = 0_num        →  equilibrium condition holds
(6)  X_num = 2·3 + 1 = 7
(7)  G = (1·10 + 1·4)/(1 + 1) = 7
(8)  X_num = G  →  7 = 7          →  consistency condition holds
(9)  X = (7, Recorded)
```

Both conditions hold, with a non-zero consequence C = 3. Under the literal original reading, the same C = 3 would give C² = 9 ≠ 0 and fail. The rewrite therefore evaluates cases the literal reading excludes, which is the practical difference adjudication is asked to judge.

**Failure-mode evaluations** (each produces a stated outcome, not a silent default):

- σ_± = −1 with A = 3, B = 6: A − B = −3 < 0, F undefined, X recorded as 0_U with the reason "F outside domain".
- w_Z = w_Y = 0: g undefined, X recorded as 0_U with the reason "zero total weight".
- C supplied externally as C = 2 with A = 3, B = 6, σ_± = +1: R = 5, equilibrium condition false, X = (5, Recorded with residual 5) via Φ(2) = 5, and the consistency condition is then checked against G separately.

## 3. Type-consistent rewrite of the diagram equation

### 3.1 The rewrite

```
(1)  a := A,  b := B,  c := C                 : ℝ   (identifications, candidate)
(2)  σ_±                                     : {−1, +1}
(3)  M = [[3, 6, 9], [y, z, x], [1, 2, 3]]   : ℝ³ˣ³  (x, y, z ∈ ℝ parameters)
(4)  N_c = [[φ, n₁₂, π], [n₂₁, 0, n₂₃],
            [ψ_c, n₃₂, Λ]]                    : ℝ³ˣ³  (all entries real, named)
(5)  S = M + N_c                             : ℝ³ˣ³
(6)  D(S) = tr(S)/3                          : ℝ
(7)  equilibrium condition:  D(S) − c² = 0_num : Boolean
(8)  scalar side:  a + σ_±·b = c²            : Boolean (equality in ℝ)
```

The diagram's ≡ is rendered by line 7: the matrix side corresponds to the scalar c² through the decoding D, and the correspondence is asserted as an equilibrium condition D(S) − c² = 0_num. The diagram's "= 0 |σ|" is rendered by the right-hand side 0_num, with σ identified as σ_± so that 0_num × |σ_±| = 0_num × 1 = 0_num.

### 3.2 Type of each sub-expression

| Sub-expression | Type | Why |
|---|---|---|
| a, b, c | ℝ | Identified with A, B, C in v1. |
| σ_±·b | ℝ | Product of reals. |
| a + σ_±·b | ℝ | Sum of reals. |
| c² | ℝ | Square of a real. |
| M | ℝ³ˣ³ | All nine entries real once x, y, z are assigned. |
| N_c | ℝ³ˣ³ | Candidate completion; φ, π, ψ_c, Λ, n_ij and 0 are all real. |
| M + N_c | ℝ³ˣ³ | Entrywise addition, same size, common field ℝ. |
| tr(S) | ℝ | Sum of three real diagonal entries. |
| D(S) = tr(S)/3 | ℝ | Real divided by non-zero real 3. |
| D(S) − c² | ℝ | Difference of two reals. |
| D(S) − c² = 0_num | Boolean | Equality in ℝ. |
| \|σ_±\| | ℝ, equal to 1 | Absolute value of ±1. |

No operation in the rewrite is applied outside its domain: there is no arithmetic on ∞ (removed, replaced by Λ ∈ ℝ), no wavefunction used as a number (ψ_c is a real parameter pending an evaluation point), no symbol without a value (⊙ rendered as the centre entry 0 under the annotation reading, with the alternative recorded), and no equality between a scalar and a matrix.

### 3.3 Worked evaluation and alternatives

With the illustrative completion of `candidate-definitions.md` §9.4 (y = 2, z = 5, x = 4; n_ij = 0; ψ_c = 0.5; Λ = 10):

```
S = [[3 + φ, 6, 9 + π], [2, 5, 4], [1.5, 2, 13]]
tr(S) = 21 + φ ≈ 22.618034
D(S) ≈ 7.539345
c = √D(S) ≈ 2.746        (positive root, recorded)
a + σ_±·b = c² with σ_± = +1, b = 6  →  a ≈ 1.539345
D(S) − c² = 0_num  ✓
```

Alternatives to the decoding correspondence, recorded for adjudication:

- **det(S) correspondence:** det(S) = c². Defined for S ∈ ℝ³ˣ³, but det(M) = 0 identically (§9.2 of `candidate-definitions.md`), so the correspondence would be carried entirely by N_c and the cross terms; v1 does not recommend it.
- **Trace without division:** tr(S) = c². Equivalent to D up to the constant factor 3; the choice changes c by a factor √3 and must be stated, not assumed.
- **Embedding equality:** E(c²) = S, i.e. S = c²·I₃. Untenable for the drawn M: S would need zero off-diagonal entries, but M contributes 6, 9, 2, 4, 1, 2 off the diagonal, and N_c would have to cancel each exactly. Recorded as rejected on arithmetic grounds unless N_c is defined to perform that cancellation, which no source states.

## 4. What the rewrite preserves and what it changes

Preserved: the symbols A, B, C, X, Y, Z; the 1-2-3 / 3-6-9 sequence structure; the squaring of C; the final zero as a condition; the matrix M exactly as drawn, including its determinant-zero property; φ and π as the constants they are.

Changed, each as a stated candidate: ± becomes a recorded σ_±; the equality chain becomes a residual condition; ≡ becomes Φ (original equation) and D (diagram equation); Z/Y becomes two inputs to g; the zero becomes five typed concepts; N becomes the completed N_c with ∞ removed, ⊙ rendered as an annotation entry, and ψ rendered as the parameter ψ_c; the diagram's σ is identified with σ_±.

Every change is reversible by adjudication: rejecting a candidate returns that symbol to its recorded undefined status, and the rewrite marks exactly which line depends on which candidate, so a rejection breaks one line, not the whole.
