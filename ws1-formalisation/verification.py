#!/usr/bin/env python3
"""Verification for Q+ Candidate Formalisation v1 (Workstream 1).

Standard library only. Executes every worked evaluation claimed in
candidate-definitions.md and type-consistent-equation.md and asserts
each result. Run: python3 verification.py
"""

import math
import random
from fractions import Fraction

CHECKS = []


def check(name, condition):
    CHECKS.append((name, bool(condition)))
    status = "PASS" if condition else "FAIL"
    print(f"[{status}] {name}")
    assert condition, f"FAILED: {name}"


def close(a, b, tol=1e-9):
    return abs(a - b) <= tol


# --- Section 2: residual and the C^2 = 0 problem ---------------------------

def residual(A, B, C, sigma):
    return A + sigma * B - C * C


check("literal reading: C=3 gives C^2=9, not 0", 3 * 3 == 9 and 3 * 3 != 0)
check("literal reading: only C=0 satisfies C^2=0 (sampled)",
      all(c * c != 0 for c in (-3, -1, 1, 2, 5)) and 0 * 0 == 0)
check("residual example 3+6-3^2 = 0", residual(3, 6, 3, +1) == 0)
check("residual sigma=-1 example 12-3-9 = 0", residual(12, 3, 3, -1) == 0)
check("residual non-equilibrium 3+6-2^2 = 5", residual(3, 6, 2, +1) == 5)

# --- Section 3: Phi mapping -------------------------------------------------

def phi(C, alpha=2, beta=1):
    return alpha * C + beta


def phi_inv(X, alpha=2, beta=1):
    return (X - beta) / alpha


check("Phi1(3) = 7 with alpha=2, beta=1", phi(3) == 7)
check("Phi1 inverse round trip: Phi1^-1(7) = 3", phi_inv(7) == 3)
check("Phi1 round trip holds for sampled values",
      all(phi_inv(phi(c)) == c for c in (-5, -1, 0, 3, 10)))
check("Phi2 many-to-one: 3^2 == (-3)^2 == 9", 3 ** 2 == (-3) ** 2 == 9)

# --- Section 4: weighted conclusion g ---------------------------------------

def g(Z, w_Z, Y, w_Y):
    if w_Z + w_Y == 0:
        return None
    return (w_Z * Z + w_Y * Y) / (w_Z + w_Y)


check("g unequal weights: (3*10+1*4)/4 = 8.5", g(10, 3, 4, 1) == 8.5)
check("g equal weights: (10+4)/2 = 7", g(10, 1, 4, 1) == 7)
check("g scale invariance: weights x5 unchanged", g(10, 5, 4, 5) == 7)
check("g refusal: zero total weight returns None", g(10, 0, 4, 0) is None)
check("g bounded by min/max of inputs (sampled)",
      all(min(z, y) <= g(z, wz, y, wy) <= max(z, y)
          for (z, wz, y, wy) in [(10, 3, 4, 1), (-2, 1, 5, 2), (7, 0.5, 7, 0.5)]))
check("consistency: Phi1(3) == g(10,1,4,1) == 7", phi(3) == g(10, 1, 4, 1) == 7)

# --- Section 5: F, domain guard, typed zeros --------------------------------

def F(A, B, sigma, s=+1):
    v = A + sigma * B
    if v < 0:
        return None
    return s * math.sqrt(v)


check("F(3,6,+1) = 3", F(3, 6, +1) == 3)
check("F result satisfies residual: R(3,6,3) = 0", residual(3, 6, F(3, 6, +1), +1) == 0)
check("F with s=-1 gives -3, residual still 0",
      F(3, 6, +1, s=-1) == -3 and residual(3, 6, -3, +1) == 0)
check("Phi distinguishes root sign: Phi1(-3) = -5", phi(-3) == -5)
check("F domain refusal: A-B = -3 < 0 returns None", F(3, 6, -1) is None)
check("typed zeros are distinct symbols",
      len({"0_num", "[R=0_num]", "0_U", "0_O", "0_L"}) == 5)

# --- Section 6: encodings ----------------------------------------------------

def encode_A(priority, confidence):
    return priority * confidence


def encode_B(intensity, reliability):
    return intensity * reliability


check("E_A projection: 6 x 0.5 = 3", encode_A(6, 0.5) == 3)
check("E_B projection: 8 x 0.75 = 6", encode_B(8, 0.75) == 6)
check("projection many-to-one: 6x0.5 == 3x1.0", encode_A(6, 0.5) == encode_A(3, 1.0))

# --- Section 7: 3-6-9 sequence ------------------------------------------------

def p(n):
    return 1 + ((n - 1) % 3)


def f(n):
    return 3 * p(n)


check("p(1..9) = 1,2,3,1,2,3,1,2,3",
      [p(n) for n in range(1, 10)] == [1, 2, 3, 1, 2, 3, 1, 2, 3])
check("f(1..9) = 3,6,9,3,6,9,3,6,9",
      [f(n) for n in range(1, 10)] == [3, 6, 9, 3, 6, 9, 3, 6, 9])
check("sequence period 3 over n=1..30",
      all(f(n) == f(n + 3) for n in range(1, 28)))

# --- Section 8: matrix K variants and scalar-matrix mapping -------------------

N = 72
check("K entry count 72x72 = 5184", N * N == 5184)

# Row-stochastic ring transition matrix.
K_tr = [[0.0] * N for _ in range(N)]
for i in range(N):
    K_tr[i][(i - 1) % N] = 0.5
    K_tr[i][(i + 1) % N] = 0.5
check("K_tr all entries >= 0", all(v >= 0 for row in K_tr for v in row))
check("K_tr every row sums to 1", all(close(sum(row), 1.0) for row in K_tr))

# Cyclic shift permutation: orthogonal (unitary over R).
P = [[0] * N for _ in range(N)]
for i in range(N):
    P[(i + 1) % N][i] = 1


def matmul(A, B):
    n = len(A)
    return [[sum(A[i][k] * B[k][j] for k in range(n)) for j in range(n)]
            for i in range(n)]


def transpose(A):
    return [list(col) for col in zip(*A)]


PtP = matmul(transpose(P), P)
check("cyclic shift P satisfies P^T P = I_72",
      all(PtP[i][j] == (1 if i == j else 0) for i in range(N) for j in range(N)))

# Hadamard 2x2: orthogonal but not stochastic.
s = 1 / math.sqrt(2)
H = [[s, s], [s, -s]]
HtH = matmul(transpose(H), H)
check("Hadamard H satisfies H^T H = I_2",
      all(close(HtH[i][j], 1.0 if i == j else 0.0) for i in range(2) for j in range(2)))
check("Hadamard H is not stochastic (negative entry)", H[1][1] < 0)


# Embedding E and decoding D.
def E(x, n):
    return [[x if i == j else 0 for j in range(n)] for i in range(n)]


def D(M):
    n = len(M)
    return sum(M[i][i] for i in range(n)) / n


check("D(E(2.5)) = 2.5 for n=3 (trace 7.5)", close(D(E(2.5, 3)), 2.5))
check("D(E(x)) = x for sampled x and n",
      all(close(D(E(x, n)), x) for x in (-4, 0, 1.5, 7) for n in (1, 2, 3, 72)))
M_counter = [[1, 5], [0, 3]]
check("D([[1,5],[0,3]]) = 2", D(M_counter) == 2)
check("E(D(M)) != M counterexample", E(D(M_counter), 2) != M_counter)
check("D many-to-one: traceless addition leaves D unchanged",
      D([[1, 5], [0, 3]]) == D([[2, 5], [0, 2]]))

# --- Section 9: diagram matrices ----------------------------------------------

PHI = (1 + math.sqrt(5)) / 2
check("phi = (1+sqrt(5))/2 approx 1.618034", close(PHI, 1.618034, tol=1e-6))
check("pi approx 3.141593", close(math.pi, 3.141593, tol=1e-6))


def det3(M):
    return (M[0][0] * (M[1][1] * M[2][2] - M[1][2] * M[2][1])
            - M[0][1] * (M[1][0] * M[2][2] - M[1][2] * M[2][0])
            + M[0][2] * (M[1][0] * M[2][1] - M[1][1] * M[2][0]))


def make_M(x, y, z):
    return [[3, 6, 9], [y, z, x], [1, 2, 3]]


check("Row1 - 3*Row3 = 0 vector",
      [make_M(4, 2, 5)[0][j] - 3 * make_M(4, 2, 5)[2][j] for j in range(3)] == [0, 0, 0])

rng = random.Random(20261217)
det_ok = True
null_ok = True
for _ in range(1000):
    x = rng.randint(-50, 50)
    y = rng.randint(-50, 50)
    z = rng.randint(-50, 50)
    M = make_M(x, y, z)
    if det3(M) != 0:
        det_ok = False
    v = [2 * x - 3 * z, 3 * y - x, z - 2 * y]
    Mv = [sum(M[i][j] * v[j] for j in range(3)) for i in range(3)]
    if Mv != [0, 0, 0]:
        null_ok = False
check("det M = 0 for 1000 seeded random integer (x,y,z)", det_ok)
check("M.v = 0 for null vector v=(2x-3z,3y-x,z-2y), 1000 trials", null_ok)

# Exact-fraction determinant check (no floating point involved).
det_frac_ok = True
for _ in range(200):
    x = Fraction(rng.randint(-20, 20), rng.randint(1, 7))
    y = Fraction(rng.randint(-20, 20), rng.randint(1, 7))
    z = Fraction(rng.randint(-20, 20), rng.randint(1, 7))
    if det3(make_M(x, y, z)) != 0:
        det_frac_ok = False
check("det M = 0 exactly for 200 seeded rational (x,y,z)", det_frac_ok)

# Illustrative completion evaluation (candidate-definitions.md section 9.4).
M_ex = make_M(4, 2, 5)
N_c = [[PHI, 0, math.pi], [0, 0, 0], [0.5, 0, 10]]
S = [[M_ex[i][j] + N_c[i][j] for j in range(3)] for i in range(3)]
tr_S = sum(S[i][i] for i in range(3))
check("tr(S) = 21 + phi approx 22.618034", close(tr_S, 21 + PHI) and close(tr_S, 22.618034, tol=1e-6))
D_S = D(S)
check("D(S) approx 7.539345", close(D_S, 7.539345, tol=1e-6))
c_val = math.sqrt(D_S)
check("c = sqrt(D(S)) approx 2.746", close(c_val, 2.746, tol=1e-3))
a_val = D_S - 6
check("a + b = c^2 with b=6 gives a approx 1.539345", close(a_val, 1.539345, tol=1e-6))
check("equilibrium: D(S) - c^2 = 0", close(D_S - c_val ** 2, 0.0))
check("0 * |sigma| = 0 for sigma in {-1,+1}",
      all(0 * abs(sigma) == 0 for sigma in (-1, +1)))

# --- Full-chain evaluation (type-consistent-equation.md section 2.3) ----------

A = encode_A(6, 0.5)
B = encode_B(8, 0.75)
C = F(A, B, +1, s=+1)
X_num = phi(C)
G = g(10, 1, 4, 1)
check("full chain: A=3, B=6, C=3", (A, B, C) == (3, 6, 3))
check("full chain: equilibrium R = 0", residual(A, B, C, +1) == 0)
check("full chain: X_num = 7 and G = 7, consistency holds", X_num == 7 and G == 7)
check("full chain failure mode: sigma=-1 gives 0_U (F None)", F(A, B, -1) is None)
check("full chain failure mode: C=2 gives residual 5, Phi(2)=5",
      residual(A, B, 2, +1) == 5 and phi(2) == 5)

print()
print(f"ALL CHECKS PASSED: {len(CHECKS)} checks, 0 failures")
