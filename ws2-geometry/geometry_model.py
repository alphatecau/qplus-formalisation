#!/usr/bin/env python3
"""Qplus-Geometry-Model-v1 — Workstream 2 candidate model (Shannon Gill).

Stdlib only. Every check printed is also asserted; the script exits non-zero
if any asserted check fails. Candidate interpretations are Shannon's, for
Russell White's adjudication. Nothing here is presented as the original
specification.

Angle convention (stated explicitly):
  Standard mathematical angle theta, measured counter-clockwise from east.
  East (3 o'clock) = 0 degrees. North (12 o'clock) = 90 degrees.
  Clockwise motion decreases theta. Spoke k (k = 1..12) is the k-th spoke
  clockwise from east, so theta(k) = (-30 * (k - 1)) mod 360.
  Spoke 1 -> 0 deg (3 o'clock). Spoke 10 -> 90 deg (12 o'clock).
  The diagram's black partition labels are clock numbers: partition label
  at spoke k is ((k + 1) mod 12) + 1  (spoke 1 -> 3, spoke 10 -> 12).
"""

from math import floor

STATES = range(1, 73)
PARTITIONS = 12
CIRCLES = 8
ACTIVE_RADII = 6

results = []


def check(name, condition, detail=""):
    results.append((name, bool(condition), detail))
    assert condition, f"FAILED: {name} {detail}"
    return condition


def note(name, detail):
    results.append((name, None, detail))


# ---------------------------------------------------------------- mappings
def ring_major(s):
    """r = floor((s-1)/12)+1, p = ((s-1) mod 12)+1."""
    return (s - 1) // 12 + 1, (s - 1) % 12 + 1


def sector_major(s):
    """p = floor((s-1)/6)+1, r = ((s-1) mod 6)+1."""
    return (s - 1) % 6 + 1, (s - 1) // 6 + 1  # returns (r, p)


def spoke_angle_deg(k):
    return (-30 * (k - 1)) % 360


def partition_label(k):
    return (k + 1) % 12 + 1


def orientation_ok(mapping):
    """Confirmed orientation: state 1 at 3 o'clock (0 deg),
    state 10 at 12 o'clock (90 deg), numbering clockwise."""
    _, p1 = mapping(1)
    _, p10 = mapping(10)
    return spoke_angle_deg(p1) == 0 and spoke_angle_deg(p10) == 90


check("ring-major is a bijection onto 6 radii x 12 partitions",
      sorted(ring_major(s) for s in STATES) ==
      sorted((r, p) for r in range(1, 7) for p in range(1, 13)))
check("sector-major is a bijection onto 6 radii x 12 partitions",
      sorted(sector_major(s) for s in STATES) ==
      sorted((r, p) for r in range(1, 7) for p in range(1, 13)))
check("ring-major satisfies confirmed orientation (s=1 east, s=10 north)",
      orientation_ok(ring_major),
      f"s=1 spoke {ring_major(1)[1]} angle {spoke_angle_deg(ring_major(1)[1])}, "
      f"s=10 spoke {ring_major(10)[1]} angle {spoke_angle_deg(ring_major(10)[1])}")
check("sector-major fails confirmed orientation at s=10",
      not orientation_ok(sector_major),
      f"s=10 spoke {sector_major(10)[1]} angle {spoke_angle_deg(sector_major(10)[1])} "
      f"(the 4 o'clock spoke, 120 deg clockwise from north)")
check("partition labels are clock numbers (spoke1->3, spoke10->12)",
      partition_label(1) == 3 and partition_label(10) == 12 and
      partition_label(11) == 1 and partition_label(12) == 2)
check("state 17: ring-major (r=2,p=5), sector-major (r=5,p=3) as in Aegis Q28",
      ring_major(17) == (2, 5) and sector_major(17) == (5, 3))

# Diagram observation: the green numbers form six annuli of twelve, numbered
# clockwise from east within each annulus (band b holds 12(b-1)+1 .. 12b).
# That is exactly ring-major with p = sector clockwise from east.
def diagram_green_state(band, sector):
    return 12 * (band - 1) + sector


check("diagram green annuli match ring-major exactly",
      all(diagram_green_state(*ring_major(s)) == s for s in STATES))

# ---------------------------------------------------------------- 96 grid
cells = [(r, p) for r in range(1, CIRCLES + 1) for p in range(1, 13)]
active = [c for c in cells if c[0] <= ACTIVE_RADII]
reserved = [c for c in cells if c[0] > ACTIVE_RADII]
check("96-cell grid: 12 x 8 = 96", len(cells) == 96)
check("72 active cells on radii 1-6", len(active) == 72)
check("24 reserved cells on radii 7-8", len(reserved) == 24)
check("active cells are exactly the ring-major image",
      sorted(active) == sorted(ring_major(s) for s in STATES))

# ------------------------------------------------------------- global IDs
def global_id(layer, s):
    return 72 * (layer - 1) + s


def split_id(n):
    return (n - 1) // 72 + 1, (n - 1) % 72 + 1


check("global ID N=72(L-1)+s round-trips for layers 1..10",
      all(split_id(global_id(L, s)) == (L, s)
          for L in range(1, 11) for s in STATES))
check("layer ranges: L1 1-72, L2 73-144, L3 145-216",
      (global_id(1, 1), global_id(1, 72)) == (1, 72) and
      (global_id(2, 1), global_id(2, 72)) == (73, 144) and
      (global_id(3, 1), global_id(3, 72)) == (145, 216))

# ------------------------------------------------------- radii 7-8 options
# Layer rules (Aegis Q45): 72 fresh states per layer; every state reaches X
# and records a result or status; unresolved may carry forward under original
# criteria; completion permits next layer; history preserved; states may
# reopen; cross-layer connections per relevance and authorisation.
class Layer:
    def __init__(self, number):
        self.number = number
        self.status = {}          # s -> "resolved" | "pending"
        self.history = []         # append-only snapshots (radius 7 candidate)
        self.boundary_log = []    # radius 8 candidate records

    def record(self, s, status):
        assert s in STATES and status in ("resolved", "pending")
        self.status[s] = status

    def complete(self):
        return len(self.status) == 72

    def snapshot(self):
        self.history.append(dict(self.status))

    def reopen(self, s):
        # Reopening reads history; it must not mutate it.
        before = [dict(h) for h in self.history]
        _ = self.history[-1].get(s) if self.history else None
        assert self.history == before


def radius7_history_consistent():
    """Radius 7 as append-only history/version ring."""
    lay = Layer(1)
    for s in STATES:
        lay.record(s, "resolved" if s % 3 else "pending")
    lay.snapshot()
    snap = dict(lay.history[0])
    lay.record(3, "resolved")          # later change
    lay.reopen(3)
    return lay.history[0] == snap and len(lay.history) == 1  # history intact


def radius8_transition_consistent():
    """Radius 8 as layer-transition ring: fires only on completion."""
    lay = Layer(1)
    for s in range(1, 72):
        lay.record(s, "pending")
    fired_early = lay.complete()
    lay.record(72, "resolved")
    return (not fired_early) and lay.complete()


def radius78_state_count_invariant():
    """Reserved radii hold no states: 72 fresh states per layer regardless."""
    return len(active) == 72 and len(reserved) == 24 and \
        all(r > 6 for r, _ in reserved)


def carry_forward_consistent():
    """Pending states carry forward; resolved states do not need to."""
    lay = Layer(1)
    for s in STATES:
        lay.record(s, "pending" if s % 4 == 0 else "resolved")
    carried = [s for s, st in lay.status.items() if st == "pending"]
    return lay.complete() and carried == [s for s in STATES if s % 4 == 0]


check("radius 7 candidate (append-only history) is consistent with layer rules",
      radius7_history_consistent())
check("radius 8 candidate (transition on completion only) is consistent",
      radius8_transition_consistent())
check("radii 7-8 hold no states; 72-per-layer invariant preserved",
      radius78_state_count_invariant())
check("carry-forward of pending states is consistent with completion rule",
      carry_forward_consistent())
note("radii 7-8 alternatives",
     "connection-metadata ring and boundary-condition ring also preserve the "
     "72-state invariant; they differ in what Workstream 3's walk would use "
     "them for. Costed in geometry-report.md.")

# ------------------------------------------------------------- ring rules
def is_prime(n):
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True


primes_72 = [s for s in STATES if is_prime(s)]
check("20 primes in 1..72", len(primes_72) == 20, str(primes_72))
prime_sectors = sorted({ring_major(s)[1] for s in primes_72 if s > 3})
check("all primes > 3 fall in sectors {1,5,7,11} under ring-major (mod-12 wheel)",
      prime_sectors == [1, 5, 7, 11], str(prime_sectors))
check("primes 2 and 3 sit in sectors 2 and 3 (the mod-6 exceptions)",
      ring_major(2)[1] == 2 and ring_major(3)[1] == 3)

# Blue spoke numbers in the diagram: 1..36 on three outer circles,
# ring-major by circle (circle c, spoke k -> 12(c-1)+k), red letter =
# alphabet position, numbers 27..36 shown as superscript n-26 (10 shown 0).
def blue_number(circle, spoke):
    return 12 * (circle - 1) + spoke


def blue_mark(n):
    if n <= 26:
        return chr(64 + n)
    return str((n - 26) % 10)


observed_blue = {  # transcribed from the diagram image
    (1, 1): "A", (1, 2): "B", (1, 4): "D", (1, 10): "J", (1, 12): "L",
    (2, 1): "M", (2, 2): "N", (2, 4): "P", (2, 10): "V", (2, 12): "X",
    (3, 1): "Y", (3, 2): "Z", (3, 3): "1", (3, 4): "2", (3, 10): "8",
    (3, 12): "0",
}
check("blue spoke-number/letter system decodes exactly (16 sampled marks)",
      all(blue_mark(blue_number(c, k)) == m
          for (c, k), m in observed_blue.items()))
check("blue set 1..36 is not the prime set (composites present, e.g. 4, 6, 8, 9)",
      any(not is_prime(blue_number(c, k))
          for c in (1, 2, 3) for k in range(1, 13)))
note("prime marking in diagram",
     "No visual distinction marks prime states among the green 1..72, and the "
     "blue 1..36 spoke system is not a prime marking. The label 'Primes' has "
     "no implemented rule in the artefact as drawn. Candidate rule proposed: "
     "mark the 20 primes <= 72; under ring-major they occupy sectors "
     "{1,5,7,11} plus 2 and 3.")
note("inner lowercase letters",
     "Inner spoke positions carry lowercase letters with black superscripts "
     "in {3,6,9} and blue 3/6/9 at some positions. The outer blue/letter "
     "system decodes exactly; the inner letter system does not decode "
     "uniquely from the image alone and is recorded as undecided.")

# ------------------------------------------------------------------ 6936
def factorise(n):
    out, d = {}, 2
    while d * d <= n:
        while n % d == 0:
            out[d] = out.get(d, 0) + 1
            n //= d
        d += 1
    if n > 1:
        out[n] = out.get(n, 0) + 1
    return out


check("6936 = 2^3 x 3 x 17^2", factorise(6936) == {2: 3, 3: 1, 17: 2})
check("6936 digit sum = 24, digital root 6",
      sum(int(c) for c in "6936") == 24)
check("candidate: 6936 = 72 x 96 + 24 (states x cells + reserved cells)",
      72 * 96 + 24 == 6936)
# Non-uniqueness: count small-coefficient representations a*72 + b*96 + c*24
# + d*12 = 6936 with a,b in 0..100, c,d in 0..30. Many exist -> post hoc.
reps = [(a, b, c, d)
        for a in range(0, 101) for b in range(0, 101)
        for c in range(0, 31) for d in range(0, 31)
        if 72 * a + 96 * b + 24 * c + 12 * d == 6936]
check("6936 has many small architectural representations (not unique)",
      len(reps) > 50, f"{len(reps)} representations in the searched box")
note("6936 verdict",
     "72x96+24 is the closest architectural candidate, but the representation "
     "is not unique and no derivation from the Time triangle's vertices is "
     "stated. Classified undefined pending Russell's adjudication.")

# ------------------------------------------------------------- 3,6,9,9,9
seq = [3, 6, 9, 9, 9]
def digital_root(n):
    return 9 if n % 9 == 0 else n % 9

candidates = {
    "saturating multiples of 3: 3*min(n,3)":
        [3 * min(n, 3) for n in range(1, 6)],
    "digital roots of 3,6,9,18,27":
        [digital_root(x) for x in (3, 6, 9, 18, 27)],
    "digital roots of multiples of 3 (3,6,9,12,15)":
        [digital_root(3 * n) for n in range(1, 6)],
    "digital roots of powers of 3":
        [digital_root(3 ** n) for n in range(1, 6)],
}
fitting = [name for name, v in candidates.items() if v == seq]
check("at least two distinct rules generate 3,6,9,9,9 (underdetermined)",
      len(fitting) >= 2, "; ".join(fitting))
check("plain multiples-of-3 digital-root cycle does NOT generate it",
      candidates["digital roots of multiples of 3 (3,6,9,12,15)"] != seq)
note("3,6,9,9,9 verdict",
     "Closest simple rule: a_n = 3*min(n,3) (saturating multiples of 3). "
     "Not unique across five terms; needs Russell's confirmation.")

# ------------------------------------------------------- boundary operator
def discrete_boundary(status):
    """Variant D (author-defined substantially): complete iff every state
    has a recorded status; pending states carry forward."""
    if len(status) != 72:
        return False, []
    return True, [s for s, st in sorted(status.items()) if st == "pending"]


full = {s: ("pending" if s % 5 == 0 else "resolved") for s in STATES}
done, carried = discrete_boundary(full)
partial = {s: "resolved" for s in range(1, 72)}
done_p, _ = discrete_boundary(partial)
check("discrete boundary: fires on full status coverage, carries pending",
      done and carried == [s for s in STATES if s % 5 == 0])
check("discrete boundary: does not fire at 71/72 coverage", not done_p)


def continuous_boundary(eps=1e-6, x0=1.0):
    """Variant C (candidate): d(x,0)=|x|, x_t = x0 * 2^-t; boundary reached
    when d(x_t,0) < eps. Returns the step count."""
    x, t = x0, 0
    while abs(x) >= eps:
        x *= 0.5
        t += 1
    return t


steps = continuous_boundary()
check("continuous boundary: x_t=2^-t reaches eps=1e-6 in 20 steps",
      steps == 20, f"steps={steps}")
note("boundary variants",
     "Variant D needs no metric and matches the author-defined rules. "
     "Variant C additionally requires an embedding of states into a metric "
     "space and a tolerance; neither is currently defined. The two variants "
     "are not equivalent: D is a coverage condition, C is a convergence "
     "condition.")

# ------------------------------------------------------------------ report
print("Qplus-Geometry-Model-v1 — consistency report")
print("=" * 60)
for name, ok, detail in results:
    tag = "PASS" if ok else ("NOTE" if ok is None else "FAIL")
    line = f"[{tag}] {name}"
    if detail:
        line += f" — {detail}"
    print(line)
print("=" * 60)
passed = sum(1 for _, ok, _ in results if ok)
print(f"{passed} asserted checks passed, "
      f"{sum(1 for _, ok, _ in results if ok is None)} notes recorded.")
print()
print("Mapping table (s, ring-major (r,p), sector-major (r,p), angle deg):")
for s in (1, 2, 3, 10, 12, 13, 17, 25, 36, 72):
    print(f"  s={s:2d}  ring{ring_major(s)}  sector{sector_major(s)}  "
          f"ring-angle={spoke_angle_deg(ring_major(s)[1]):3d}  "
          f"sector-angle={spoke_angle_deg(sector_major(s)[1]):3d}")
print()
print(f"Primes <= 72 ({len(primes_72)}): {primes_72}")
print(f"Prime sectors (primes > 3): {prime_sectors}")
print(f"6936 factorisation: {factorise(6936)}; "
      f"representations in search box: {len(reps)}")
print(f"3,6,9,9,9 fitting rules: {fitting}")
