# Q+ Candidate Formalisation v1 — Candidate Definitions

**Author:** Shannon Gill
**Date:** 17 December 2026
**Status:** Candidate definitions for Russell White's adjudication. Nothing in this document is presented as the original Q+ specification. Where the Aegis reply of 7 December 2026 proposed a candidate form, that form is adopted and completed here, and the adoption is stated.
**Companion files:** `symbol-register.md`, `type-consistent-equation.md`, `verification.py`. Every worked evaluation in this document is executed by `verification.py`; the recorded output is in `verification-output.txt`.

## 1. Conventions

### 1.1 Number systems and scales

Candidate v1 works over the real numbers ℝ. Scores A, B, C, Z, Y, X are dimensionless. Matrix entries are dimensionless real numbers. The complex numbers ℂ appear only in §8.4, where the unitary variant of K is distinguished from the stochastic variant.

### 1.2 What "candidate" means here

A candidate definition is complete enough to evaluate: given inputs, it produces a stated output or a stated refusal. Completeness is not a claim of original intent. Each candidate is versioned (v1) so an amended definition becomes v2 without overwriting the record.

### 1.3 Dimensional constraint

The residual R = A + σB − C² adds A, σB and C². Addition requires common units, so any interpretation of the equation must satisfy:

> [A] = [B] = [C]²

Candidate v1 satisfies this by taking all quantities dimensionless. If a physical interpretation is later intended, A and B must carry the square of C's unit, or C must be dimensionless with A and B dimensionless. This constraint is recorded now so a future units assignment cannot silently break the equation.

## 2. The sign selector ± and the residual

### 2.1 The problem with the literal reading

Read literally, the original chain ends in "= 0" after ³C(9)². If that final equality is C² = 0 with C real or complex, then C = 0 necessarily. Worked check: C = 3 gives C² = 9 ≠ 0. So under the literal reading, every non-zero consequence is excluded. The Aegis reply (Q2) records this problem and proposes distinguishing the consequence from a residual or equilibrium function. Candidate v1 adopts that proposal.

### 2.2 Candidate definition

**Definition (v1).** The symbol ± is replaced in every evaluation by an explicit sign selector

> σ_± ∈ {−1, +1}

and the equation's equality chain is replaced by the residual function

> R(A, B, C) = A + σ_±·B − C²

with the **equilibrium condition**

> R(A, B, C) = 0_num

where 0_num is the numerical zero. The condition constrains the triple (A, B, C); it does not force C = 0.

**Selection rule for σ_± (v1).** σ_± is an input to each evaluation, recorded with the evaluation. Candidate v1 does not derive σ_± from A and B. Three selection policies are recorded as variants for adjudication:

- **Fixed policy:** σ_± is set once for a run (for example always +1).
- **Recorded policy (v1 default):** σ_± is chosen per evaluation and stored in the evaluation record, so any result can be reproduced.
- **Derived policy:** σ_± is computed from stated inputs by a stated rule. No derived rule is proposed in v1, because a rule invented here would add meaning the record does not contain.

### 2.3 Worked evaluations

**Equilibrium with non-zero consequence.** A = 3, B = 6, σ_± = +1, C = 3:

> R = 3 + 6 − 3² = 3 + 6 − 9 = 0

The equilibrium condition holds with C = 3 ≠ 0. This is the identity the Aegis reply (Q2) gives as a conventional mathematical example; v1 uses it as the first worked evaluation.

**Equilibrium with σ_± = −1.** A = 12, B = 3, σ_± = −1, C = 3:

> R = 12 − 3 − 9 = 0

**Non-equilibrium.** A = 3, B = 6, σ_± = +1, C = 2:

> R = 3 + 6 − 4 = 5 ≠ 0

The triple does not satisfy the condition. The residual value 5 is reported, not rounded or discarded: a non-zero residual is a finding about the triple, and §5.3 records how it is classified.

**The literal reading fails where the residual succeeds.** With C = 3, the literal C² = 0 gives 9 = 0, false. The residual reading gives R = 0, true, for the same C. The two readings are therefore distinguishable by evaluation, which is what makes the candidate testable.

## 3. The mapping ≡ (Φ: consequence → conclusion)

### 3.1 Candidate definition

The Aegis reply (Q3) proposes Φ: 𝒞 → 𝒳, a mapping from the consequence space to the conclusion space, with invertibility unknown. Candidate v1 defines two variants and recommends the first.

**Variant Φ1 (recommended, invertible).** With 𝒞 = ℝ and the numerical part of 𝒳 equal to ℝ:

> Φ1(C) = α·C + β, with α ∈ ℝ, α ≠ 0, β ∈ ℝ

Φ1 is a bijection ℝ → ℝ with inverse Φ1⁻¹(X) = (X − β)/α. Information is preserved: distinct consequences give distinct conclusions, and the consequence can be recovered from the conclusion.

**Variant Φ2 (many-to-one, recorded for completeness).**

> Φ2(C) = C²

Φ2 is not invertible: Φ2(3) = Φ2(−3) = 9, so the sign of C cannot be recovered. A threshold or classification mapping has the same many-to-one character. Φ2 is recorded because a conclusion that classifies rather than preserves may be what the architecture intends; v1 does not recommend it, because it discards information the residual has already computed.

**Status attachment.** The conclusion X carries a status alongside its numerical value (see §5.3). Φ acts on the numerical value; the status is determined by the equilibrium condition and the layer rules, not by Φ.

### 3.2 Worked evaluation

Take α = 2, β = 1, C = 3:

> Φ1(3) = 2·3 + 1 = 7
> Φ1⁻¹(7) = (7 − 1)/2 = 3

Round trip returns the starting value, as invertibility requires. Under Φ2, Φ2(3) = 9 and Φ2(−3) = 9: the conclusion 9 does not determine whether the consequence was 3 or −3.

### 3.3 Relationship between Φ and g

The original notation places both ≡ and the (Z/Y) construction at X. Candidate v1 reads this as a **consistency condition**, not an automatic identity:

> Φ(C) = g(Z, w_Z, Y, w_Y)

The left side comes from the consequence; the right side aggregates the evidence inputs. The condition either holds for given inputs or it does not, and §4.2 gives a worked case where it holds. Where it does not hold, the discrepancy Φ(C) − g(…) is reported as a quantity, not absorbed silently. Adjudication is required on whether the architecture intends this consistency reading, or intends Φ and g to be the same operation described twice.

## 4. The conclusion function g and the weights

### 4.1 Candidate definition

The Aegis reply (Q4) proposes X = g(Z, w_Z, Y, w_Y) with w_Z, w_Y as evidence weights. Candidate v1 adopts:

> g(Z, w_Z, Y, w_Y) = (w_Z·Z + w_Y·Y) / (w_Z + w_Y)

Domain: Z, Y ∈ ℝ; w_Z, w_Y ∈ ℝ≥0; w_Z + w_Y > 0. If w_Z + w_Y = 0 the function is undefined and the evaluation is refused with the unresolved status (§5.3), not assigned a default value. Z is the left evidence input and Y the right, per the directional interpretation recorded in the Aegis reply (Q4). The slash in (²Z/¹Y) is read as separating the two inputs, not as division (see `symbol-register.md`).

Properties, stated so they can be checked: g is a weighted mean, so min(Z, Y) ≤ g ≤ max(Z, Y) for non-negative weights; equal weights give the ordinary mean; multiplying both weights by a positive constant leaves g unchanged.

### 4.2 Worked evaluations

**Unequal weights.** Z = 10, Y = 4, w_Z = 3, w_Y = 1:

> g = (3·10 + 1·4) / (3 + 1) = 34 / 4 = 8.5

**Equal weights.** Z = 10, Y = 4, w_Z = w_Y = 1:

> g = (10 + 4) / 2 = 7

**Consistency with Φ.** From §3.2, Φ1(3) = 7 with α = 2, β = 1. With Z = 10, Y = 4 and equal weights, g = 7. So Φ1(C) = g(Z, w_Z, Y, w_Y) holds for C = 3, Z = 10, Y = 4, w_Z = w_Y = 1, α = 2, β = 1. This is the full-chain worked example carried through `type-consistent-equation.md` §2.

**Refusal case.** w_Z = w_Y = 0: denominator 0, g undefined, evaluation refused. No numerical X is produced.

### 4.3 Variants for the two slots

The Aegis reply (Q4) records that the two unknown slots could instead carry time, uncertainty, authorisation or provenance. Candidate v1 records three variants without adopting them:

- **Time variant:** g(Z, t_Z, Y, t_Y) with recency-decayed weights w = e^(−λ·age). Requires a stated decay rate λ.
- **Provenance variant:** weights derived from source reliability scores recorded in the evidence records.
- **Authorisation variant:** a weight is zero for unauthorised inputs, which removes them from the mean rather than merely down-weighting them.

Each variant changes numerical outcomes, so the choice is an adjudication item, not a detail.

## 5. The consequence function F, time t, and the typed zeros

### 5.1 Candidate definition of F

The Aegis reply (Q5) proposes F: 𝒜 × ℬ × 𝒵 × 𝒴 × 𝒯 → 𝒞. Candidate v1 defines:

> F(A, B, Z, Y, t) = s_t · √(A + σ_±·B), defined when A + σ_±·B ≥ 0

where s_t ∈ {+1, −1} is the recorded root-sign choice at step t, and σ_± is the recorded sign selector for the evaluation. F is a **partial** function: when A + σ_±·B < 0, no real C exists, F returns no numerical value, and the state is recorded with the unresolved status (§5.3). F does not manufacture a value outside its domain.

In v1, Z and Y do not affect the magnitude of C. They enter through the consistency condition Φ(C) = g(Z, w_Z, Y, w_Y) (§3.3) and through the status record. This separation is deliberate: it keeps the consequence determined by Agenda and Behaviour, as the conceptual definitions state (Aegis reply Q2), while Z and Y test the conclusion. A coupled variant, in which Z and Y modify C directly, is recorded for adjudication:

- **Coupled variant:** C² = A + σ_±·B + κ·(g(Z, w_Z, Y, w_Y) − Φ(C)) with coupling constant κ. This variant is implicit in C and requires a stated solution method; v1 does not adopt it.

By construction, any C produced by F satisfies R(A, B, C) = 0, since C² = A + σ_±·B. The residual therefore tests triples that arrive from outside F (for example, recorded historical triples), while F generates equilibrium triples. Both uses are stated so the residual is not mistaken for a tautology in all contexts.

### 5.2 Worked evaluation

A = 3, B = 6, σ_± = +1, s_t = +1:

> A + σ_±·B = 9 ≥ 0, so F = +√9 = 3. Check: R(3, 6, 3) = 3 + 6 − 9 = 0. ✓

With s_t = −1, F = −3, and R(3, 6, −3) = 3 + 6 − 9 = 0 also holds, because the residual sees C². The root-sign choice is therefore invisible to the residual and visible to Φ (Φ1(−3) = −5 with α = 2, β = 1). Recording s_t is what keeps the two cases distinguishable.

Domain refusal: A = 3, B = 6, σ_± = −1 gives A − B = −3 < 0. F returns no real value; the state is recorded as unresolved. No complex-valued C is substituted in v1.

### 5.3 Time t and the typed zeros

**Time.** Candidate v1: t ∈ ℕ₀ = {0, 1, 2, …} is a discrete step index. Each evaluation occurs at a step; records carry their step. The continuous variant, t ∈ ℝ≥0 with C(t) a function of continuous time, is recorded for adjudication. The Aegis reply (Q5) lists continuous time, discrete steps, event order and database versions as candidates; v1 adopts discrete steps because the layer architecture is already discrete (72 fresh states per layer, Aegis reply Q45).

**Typed zeros.** The Aegis reply (Q6) records that "zero" carries several meanings that must be separated. Candidate v1 gives each its own symbol and type:

| Symbol | Type | Meaning in v1 |
|---|---|---|
| 0_num | Scalar, ∈ ℝ | Numerical zero. The value the residual is compared against. |
| [R = 0_num] | Boolean condition | Equilibrium: the triple (A, B, C) satisfies the residual condition. A condition, not a value. |
| 0_U | Status value | Unresolved information: the state has no numerical result yet (for example, F outside its domain, or g refused). One value of the Status type, alongside Recorded and Carried. |
| 0_O | State (origin) | Singularity Zero as architectural origin: the distinguished origin state from which layers develop (Aegis reply Q6, Q26). A state, not a number. |
| 0_L | Boundary event | Layer transition: the completion boundary at which a layer's states have each reached X with a recorded status and the next layer is generated (Aegis reply Q45). An event in the step sequence, not a number. |

No two of these are interchangeable. In particular, [R = 0_num] holding does not make a state unresolved, and 0_O is not the number 0. The original equation's final "= 0" is read in v1 as [R = 0_num].

**Worked classification.** Triple (A, B, C) = (3, 6, 3) with σ_± = +1: R = 0_num, so [R = 0_num] is true; status is Recorded, not 0_U. Triple (3, 6, 2): R = 5, [R = 0_num] is false; the state is Recorded with residual 5, or Carried if the layer rules carry it forward — the residual value travels with the record either way. Evaluation with A − B < 0 under σ_± = −1: no C, status 0_U.

## 6. Agenda and Behaviour encodings E_A and E_B

### 6.1 Candidate definition

The Aegis reply (Q7) proposes A = E_A(Agenda information) and B = E_B(Behaviour information), with encodings possibly producing scalars, vectors, matrices, distributions or structured records. Candidate v1 adopts structured records with scalar projections:

> E_A(agenda record) = (priority, confidence, step, source)
> A = priority × confidence

> E_B(behaviour record) = (intensity, reliability, step, source)
> B = intensity × reliability

Scales (v1): priority, intensity ∈ [0, 10]; confidence, reliability ∈ [0, 1]; step ∈ ℕ₀; source is a provenance label (text). A and B are therefore dimensionless scores in [0, 10]. The full record is retained alongside the scalar: the projection is many-to-one (priority 6 × confidence 0.5 and priority 3 × confidence 1.0 both give A = 3), so the record, not the scalar alone, is the evidence. Uncertainty is carried by the confidence/reliability field and by retaining the record; v1 does not convert records into probability distributions. A distributional variant (each record carrying a distribution over scores) is recorded for adjudication.

Negative scores: v1 scales are non-negative, so A, B ≥ 0. With σ_± = −1, A − B can still be negative, which is the domain-refusal case in §5.2. If signed Agenda or Behaviour scores are required, the scales must be redefined by adjudication, not assumed.

### 6.2 Worked evaluation

Agenda record: priority 6, confidence 0.5, step 0, source "stated intention".

> A = 6 × 0.5 = 3

Behaviour record: intensity 8, reliability 0.75, step 0, source "observed action".

> B = 8 × 0.75 = 6

These are the A and B of the full-chain example: F(3, 6, Z, Y, 0) = 3 with σ_± = +1, s₀ = +1.

## 7. The 3-6-9 sequence and the superscript notation

### 7.1 Candidate definition

The Aegis reply (Q8) proposes the pattern p(n) = 1 + ((n−1) mod 3), f(n) = 3·p(n). Candidate v1 adopts it:

> p: ℕ → {1, 2, 3}, p(n) = 1 + ((n−1) mod 3)
> f: ℕ → {3, 6, 9}, f(n) = 3·p(n)

**Roles in v1.** The superscript in ¹A, ²B, ³C, ³X, ²Z, ¹Y is the sequence position p. The parenthetical (3), (6), (9) is the system value f(p). Neither is an arithmetic multiplier in v1: ¹A(3) denotes "A at position 1, system value 3", not 3·A and not A³. The roles the Aegis reply (Q8) lists as unresolved — coefficient, index, operator classification, geometric coordinate — are recorded as adjudication variants:

- **Coefficient variant:** (3) multiplies: ¹A(3) means 3·A. Under this variant the residual becomes R = 3A + σ_±·6B − (9C)² or similar, a different equation requiring its own worked evaluations.
- **Coordinate variant:** positions index the 72-state geometry (Workstream 2). Compatible with the index reading; the geometry model will state the mapping.

### 7.2 Worked evaluation

n = 1…9:

| n | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|
| p(n) | 1 | 2 | 3 | 1 | 2 | 3 | 1 | 2 | 3 |
| f(n) | 3 | 6 | 9 | 3 | 6 | 9 | 3 | 6 | 9 |

The original equation's superscripts read off this table: A at p = 1 (f = 3), B at p = 2 (f = 6), C at p = 3 (f = 9), X at p = 3, Z at p = 2, Y at p = 1. The sequence is periodic with period 3 by construction; v1 claims no physical significance for it beyond the indexing role stated above.

## 8. Matrix K and the scalar–matrix mapping

### 8.1 Candidate definitions of K

The Aegis reply (Q33) records K as undefined and proposes a 72×72 connection or transition matrix with 5,184 entries, noting that stochastic and unitary requirements differ and must not be conflated. Candidate v1 defines three distinct variants. They are alternatives; a given use of K must name its variant.

**K_adj (adjacency).** K_adj ∈ {0, 1}⁷²ˣ⁷². Entry (i, j) is 1 if state j is directly connected to state i, else 0. Candidate v1 takes K_adj symmetric with zero diagonal (no self-connections) unless adjudication states otherwise.

**K_rel (relevance).** K_rel ∈ ℝ⁷²ˣ⁷² with entries in [0, 1]. Entry (i, j) is the relevance of state j to state i. Symmetry is not assumed: relevance need not be mutual.

**K_tr (transition, row-stochastic).** K_tr ∈ ℝ⁷²ˣ⁷² with every entry ≥ 0 and every row summing to 1. Row i is a probability distribution over next states from state i. K_tr can be derived from K_adj by row-normalisation where row sums are non-zero.

**U_K (unitary variant, distinct).** U_K ∈ ℂ⁷²ˣ⁷² with U_K†U_K = I₇₂. Entries may be negative or complex. A unitary matrix is not in general stochastic, and a stochastic matrix is not in general unitary. Permutation matrices happen to be both; that overlap does not make the concepts identical. The quantum candidate in Workstream 3 uses unitary evolution; the classical state architecture uses K_adj, K_rel or K_tr. The two must not be interchanged.

### 8.2 Worked evaluations

**Entry count.** 72 × 72 = 5,184 entries for each variant.

**Row-stochastic construction (72 states).** Let each state connect to its two ring neighbours (i−1 and i+1 modulo 72). Row-normalising gives K_tr with entries 1/2 at the two neighbours and 0 elsewhere. Every row sums to 1/2 + 1/2 = 1, and every entry is ≥ 0. `verification.py` constructs this matrix and asserts both properties for all 72 rows.

**Unitary check.** The cyclic shift permutation P on 72 states (P maps basis state i to i+1 modulo 72) satisfies PᵀP = I₇₂. `verification.py` asserts this by direct multiplication.

**Unitary but not stochastic.** The 2×2 Hadamard matrix H = (1/√2)·[[1, 1], [1, −1]] satisfies HᵀH = I₂, so it is orthogonal (unitary over ℝ). It contains the entry −1/√2 < 0, so it is not stochastic. This is the concrete separation between the variants.

### 8.3 Scalar–matrix embedding and decoding

The Aegis reply (Q34) proposes E(x) = xI_n and D(M) = tr(M)/n. Candidate v1 adopts both, with domains stated:

> E: ℝ → ℝⁿˣⁿ, E(x) = x·I_n, for a stated n ≥ 1
> D: ℝⁿˣⁿ → ℝ, D(M) = tr(M)/n

**Proof that D(E(x)) = x.** tr(E(x)) = tr(xI_n) = x·tr(I_n) = x·n. Therefore D(E(x)) = (x·n)/n = x for n ≥ 1. ∎

**Limits, stated plainly.** E is injective: distinct scalars give distinct scalar matrices. D is many-to-one: D(M) depends only on the trace, so D(M) = D(M + N) whenever tr(N) = 0. Consequently E(D(M)) ≠ M in general. Worked counterexample: M = [[1, 5], [0, 3]] has tr(M) = 4, D(M) = 2, E(D(M)) = [[2, 0], [0, 2]] ≠ M. The embedding–decoding pair therefore provides a one-way-safe scalar–matrix correspondence (scalar → matrix → same scalar), not a lossless encoding of arbitrary matrices. Any use that needs matrix information preserved must carry the matrix itself, not only its decoding.

**Worked evaluation.** x = 2.5, n = 3: E(2.5) = diag(2.5, 2.5, 2.5); tr = 7.5; D = 7.5/3 = 2.5. ✓

## 9. The diagram's matrices and symbols

### 9.1 The matrix M

M = [[3, 6, 9], [y, z, x], [1, 2, 3]], with x, y, z ∈ ℝ parameters in v1.

### 9.2 Worked check: determinant zero

Row 1 = (3, 6, 9) = 3·(1, 2, 3) = 3 × Row 3. Rows that are scalar multiples are linearly dependent, so det M = 0 for all x, y, z. Cofactor expansion along the first row confirms it directly:

> det M = 3·(3z − 2x) − 6·(3y − x) + 9·(2y − z)
> = 9z − 6x − 18y + 6x + 18y − 9z
> = 0

Consequences, stated as facts about M: M is singular (no inverse); rank M ≤ 2, with rank 2 unless (y, z, x) is also a multiple of (1, 2, 3); the null space is non-trivial — for example the vector (2x − 3z, 3y − x, z − 2y)ᵀ, the cross product of Row 3 and Row 2, satisfies M·v = 0 for all x, y, z (Row 1 gives 3(2x − 3z) + 6(3y − x) + 9(z − 2y) = 0 identically). M is not a magic square: its row sums are 18, x + y + z and 6, which share no common constant. `verification.py` asserts det M = 0 for 1,000 seeded random triples (x, y, z), asserts Row 1 − 3·Row 3 = 0, and asserts M·v = 0 for the null vector above.

The determinant being zero is a property of M as drawn. It does not by itself give M a role in the equation; §9.4 states the candidate role through the decoding D.

### 9.3 Candidate completion N_c of the second matrix

As drawn, the second matrix shows φ and π on the first row, ⊙ at the centre, ψ and ∞ on the last row, and ellipses for the remaining entries. Candidate v1 completes it as a real 3×3 matrix:

> N_c = [[φ, n₁₂, π], [n₂₁, 0, n₂₃], [ψ_c, n₃₂, Λ]]

where:

- φ = (1 + √5)/2 ≈ 1.618034 and π ≈ 3.141593 are the defined constants, placed at (1,1) and (1,3) as a positional reading of the diagram.
- The centre entry is 0, recording the candidate reading of ⊙ as an origin annotation removed from the arithmetic (see `symbol-register.md`).
- ψ_c ∈ ℝ is the candidate scalar ψ entry, ψ_c := Re(ψ(x₀, t₀)) at a point (x₀, t₀) to be specified by adjudication. Until then ψ_c is a named parameter.
- Λ ∈ ℝ is the finite replacement for the ∞ entry. ∞ itself is removed: it is not a field element, and extended-real arithmetic leaves ∞ − ∞ and 0·∞ undefined, so no matrix addition involving ∞ as an entry is defined.
- n₁₂, n₂₁, n₂₃, n₃₂ ∈ ℝ are the entries the diagram's ellipses do not supply. They are parameters for adjudication. Setting them to 0, as the worked example does, is an illustrative completion for arithmetic demonstration only and asserts nothing about the original.

Removal alternatives, recorded: ψ may be removed from the matrix entirely (entry set by adjudication), and ⊙ may be given a defined scalar value instead of the annotation reading. Either change produces N_c v2; the arithmetic below is then recomputed, not patched.

### 9.4 Worked evaluation: the diagram equation under v1

Illustrative completion: n₁₂ = n₂₁ = n₂₃ = n₃₂ = 0, ψ_c = 0.5, Λ = 10. Matrix parameters: y = 2, z = 5, x = 4, so M = [[3, 6, 9], [2, 5, 4], [1, 2, 3]].

> S = M + N_c = [[3 + φ, 6, 9 + π], [2, 5, 4], [1.5, 2, 13]]
> tr(S) = (3 + φ) + 5 + 13 = 21 + φ ≈ 22.618034
> D(S) = tr(S)/3 ≈ 7.539345

Candidate reading of the diagram's ≡: D(S) = c². Then c = √7.539345 ≈ 2.746 (positive root, recorded choice), and the scalar side requires a + σ_±·b = c² ≈ 7.539345. With σ_± = +1 and b = 6, a = 1.539345 satisfies it. The equilibrium form is:

> D(M + N_c) − c² = 0_num

and the diagram's right-hand side 0|σ| reads, under the identification σ = σ_±, as 0_num × |σ_±| = 0_num × 1 = 0_num. Every operation in this evaluation is defined, and every equality joins objects of the same type. The numbers depend on the illustrative completion; the type consistency does not. `verification.py` executes this evaluation and asserts each step.

What this evaluation does **not** show: that the illustrative entries are the intended ones, or that D is the intended scalar–matrix correspondence. Alternatives (det(S), tr(S) without the /3, E(c²) = S) are recorded in `type-consistent-equation.md` §3.3. E(c²) = S is noted there as untenable for the drawn M, since S would have to be a scalar matrix and M's off-diagonal entries 6, 9, 2, 4, 1, 2 are non-zero.

## 10. Adjudication list for this document

1. σ_± selection policy: fixed, recorded (v1 default), or derived by a stated rule.
2. Φ variant: Φ1 affine (recommended) or Φ2 many-to-one; and the values of α, β if Φ1 is accepted.
3. Φ and g: consistency condition (v1) or a single operation described twice.
4. The two g slots: evidence weights (v1), or the time, provenance or authorisation variant.
5. F: uncoupled (v1) or coupled variant; root-sign recording accepted or replaced.
6. t: discrete steps (v1) or continuous time.
7. Typed zeros: the five-way split (0_num, [R = 0_num], 0_U, 0_O, 0_L) accepted, amended or replaced.
8. E_A, E_B scales: [0, 10] × [0, 1] projections (v1), signed scales, or distributional records.
9. (3), (6), (9): labels (v1) or coefficients.
10. The slash in (²Z/¹Y): input separator (v1) or division.
11. K variant per use: K_adj, K_rel, K_tr, U_K — each use to name its variant.
12. N_c completion: the four ellipsis entries, the ψ_c evaluation point or ψ removal, the ⊙ reading, and the Λ replacement for ∞.
13. The diagram's σ: identified with σ_± (v1) or a declared alternative.
14. The scalar–matrix correspondence for the diagram equation: D (v1), or a stated alternative.
