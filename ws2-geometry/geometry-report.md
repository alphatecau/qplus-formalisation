# Qplus-Geometry-Model-v1 — Findings

Workstream 2 of the Q+ gap-filling plan. Candidate interpretations by Shannon Gill, for Russell White's adjudication. The original specification is preserved unchanged; nothing here is presented as the original meaning. All checks below are executed and asserted in `geometry_model.py`; full output is in `model-output.txt` (31 asserted checks passed).

## 1. Which mapping satisfies the confirmed orientation

**Ring-major. Sector-major fails.**

Angle convention: standard mathematical angle measured counter-clockwise from east. East (3 o'clock) = 0°, north (12 o'clock) = 90°. Clockwise motion decreases the angle. Spoke *k* (the *k*-th spoke clockwise from east) sits at θ(k) = (−30(k−1)) mod 360.

- Ring-major (r = ⌊(s−1)/12⌋+1, p = ((s−1) mod 12)+1): state 1 → spoke 1, θ = 0° (3 o'clock) ✓; state 10 → spoke 10, θ = 90° (12 o'clock) ✓. Both confirmed anchors satisfied.
- Sector-major (p = ⌊(s−1)/6⌋+1, r = ((s−1) mod 6)+1): state 1 → spoke 1 ✓, but state 10 → spoke 2, θ = 330° (the 4 o'clock spoke), 120° clockwise from north ✗.

The diagram itself agrees with ring-major: the green numbers form six annuli of twelve, each annulus holding 12(b−1)+1 … 12b, numbered clockwise from east within the annulus. That is exactly the ring-major layout. The black partition labels are clock numbers: the label at spoke *k* is ((k+1) mod 12)+1, giving 3 at the east spoke and 12 at the north spoke, as drawn.

Both mappings are bijections onto the 6×12 grid, and state 17 lands at (r=2, p=5) ring-major and (r=5, p=3) sector-major, matching the comparison in the Aegis reply (Q28). The orientation anchors are what separate them, and they select ring-major uniquely.

**Terminology (Aegis Q30), adopted for this model:** geometric partition = angular sector (spoke index 1–12 clockwise from east); partition label = clock number shown in the diagram; state = the information-bearing entity numbered 1–72 per layer; cell = a (radius, partition) grid position; record slot = storage position in an implementation. These are distinct and are not used interchangeably below.

## 2. The 72/96 resolution

The grid is 12 partitions × 8 circles = 96 cells. States occupy radii 1–6 (72 cells, exactly the ring-major image). Radii 7–8 hold the 24 reserved cells and no states, so the 72-fresh-states-per-layer invariant is preserved by construction. Global state IDs follow N = 72(L−1)+s, verified to round-trip for layers 1–10 (L1: 1–72, L2: 73–144, L3: 145–216).

One caveat carried from the Aegis reply (Q27): this treats the eight circles as radial cell positions. The alternative reading — every state accesses the complete geometry dynamically, so circles are not addressable cells — remains open and is listed for adjudication in §7.

## 3. Radii 7 and 8 — options costed

Four candidate assignments were tested against the layer rules (72 fresh states; every state reaches X with a recorded status; pending states carry forward under original criteria; completion permits the next layer; history preserved; reopening allowed; cross-layer connections per relevance and authorisation). All four preserve the 72-state invariant because reserved cells hold no states. They differ in cost and in what they commit Workstream 3 to.

| Option | Radius 7 | Radius 8 | Consistency result | Cost / commitment |
|---|---|---|---|---|
| A (recommended) | Append-only history/version ring: per-partition snapshot of prior-layer state | Layer-transition ring: records completion, triggers next layer only at full 72/72 status coverage | Both verified in code: snapshots are immutable under later changes and reopening; transition does not fire at 71/72 | Low. Matches two author-defined rules directly (history preserved; completion permits generation). No new state semantics. |
| B | Connection-metadata ring: relevance scores and cross-layer links | Authorisation ring: connection permissions per partition | Consistent, provided links are metadata about states, not states themselves | Medium. Commits the connection model (U-003) to a radial encoding before Workstream 1 defines relevance; risks freezing an undefined quantity into the geometry. |
| C | Boundary-condition ring (absorbing/reflecting edge for walks) | Geometric reference ring (angle/partition calibration) | Consistent geometrically; no layer-rule interaction | Medium. Useful only once Workstream 3 fixes a walk; premature as a canonical assignment, harmless as a modelling convention. |
| D | Reserved, no function | Reserved, no function | Consistent trivially | Zero cost now; leaves the 24 cells unexplained and the "8 circles" claim unconnected to the architecture. |

Recommendation: Option A. It is the only option where both radii do work the layer rules already require, and it was verified executable rather than merely asserted.

## 4. Ring-chart rules

**Modulus and layout (matches the diagram).** Modulus 12. State *s* sits at radius r = ⌊(s−1)/12⌋+1, sector p = ((s−1) mod 12)+1, sector 1 at east, sectors increasing clockwise. The diagram's green annuli follow this rule exactly.

**Prime structure (real, and a genuine consequence).** There are 20 primes ≤ 72. Under ring-major, every prime greater than 3 falls in sectors {1, 5, 7, 11} — the mod-12 wheel residues coprime to 12 — with 2 and 3 in sectors 2 and 3 as the standard exceptions. This is asserted in code. If prime marking is wanted, the layout already concentrates primes into four sectors, which makes a marking rule cheap to state and check: mark the 20 primes; equivalently, mark sector ∈ {1,5,7,11} positions that are prime, plus states 2 and 3.

**Prime marking as drawn (mismatch, recorded as a finding).** No visual distinction marks prime states among the green 1–72: prime and composite states are drawn identically. The blue spoke numbers 1–36 are not a prime marking either — the set includes composites (4, 6, 8, 9, …). The label "Primes" therefore has no implemented rule in the artefact as drawn. The candidate rule above is proposed to fill that gap.

**Blue spoke system (decodes exactly).** Three outer circles carry blue numbers 1–36 at the spokes, ring-major by circle: circle *c*, spoke *k* → 12(c−1)+k. The red mark is the alphabet position: 1=A … 26=Z, and 27–36 shown as superscript n−26 (1–9, with 10 shown as 0). Sixteen sampled marks from the image (including 1^A, 13^M, 25^Y, 34^8, 36^0) all decode under this rule; asserted in code.

**Inner lowercase letters (undecided).** Inner spoke positions carry lowercase letters with black superscripts in {3, 6, 9}, and blue 3/6/9 at some positions. The outer system decodes exactly; the inner letter system does not decode uniquely from the image alone. Recorded as undecided rather than fitted — a transcription or the source file would settle it.

## 5. 6936

6936 = 2³ · 3 · 17². Digit sum 24; digital root 6.

Candidate derivations tested:
- **72 × 96 + 24 = 6936** (states × cells + reserved cells). Arithmetically exact and architecturally suggestive.
- Representations of the form 72a + 96b + 24c + 12d = 6936 with small coefficients: 11,160 exist in the searched box (a, b ≤ 100; c, d ≤ 30). The architectural representation is therefore not unique, and selecting it after the fact is not a derivation.
- No derivation from the Time triangle's vertices (2/9, 3/3, 1/6/4+) is stated in the diagram, and those vertex expressions are themselves undefined.

**Verdict:** undefined pending Russell's adjudication. 72·96+24 is recorded as the closest architectural candidate, labelled as a candidate, not a finding.

## 6. The sequence 3, 6, 9, 9, 9

Rules tested against the five terms:
- Digital roots of multiples of 3 (3, 6, 9, 12, 15 → 3, 6, 9, 3, 6): **does not generate it.**
- Digital roots of powers of 3 (→ 3, 9, 9, 9, 9): does not generate it.
- Saturating multiples of 3, aₙ = 3·min(n, 3) → 3, 6, 9, 9, 9: **generates it.**
- Digital roots of 3, 6, 9, 18, 27 → 3, 6, 9, 9, 9: **generates it.**

Two distinct rules fit five terms, so the sequence is underdetermined. Closest simple rule: aₙ = 3·min(n, 3). It predicts 9 for every subsequent term; the rival rule predicts 9 as well (digital roots of 54, 81, … are 9), so the two candidates agree on the continuation but differ in mechanism. Russell's confirmation of the generating rule is required; until then the sequence carries no prediction beyond "9".

## 7. Layer-boundary operator — two variants

**Variant D — discrete completion (substantially author-defined).** A layer completes iff every one of its 72 states has a recorded status (resolved or pending). On completion, the next layer is generated; pending states carry forward under their original evaluation criteria; history is preserved; states may reopen. Verified in code: fires at 72/72 coverage with the correct carry-forward set; does not fire at 71/72. This variant needs no metric and matches the author-defined rules as recorded.

**Variant C — convergence to zero (candidate).** Define d(x, 0) = |x| on an embedded state value x, evolve xₜ = x₀·2⁻ᵗ, and declare the boundary reached when d(xₜ, 0) < ε. For ε = 10⁻⁶ the boundary is reached in 20 steps (asserted). This variant additionally requires: an embedding of states into a metric space, a stated tolerance, and a rule for unresolved information at the tolerance boundary. None is currently defined.

The variants are not equivalent: D is a coverage condition over 72 statuses; C is a convergence condition over a metric quantity. They could be combined (C governs a state's approach to resolution; D governs layer completion), but that combination is itself a candidate requiring adjudication.

## 8. Questions reserved for Russell's adjudication

1. Ring-major satisfies both orientation anchors and matches the diagram's annuli. Confirm ring-major as the canonical state-to-cell mapping?
2. Are the eight circles radial cell positions (96-cell reading), or does every state access the complete geometry dynamically (no addressable cells)? The model adopts the 96-cell reading; the alternative changes what "radius" means in Workstream 3.
3. Radii 7–8: adopt Option A (history ring + transition ring), another option, or reserve both?
4. Prime marking: adopt the candidate rule (mark the 20 primes ≤ 72; sectors {1,5,7,11} plus states 2 and 3), or state the intended rule?
5. Inner lowercase letters and {3,6,9} superscripts: what is the generating rule? A transcription or source file would settle it.
6. 6936: is there a derivation (from the Time triangle's vertices, or elsewhere), and what are its units? The candidate 72·96+24 is recorded but not unique.
7. 3, 6, 9, 9, 9: confirm the generating rule — saturating multiples of 3 (aₙ = 3·min(n,3)), or another?
8. Layer boundary: Variant D alone, Variant C alone, or C-within-D? If C is involved, what is the metric embedding and tolerance?

## Reproduction

`python3 geometry_model.py` (Python 3, standard library only) prints the consistency report and exits 0 only if every asserted check passes. `model-output.txt` holds the captured output. `SHA256SUMS.txt` hashes all deliverable files.
