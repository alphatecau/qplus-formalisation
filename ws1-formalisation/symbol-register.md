# Q+ Candidate Formalisation v1 — Symbol Register

**Author:** Shannon Gill
**Date:** 17 December 2026
**Status:** Candidate formalisation for Russell White's adjudication. Nothing in this document is presented as the original Q+ specification. The original equation and source material remain preserved as recorded.
**Basis:** Aegis reply of 7 December 2026 (Parts I–III and X); Q+ diagram assessment of 17 December 2026 (§B and claim rows 3–7); Q+ Gap-Filling Plan, Workstream 1.
**Companion files:** `candidate-definitions.md` (definitions and worked evaluations), `type-consistent-equation.md` (typed rewrite), `verification.py` (executable checks).

## How to read this register

- **Type** states what kind of object the symbol denotes in candidate v1: scalar, index, operator, function, matrix, status, or annotation.
- **Domain** states the set the symbol ranges over in candidate v1.
- **Units** states the unit position in candidate v1. Candidate v1 treats the equation's quantities as dimensionless scores. The dimensional constraint that any future physical interpretation must satisfy is recorded in `candidate-definitions.md` §1.3: [A] = [B] = [C]².
- **Status (v1)** uses three values:
  - **Defined** — established mathematics, or an author-defined conceptual meaning retained unchanged.
  - **Candidate** — a definition proposed in this formalisation for adjudication. The source material records the symbol as under review or undefined.
  - **Undefined** — no definition is proposed in v1, or the symbol is removed from the arithmetic. The entry states what adjudication is required.
- **Source / basis** records where the current position comes from, so each entry can be checked against the record.

## 1. Symbols in the original equation

Original equation, as preserved:

> Q+ = ¹A(3) ± ²B(6) = ³C(9)² ≡ ³X (²Z/¹Y) = 0

| Symbol | Type | Domain | Units | Status (v1) | Source / basis |
|---|---|---|---|---|---|
| Q+ | Name of the framework / equation | — | — | Defined (name) | Original equation, Aegis reply introduction. Retained as a name; it carries no numerical value in v1. |
| = (first, after Q+) | Naming / presentation symbol | — | — | Candidate | The string presents the equation under the name Q+. Candidate v1 reads this first "=" as presentation, not as a numerical equality between a name and a number. Adjudication required if a numerical reading is intended. |
| ¹, ², ³ (superscripts) | Sequence position indices | {1, 2, 3}, repeating | Dimensionless | Candidate | Aegis reply Q8 records 1-2-3 as a repeating sequential structure and 3-6-9 as the system factor. Candidate v1: superscript = position p in the repeating sequence; see `candidate-definitions.md` §7. Not exponents. |
| A | Scalar (projected from an Agenda record) | ℝ | Dimensionless score | Candidate | Aegis reply Q2: A = Agenda (cause), author-defined conceptually. Q7: numerical encoding under review. Candidate encoding E_A in `candidate-definitions.md` §6. |
| (3) after A | System-factor value label | {3, 6, 9} | Dimensionless | Candidate | Aegis reply Q8. Candidate v1: (3) = f(1) = 3, the system value at sequence position 1. A label, not a multiplier, in v1. The coefficient reading (3·A) is recorded as a variant for adjudication. |
| ± | Sign selector (binary choice) | {−1, +1} via σ | Dimensionless | Candidate | Aegis reply Q1: formal operation under review; candidate C² = A + σB, σ ∈ {−1, +1} proposed there. Candidate v1 adopts σ and states the selection rule; see §2 of `candidate-definitions.md`. |
| B | Scalar (projected from a Behaviour record) | ℝ | Dimensionless score | Candidate | Aegis reply Q2: B = Behaviour (effect), author-defined conceptually. Q7: encoding under review. Candidate encoding E_B in `candidate-definitions.md` §6. |
| (6) after B | System-factor value label | {3, 6, 9} | Dimensionless | Candidate | Aegis reply Q8. Candidate v1: (6) = f(2) = 6 at sequence position 2. Label, not multiplier, in v1. |
| = (between ²B(6) and ³C(9)²) | Equality, replaced in v1 by an equilibrium condition | Boolean condition on ℝ | — | Candidate | Read literally with the final "= 0", this equality forces C = 0 (Aegis reply Q2). Candidate v1 replaces the literal chain with the residual condition R(A, B, C) = 0; see `candidate-definitions.md` §2. |
| C | Scalar | ℝ | Dimensionless score | Candidate | Aegis reply Q2: C = Consequence, author-defined conceptually; domain, units and the meaning of squaring unresolved there. Candidate v1: C ∈ ℝ produced by F (§5). |
| (9) after C | System-factor value label | {3, 6, 9} | Dimensionless | Candidate | Aegis reply Q8. Candidate v1: (9) = f(3) = 9 at sequence position 3. Label, not multiplier, in v1. |
| ² (exponent on C) | Squaring operation | ℝ → ℝ, C ↦ C·C | [C]² | Defined (operation); candidate (role) | Squaring is established mathematics. Its role in Q+ is under review (Aegis reply Q2). Candidate v1 retains literal squaring inside the residual R = A + σB − C². |
| ≡ | Mapping between consequence and conclusion spaces | Φ: 𝒞 → 𝒳 | — | Candidate | Aegis reply Q3: equivalence operator without a complete formal definition; candidate Φ: 𝒞 → 𝒳 proposed there, invertibility unknown. Candidate v1 defines Φ explicitly; see `candidate-definitions.md` §3. The symbol ≡ is preserved in the original notation; v1 gives it the defined meaning "maps under Φ to". |
| X | Scalar (conclusion value) with an attached status | ℝ × Status | Dimensionless score | Candidate | Aegis reply Q4: X = conclusion derived from Y and Z; additional parameters undefined there. Candidate v1: X = g(Z, w_Z, Y, w_Y), §4. |
| (²Z/¹Y) | Grouping: Z and Y as inputs to the conclusion | Z, Y ∈ ℝ | Dimensionless scores | Candidate | Aegis reply Q4 and Q35: Z/Y cannot mean both numerical division and directional comparison. Candidate v1: the slash is **not** division. Z (left) and Y (right) are the two evidence inputs to g; division, if ever required, needs its own notation and a non-zero denominator. Adjudication required. |
| Z | Scalar (left evidence input) | ℝ | Dimensionless score | Candidate | Aegis reply Q4: Z identified with the left. Numerical encoding not established there; candidate v1 treats Z as a scored evidence input on the same scale as Y. |
| / | Input separator (candidate reading) | — | — | Candidate | See (²Z/¹Y) above. Established mathematics reserves / for division; v1 records the conflict explicitly rather than leaving the symbol overloaded. |
| Y | Scalar (right evidence input) | ℝ | Dimensionless score | Candidate | Aegis reply Q4: Y identified with the right. Candidate v1: scored evidence input, same scale as Z. |
| = 0 (final) | Equilibrium condition (candidate reading) | Boolean condition | — | Candidate | Aegis reply Q6: zero is partially defined — Singularity Zero origin, unexplained information, and possibly numerical equality, control state, equilibrium, classification or layer transition. Candidate v1 splits these into typed concepts with distinct symbols; see `candidate-definitions.md` §5.3. The final "= 0" in the equation is read as the equilibrium condition R = 0_num. |
| 0 (numerical) | Scalar | ℝ | Dimensionless | Defined | Established mathematics. In v1 the numerical zero is written 0_num where ambiguity with the other zero concepts could arise. |
| F (in C = F(A, B, Z, Y, t)) | Function | 𝒜 × ℬ × 𝒵 × 𝒴 × 𝒯 → 𝒞 | — | Candidate | Aegis reply Q5: F proposed, domain suggested there, no complete definition. Candidate v1 defines F explicitly; see `candidate-definitions.md` §5.1. |
| t | Step index | ℕ₀ = {0, 1, 2, …} | Dimensionless count | Candidate | Aegis reply Q5: temporal parameter, representation not established. Candidate v1: discrete step index; continuous variant recorded. |
| g (in X = g(Z, ?, Y, ?)) | Function | 𝒵 × W × 𝒴 × W → 𝒳 | — | Candidate | Aegis reply Q4: the two unknown slots are undefined there; evidence weights proposed. Candidate v1: the slots are w_Z and w_Y; see `candidate-definitions.md` §4. |
| w_Z, w_Y | Evidence weights | ℝ≥0, not both zero | Dimensionless | Candidate | Aegis reply Q4 candidate. Variants (time, provenance, authorisation) recorded in `candidate-definitions.md` §4.3. |
| R (residual) | Scalar function | ℝ × ℝ × ℝ → ℝ | Dimensionless score | Candidate | Aegis reply Q2 candidate solution, adopted in v1: R(A, B, C) = A + σB − C². |
| σ (sign selector) | Scalar selector | {−1, +1} | Dimensionless | Candidate | Aegis reply Q1 candidate. Written σ_± in v1 where it could be confused with the diagram's σ; see the diagram table below. |
| E_A, E_B | Encoding functions | Records → structured records, with scalar projections to ℝ | Dimensionless scores | Candidate | Aegis reply Q7 candidate form A = E_A(Agenda information), B = E_B(Behaviour information). Candidate v1 specifies the record fields and projections; see `candidate-definitions.md` §6. |
| p(n), f(n) | Sequence functions | ℕ → {1, 2, 3}; ℕ → {3, 6, 9} | Dimensionless | Candidate | Aegis reply Q8 candidate pattern p(n) = 1 + ((n−1) mod 3), f(n) = 3p(n), adopted in v1. |
| K | Matrix | ℝ⁷²ˣ⁷² (candidate variants in §8) | Dimensionless entries | Candidate | Aegis reply Q33: K undefined there; 72×72 connection/transition candidate proposed. Candidate v1 defines three distinct variants and keeps stochastic and unitary forms separate. |
| E (embedding), D (decoding) | Functions | E: ℝ → ℝⁿˣⁿ; D: ℝⁿˣⁿ → ℝ | — | Candidate | Aegis reply Q34 candidate E(x) = xI_n, D(M) = tr(M)/n, adopted in v1 with proof and limits stated. Not to be confused with E_A, E_B. |

## 2. Symbols in the diagram's bottom equation

Diagram equation, as drawn:

> a ± b = c² ≡ (3 6 9 / y z x / 1 2 3) + (φ … π / ⊙ / ψ … ∞) = 0 |σ|

The first matrix is written M below; the second is written N. The assessment (§B) records that N is not clearly 3×3 and that its entries are not all field elements as drawn. Candidate v1 therefore treats N as a 3×3 candidate completion, N_c, with every entry named. Entries the diagram does not supply remain parameters for adjudication; the worked example in `candidate-definitions.md` §9.4 uses an explicitly illustrative completion and claims nothing about the original.

| Symbol | Type | Domain | Units | Status (v1) | Source / basis |
|---|---|---|---|---|---|
| a | Scalar | ℝ | Dimensionless score | Candidate | Diagram assessment §B: a, b, c undefined as drawn. Candidate v1 identifies a with A (Agenda score) so the diagram equation and the original equation share one symbol set. Adjudication required. |
| b | Scalar | ℝ | Dimensionless score | Candidate | Candidate v1: b identified with B (Behaviour score). |
| c | Scalar | ℝ | Dimensionless score | Candidate | Candidate v1: c identified with C (Consequence). |
| ± (diagram) | Sign selector | {−1, +1} via σ_± | Dimensionless | Candidate | Same candidate as the original equation's ±. The unresolved two-case reading is replaced by an explicit σ_± value in every evaluation. |
| c² | Scalar | ℝ, c² ≥ 0 for real c | [C]² | Defined (operation) | Established mathematics. For real c, c² ≥ 0, so a + σ_±b must be non-negative in any real evaluation; the domain guard is stated in `candidate-definitions.md` §5.1. |
| ≡ (diagram) | Scalar–matrix correspondence | D: ℝ³ˣ³ → ℝ | — | Candidate | As drawn, ≡ joins a scalar to a matrix sum, which is a type mismatch (assessment §B.4). Candidate v1 reads ≡ here as the decoding correspondence D(M + N_c) = c². The original equation's ≡ (Φ: 𝒞 → 𝒳) is a different mapping; v1 records that the two uses must not be conflated and gives each its own defined meaning. |
| M = [[3, 6, 9], [y, z, x], [1, 2, 3]] | Matrix | ℝ³ˣ³ once x, y, z are assigned real values | Dimensionless entries | Candidate | Entries 3, 6, 9, 1, 2, 3 are given numerals. Row 1 = 3 × Row 3, so det M = 0 for all x, y, z (assessment §B.2; worked check in `candidate-definitions.md` §9.2). |
| y, z, x (matrix entries) | Scalars (parameters) | ℝ | Dimensionless | Candidate | Undefined as drawn. Candidate v1: real parameters to be assigned per evaluation. Note the naming overlap with the original equation's Y, Z, X: v1 treats lower-case x, y, z in the matrix as matrix entries only, distinct from the evidence inputs Y, Z and the conclusion X, until adjudication states otherwise. |
| + (between matrices) | Matrix addition | ℝ³ˣ³ × ℝ³ˣ³ → ℝ³ˣ³ | — | Defined (operation); candidate (applicability) | Matrix addition is established mathematics, entrywise, same size, common field. It applies in v1 only because N_c is completed as a real 3×3 matrix. As drawn, with ∞, ψ and ⊙ as entries, the addition is undefined (assessment §B.3). |
| N (second matrix, as drawn) | Unspecified array | — | — | Undefined (as drawn) | Dimensions and several entries are not supplied; "…" marks missing entries. Candidate completion N_c is defined in `candidate-definitions.md` §9.3. |
| φ | Scalar constant | ℝ, φ = (1 + √5)/2 ≈ 1.618034 | Dimensionless | Defined | Established mathematics (golden ratio). Placing φ as the (1,1) entry of N_c is a candidate positional reading of the diagram layout. |
| π | Scalar constant | ℝ, π ≈ 3.141593 | Dimensionless | Defined | Established mathematics. Candidate positional reading: (1,3) entry of N_c. |
| … (ellipses in N) | Missing-entry markers | — | — | Undefined | The diagram does not supply these entries. In N_c they are named parameters n_ij ∈ ℝ for adjudication. The illustrative completion sets them to 0 for arithmetic demonstration only. |
| ⊙ | Annotation (candidate reading) | — | — | Undefined as an arithmetic entry; candidate as annotation | No standard scalar meaning in this position (assessment §B.3). Candidate v1: ⊙ is removed from the arithmetic matrix and retained, if at all, as a centre/origin annotation (compare the origin concept 0_O in `candidate-definitions.md` §5.3). In the illustrative completion the (2,2) entry is 0. Adjudication required: annotation, or a defined scalar value. |
| ψ | Function (standard meaning); scalar parameter (candidate entry) | Standard: wavefunction ψ(x, t); candidate entry: ψ_c ∈ ℝ | Standard: depends on normalisation; candidate: dimensionless | Candidate (entry); defined (standard meaning) | ψ standardly denotes a wavefunction, not a scalar matrix entry (assessment §B.3). Candidate v1: the matrix entry, if retained, is ψ_c := Re(ψ(x₀, t₀)) at a specified point (x₀, t₀), a real scalar. Until (x₀, t₀) is specified, ψ_c is a named parameter. Removal from the matrix is the alternative. |
| ∞ | Not a real or complex number | Extended reals only, with partial arithmetic | — | Undefined as a matrix entry | ∞ − ∞ and 0·∞ are undefined even in extended-real arithmetic, and matrix addition over a field requires field entries (assessment §B.3). Candidate v1: ∞ is removed from the matrix and replaced, where a large quantity is intended, by a finite parameter Λ ∈ ℝ, with any limit Λ → ∞ studied separately. |
| Λ (replacement parameter) | Scalar | ℝ | Dimensionless | Candidate | Proposed in v1 in place of the ∞ entry. Illustrative value Λ = 10 in the worked example. |
| 0 (in "= 0 \|σ\|") | Scalar | ℝ | Dimensionless | Defined | Numerical zero. Candidate v1 reads the right-hand side as the equilibrium value 0_num reached through the decoding D, not as a matrix equalling a scalar. |
| σ (diagram) | Scalar selector (candidate identification) | {−1, +1} | Dimensionless | Candidate | σ has many standard meanings (assessment §B.4) and none is declared in the diagram. Candidate v1 identifies the diagram's σ with the sign selector σ_±. Under that identification \|σ\| = 1 always, so 0\|σ\| = 0. If a different σ is intended (for example a standard deviation or a Pauli matrix), adjudication must state it and the right-hand side must be rewritten. |
| \|·\| (bars) | Absolute value | ℝ → ℝ≥0 | Dimensionless | Defined (operation); candidate (operand) | Established mathematics for real operands. Candidate v1 applies it to σ_± ∈ {−1, +1}, giving \|σ_±\| = 1. |
| 0 \|σ\| (whole right-hand side) | Scalar | ℝ | Dimensionless | Candidate | Candidate v1 reading: 0_num × \|σ_±\| = 0. The type-consistent form is D(M + N_c) − c² = 0_num, stated in `type-consistent-equation.md` §3. |

## 3. Symbols remaining undefined after v1

The following are recorded as undefined in v1, with the adjudication each requires:

1. **The ellipses entries of N.** Required: the full 3×3 entry list, or confirmation that N is not a 3×3 arithmetic matrix.
2. **⊙ as an arithmetic entry.** Required: a defined scalar value, or confirmation that ⊙ is an annotation only.
3. **The evaluation point (x₀, t₀) for ψ_c.** Required: the point at which the wavefunction value is taken, or removal of ψ from the matrix.
4. **The intended meaning of σ in the diagram**, if it is not the sign selector. Required: the declared meaning; the right-hand side is then rewritten to match.
5. **The role of (3), (6), (9)** — label (v1) or coefficient (variant). Required: adjudication, because the two readings give different equations.
6. **The slash in (²Z/¹Y)** — input separator (v1) or division (variant requiring Y ≠ 0 and a stated quotient meaning).
7. **Units for A, B, C, Z, Y, X** if any physical interpretation is intended. Required: units satisfying [A] = [B] = [C]², or confirmation that the scores remain dimensionless.

## 4. Adjudication summary

Each candidate entry above is proposed for one of three outcomes: **accept** (enters the specification), **amend** (enters with stated changes), or **reject** (remains on record as an explored alternative). No candidate in this register is asserted as the original meaning.
