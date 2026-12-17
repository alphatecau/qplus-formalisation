#!/usr/bin/env python3
"""Q+ Working Model v1.0 — integrated mathematical model (Shannon M. Gill).

A complete, executable mathematical model built from the Q+ diagram and
equation. Every symbol that the source material left undefined is given
exactly one definition here; definitions adopted where the original was
silent are marked MODEL ASSUMPTION in MODEL-SPEC.md and are not presented
as the original specification. The original material is preserved in the
workstream directories (ws1..ws4) and remains distinguishable from this
model.

Architecture (see MODEL-SPEC.md for the full specification):

  * State space: 72 states per layer, ring-major geometry
    (radius r = 1..6, partition p = 1..12), 96-cell grid with radii
    7-8 as record rings (history + layer transition), periodic boundary.
  * Residue structure: digital root dr(s) in 1..9. Unit sector
    U = {1,2,4,5,7,8} (48 states), 3-6-9 sector S369 = {3,6,9}
    (24 states). Doubling operator D (x2 on the Z9 component via CRT)
    preserves each sector; sector-coupling operator Gamma (index
    shift +2) moves mass between sectors. Prime states: the 20 primes
    <= 72, carrying a defined phase coupling.
  * Dynamics: coined quantum walk on C^72 (x) C^3 with Fourier coin,
    conditional shift, sector coupling U_Gamma(theta) with the
    saturating 3,6,9,9,9 ramp, and prime phase U_P(phi). Classical
    counterpart: Markov chain on the same geometry.
  * Equation: residual R = A + sigma*B - C^2 with sector selector
    sigma in {-1,+1}; consequence C relaxes to sqrt(A + sigma*B)
    when attainable; conclusion X = (Phi(C), status) with
    Phi(C) = alpha*C + beta and consistency against the weighted
    evidence mean g(Z, Y). Typed zeros: 0_num, [R = 0_num], 0_U,
    0_O, 0_L.
  * Entropy: Shannon entropy of the position distribution and von
    Neumann entropy of the reduced coin state; arrow of time stated
    as entropy production under dephasing (monotone) versus closed
    unitary evolution (not monotone — reported honestly).
  * Constants: pi and phi exact; diagram values 3.14 / 4.15 replaced
    by exact model constants. Time 6936 adopted as the grand-cycle
    period T = 72*96 + 24 steps. 36^0 adopted as cycle closure:
    superscript s(n) = (n-26) mod 10, 0 = completion/reset event.

Standard library + NumPy only. Deterministic; seed recorded.
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field

import numpy as np

SEED = 20261218
N_PARTITIONS = 12
N_RADII = 6
N_STATES = 72
N_COIN = 3
DIM = N_STATES * N_COIN  # 216
START_POS = 30           # state 31 (radius 3, partition 7), 0-based index
ORIGIN_STATE = START_POS + 1   # 0_O: origin state (canonical initial state, state 31)

PHI = (1.0 + math.sqrt(5.0)) / 2.0
T_GRAND_CYCLE = 72 * 96 + 24        # 6936 model steps (adopted definition)
LAMBDA_CUTOFF = 10.0                # finite replacement for the diagram's infinity entry
PSI_C = 1.0 / math.sqrt(3.0)        # Re psi at origin of canonical initial state
THETA_MAX = 0.5                     # sector-coupling strength (radians)
PHI_PRIME = math.pi / 3.0           # prime phase (radians)
ETA = 0.25                          # consequence relaxation rate


# ------------------------------------------------------------------ geometry
def ring_major(s: int) -> tuple[int, int]:
    """State s (1..72) -> (radius 1..6, partition 1..12)."""
    if not 1 <= s <= 72:
        raise ValueError(s)
    return (s - 1) // 12 + 1, (s - 1) % 12 + 1


def pos_to_rp(pos: int) -> tuple[int, int]:
    return divmod(pos, N_PARTITIONS)


def rp_to_pos(r0: int, p0: int) -> int:
    return r0 * N_PARTITIONS + p0


def spoke_angle_deg(k: int) -> int:
    return (-30 * (k - 1)) % 360


def graph_distance(a: int, b: int) -> int:
    ra, pa = pos_to_rp(a)
    rb, pb = pos_to_rp(b)
    dp = min((pa - pb) % 12, (pb - pa) % 12)
    dr = min((ra - rb) % 6, (rb - ra) % 6)
    return dp + dr


def global_id(layer: int, s: int) -> int:
    return 72 * (layer - 1) + s


# ------------------------------------------------------------------ residues
def digital_root(n: int) -> int:
    """dr(n) = 1 + ((n-1) mod 9), in 1..9 (9 written for residue 0)."""
    return 1 + ((n - 1) % 9)


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True


PRIMES_72 = [s for s in range(1, 73) if is_prime(s)]
SECTOR_369 = [s for s in range(1, 73) if digital_root(s) in (3, 6, 9)]
SECTOR_UNIT = [s for s in range(1, 73) if digital_root(s) not in (3, 6, 9)]
PRIME_MASK = np.array([is_prime(s) for s in range(1, 73)])
SECTOR369_MASK = np.array([digital_root(s) in (3, 6, 9) for s in range(1, 73)])


def letter_value(letter: str) -> int:
    """Adopted letter-value map: lambda(L) = dr(alphabet position)."""
    if len(letter) != 1 or not letter.isalpha():
        raise ValueError(letter)
    return digital_root(ord(letter.upper()) - 64)


def blue_mark(n: int) -> str:
    """Blue spoke register: 1..26 -> A..Z; 27..36 -> (n-26) mod 10."""
    if not 1 <= n <= 36:
        raise ValueError(n)
    return chr(64 + n) if n <= 26 else str((n - 26) % 10)


def superscript_36(n: int) -> int:
    """Adopted 36^0 rule: s(n) = (n-26) mod 10 for n in 27..36; 0 = closure."""
    if not 27 <= n <= 36:
        raise ValueError(n)
    return (n - 26) % 10


def is_cycle_closure(n: int) -> bool:
    """The 0 at 36 denotes blue-cycle completion (reset event 0_L trigger)."""
    return n % 36 == 0


# ------------------------------------------------------------------ sequences
def seq_position(n: int) -> int:
    return 1 + ((n - 1) % 3)


def seq_value(n: int) -> int:
    return 3 * seq_position(n)


def saturating_369(n: int) -> int:
    """Adopted rule for 3,6,9,9,9: a_n = 3*min(n,3)."""
    return 3 * min(n, 3)


def coupling_ramp(step: int) -> float:
    """kappa_step = a_step/9 in {1/3, 2/3, 1, 1, ...} (step >= 1)."""
    return saturating_369(step) / 9.0


def grand_cycle_phase(t: int) -> int:
    return t % T_GRAND_CYCLE


# ------------------------------------------------------------------ equation
def residual(a: float, b: float, c: float, sigma: int) -> float:
    if sigma not in (-1, 1):
        raise ValueError(sigma)
    return a + sigma * b - c * c


def consequence_target(a: float, b: float, sigma: int) -> tuple[float, bool]:
    """C* = sqrt(A + sigma B); attainable iff A + sigma B >= 0."""
    v = a + sigma * b
    return (math.sqrt(v), True) if v >= 0 else (0.0, False)


def phi_map(c: float, alpha: float = 1.0, beta: float = 0.0) -> float:
    """Phi: consequence -> conclusion. Canonical alpha=1, beta=0."""
    if alpha == 0:
        raise ValueError("alpha must be non-zero (Phi must be invertible)")
    return alpha * c + beta


def weighted_g(z: float, wz: float, y: float, wy: float) -> float:
    if wz < 0 or wy < 0 or wz + wy <= 0:
        raise ValueError("weights must be non-negative with positive sum")
    return (wz * z + wy * y) / (wz + wy)


@dataclass
class Conclusion:
    x_num: float | None
    status: str            # "Recorded" | "Carried" | "0_U"
    residual_value: float | None
    consistent: bool | None
    c_value: float | None = None      # consequence after this step (recorded)
    root_sign: int | None = None      # recorded sign of C (+1/-1), None if C=0


def evaluate(a: float, b: float, sigma: int, z: float, wz: float,
             y: float, wy: float, c_prev: float = 0.0,
             eta: float = ETA, alpha: float = 1.0, beta: float = 0.0,
             tol: float = 1e-9) -> Conclusion:
    """One model evaluation step: relax C toward C*, form X = (Phi(C), status)."""
    target, attainable = consequence_target(a, b, sigma)
    if not attainable:
        # No real equilibrium: C decays toward 0 and the reported residual
        # is the true R(A,B,C) at the decayed C (floor A+sigmaB as C->0).
        c = c_prev * (1 - eta)
        return Conclusion(None, "0_U", residual(a, b, c, sigma), None,
                          c_value=c, root_sign=(1 if c > 0 else (-1 if c < 0 else None)))
    c = c_prev + eta * (target - c_prev)
    r = residual(a, b, c, sigma)
    x_num = phi_map(c, alpha, beta)
    sign = 1 if c > 0 else (-1 if c < 0 else None)
    try:
        g = weighted_g(z, wz, y, wy)
        consistent = abs(x_num - g) <= max(tol, 1e-9)
    except ValueError:
        return Conclusion(None, "0_U", r, None, c_value=c, root_sign=sign)
    status = "Recorded" if abs(r) <= tol else "Carried"
    return Conclusion(x_num, status, r, consistent, c_value=c, root_sign=sign)


def relax_series(a: float, b: float, sigma: int, steps: int,
                 c0: float = 0.0, eta: float = ETA):
    """Constant-drive relaxation: returns (C_t list, R_t list)."""
    target, attainable = consequence_target(a, b, sigma)
    cs, rs = [c0], [residual(a, b, c0, sigma)]
    c = c0
    for _ in range(steps):
        c = c + eta * (target - c) if attainable else c * (1 - eta)
        cs.append(c)
        rs.append(residual(a, b, c, sigma))
    return cs, rs


# ------------------------------------------------------------------ matrices K, M, N
def k_adjacency() -> np.ndarray:
    """K_adj: torus adjacency (partition +-1, radius +-1), degree 4."""
    K = np.zeros((72, 72))
    for pos in range(72):
        r0, p0 = pos_to_rp(pos)
        for dr, dp in ((0, 1), (0, -1), (1, 0), (-1, 0)):
            K[pos, rp_to_pos((r0 + dr) % 6, (p0 + dp) % 12)] = 1.0
    return K


def k_transition() -> np.ndarray:
    """K_tr: row-stochastic transition matrix K_adj / 4."""
    return k_adjacency() / 4.0


def k_relevance(ell: float = 2.0) -> np.ndarray:
    """K_rel(i,j) = exp(-d(i,j)/ell), graph distance d on the torus."""
    K = np.zeros((72, 72))
    for i in range(72):
        for j in range(72):
            K[i, j] = math.exp(-graph_distance(i, j) / ell)
    return K


def u_k(coin: np.ndarray | None = None) -> np.ndarray:
    """U_K: unitary variant of K — the walk unitary U_walk = S(I (x) C) on
    C^216. Distinct from K_tr (stochastic): U_K has negative/complex
    entries and preserves norms; K_tr preserves probability mass."""
    return walk_unitary(coin)


def embed_scalar(x: float, n: int) -> np.ndarray:
    return x * np.eye(n)


def decode_matrix(M: np.ndarray) -> float:
    return float(np.trace(M) / M.shape[0])


def diagram_M(x: float, y: float, z: float) -> np.ndarray:
    return np.array([[3.0, 6.0, 9.0], [y, z, x], [1.0, 2.0, 3.0]])


def diagram_N(psi_c: float = PSI_C, lam: float = LAMBDA_CUTOFF) -> np.ndarray:
    """Adopted completion N_c: centre (odot) = 0 origin entry; infinity
    replaced by finite cutoff Lambda; ellipsis entries 0 (stated completion)."""
    return np.array([[PHI, 0.0, math.pi],
                     [0.0, 0.0, 0.0],
                     [psi_c, 0.0, lam]])


# ------------------------------------------------------------------ operators
def fourier_coin() -> np.ndarray:
    w = np.exp(2j * np.pi / 3)
    return np.array([[1, 1, 1], [1, w, w ** 2], [1, w ** 2, w]],
                    dtype=complex) / np.sqrt(3)


def grover_coin() -> np.ndarray:
    return (2.0 / 3.0) * np.ones((3, 3), dtype=complex) - np.eye(3)


def shift_target(pos: int, coin: int) -> int:
    r0, p0 = pos_to_rp(pos)
    if coin == 0:
        return rp_to_pos(r0, (p0 + 1) % 12)
    if coin == 1:
        return rp_to_pos((r0 + 1) % 6, p0)
    if coin == 2:
        return rp_to_pos(r0, (p0 - 1) % 12)
    raise ValueError(coin)


def shift_permutation() -> np.ndarray:
    perm = np.empty(DIM, dtype=int)
    for pos in range(72):
        for coin in range(3):
            perm[pos * 3 + coin] = shift_target(pos, coin) * 3 + coin
    return perm


def _crt(a8: int, b9: int) -> int:
    """Unique x in 0..71 with x%8=a8, x%9=b9."""
    for x in range(72):
        if x % 8 == a8 and x % 9 == b9:
            return x
    raise AssertionError


def doubling_permutation() -> np.ndarray:
    """D: x2 on the Z9 residue component (CRT), identity on Z8.

    Residue of state s is s mod 9 (0 written as digital root 9), so the
    CRT components are taken on x = s mod 72: x%9 is the residue and
    x%8 the complementary component. Doubling maps residue b -> 2b mod 9,
    which preserves the unit sector {1,2,4,5,7,8} and the 3-6-9 sector
    {3,6,0} separately."""
    perm = np.empty(72, dtype=int)
    for i in range(72):
        x = (i + 1) % 72
        x2 = _crt(x % 8, (2 * (x % 9)) % 9)
        s2 = x2 if x2 != 0 else 72
        perm[i] = s2 - 1
    return perm


def gamma_permutation() -> np.ndarray:
    """Gamma: index shift +2 on Z72; digital root shifts +2 mod 9."""
    return np.array([(i + 2) % 72 for i in range(72)])


def _perm_matrix(perm: np.ndarray) -> np.ndarray:
    n = len(perm)
    P = np.zeros((n, n), dtype=complex)
    P[perm, np.arange(n)] = 1.0
    return P


def _expm_hermitian(H: np.ndarray, theta: float) -> np.ndarray:
    w, V = np.linalg.eigh(H)
    return (V * np.exp(1j * theta * w)) @ V.conj().T


def coupling_unitary(theta: float) -> np.ndarray:
    """U_Gamma(theta) = exp(i theta H_Gamma) (x) I_coin, H=(Gamma+Gamma^dag)/2."""
    G = _perm_matrix(gamma_permutation())
    H = (G + G.conj().T) / 2.0
    return np.kron(_expm_hermitian(H, theta), np.eye(3))


def prime_phase_unitary(phi: float = PHI_PRIME,
                        mask: np.ndarray | None = None) -> np.ndarray:
    m = PRIME_MASK if mask is None else mask
    d = np.where(m, np.exp(1j * phi), 1.0).astype(complex)
    return np.kron(np.diag(d), np.eye(3))


def walk_unitary(coin: np.ndarray | None = None) -> np.ndarray:
    """U_walk = S (I_72 (x) C)."""
    C = fourier_coin() if coin is None else coin
    S = _perm_matrix(shift_permutation())
    return S @ np.kron(np.eye(72), C)


def step_unitary(step: int, theta_max: float = THETA_MAX,
                 phi: float = PHI_PRIME, coin: np.ndarray | None = None,
                 coupling: bool = True, prime: bool = True) -> np.ndarray:
    """Full model step: U_P(phi) U_Gamma(theta_step) U_walk."""
    U = walk_unitary(coin)
    if coupling:
        U = coupling_unitary(theta_max * coupling_ramp(step)) @ U
    if prime:
        U = prime_phase_unitary(phi) @ U
    return U


# ------------------------------------------------------------------ evolution
def initial_state(coin_vec: np.ndarray | None = None,
                  start_pos: int = START_POS) -> np.ndarray:
    cv = (np.array([1, 1, 1], dtype=complex) / np.sqrt(3)
          if coin_vec is None else np.asarray(coin_vec, dtype=complex))
    if np.linalg.norm(cv) == 0:
        raise ValueError("coin vector must be non-zero")
    psi = np.zeros(DIM, dtype=complex)
    psi[start_pos * 3:start_pos * 3 + 3] = cv
    return psi / np.linalg.norm(psi)


def position_distribution(psi: np.ndarray) -> np.ndarray:
    return np.sum(np.abs(psi.reshape(72, 3)) ** 2, axis=1)


def run_quantum(steps: int = 100, coupling: bool = True, prime: bool = True,
                theta_max: float = THETA_MAX, phi: float = PHI_PRIME,
                coin: np.ndarray | None = None,
                coin_vec: np.ndarray | None = None):
    """Returns (dists, psis): position distributions and states per step."""
    psi = initial_state(coin_vec)
    dists = [position_distribution(psi)]
    psis = [psi.copy()]
    U_cache: dict[int, np.ndarray] = {}
    for t in range(1, steps + 1):
        key = min(t, 3)  # ramp saturates at step 3
        if key not in U_cache:
            U_cache[key] = step_unitary(t, theta_max, phi, coin,
                                        coupling, prime)
        psi = U_cache[key] @ psi
        dists.append(position_distribution(psi))
        psis.append(psi.copy())
    return np.array(dists), psis


def classical_transition() -> np.ndarray:
    T = np.zeros((72, 72))
    for pos in range(72):
        for coin in range(3):
            T[pos, shift_target(pos, coin)] += 1.0 / 3.0
    return T


def run_classical(steps: int = 100, coupling_q: float = 0.0):
    """Classical walk; coupling_q>0 mixes the Gamma shift each step."""
    T = classical_transition()
    G = _perm_matrix(gamma_permutation()).real
    p = np.zeros(72)
    p[START_POS] = 1.0
    dists = [p.copy()]
    for _ in range(steps):
        p = p @ T
        if coupling_q > 0:
            p = (1 - coupling_q) * p + coupling_q * (G @ p)
        dists.append(p.copy())
    return np.array(dists)


# ------------------------------------------------------------------ metrics
def shannon_entropy(p: np.ndarray) -> float:
    p = np.asarray(p, dtype=float)
    nz = p[p > 0]
    return float(-np.sum(nz * np.log2(nz)))


def reduced_coin_entropy(psi: np.ndarray) -> float:
    """Von Neumann entropy (bits) of the reduced coin state."""
    M = psi.reshape(72, 3)
    rho = M.conj().T @ M
    ev = np.linalg.eigvalsh(rho).real
    ev = ev[ev > 1e-15]
    return float(-np.sum(ev * np.log2(ev)))


def sector_mass(dists: np.ndarray, mask: np.ndarray | None = None) -> np.ndarray:
    m = SECTOR369_MASK if mask is None else mask
    return dists @ m.astype(float)


def participation_ratio(dists: np.ndarray) -> np.ndarray:
    return 1.0 / np.sum(dists ** 2, axis=1)


DIST_FROM_START = np.array([graph_distance(p, START_POS) for p in range(72)],
                           dtype=float)


def msd(dists: np.ndarray) -> np.ndarray:
    return dists @ (DIST_FROM_START ** 2)


def fit_exponent(times, values) -> tuple[float, float]:
    x = np.log(np.asarray(times, dtype=float))
    y = np.log(np.asarray(values, dtype=float))
    A = np.vstack([x, np.ones_like(x)]).T
    coef, *_ = np.linalg.lstsq(A, y, rcond=None)
    yhat = coef[0] * x + coef[1]
    ss = float(np.sum((y - yhat) ** 2))
    dof = max(len(x) - 2, 1)
    se = math.sqrt(ss / dof / float(np.sum((x - x.mean()) ** 2)))
    return float(coef[0]), float(se)


def eigenphase_spacing_ratio(U: np.ndarray) -> float:
    """Mean adjacent-gap ratio <r> of eigenphases (Poisson ~0.386, CUE ~0.60)."""
    ph = np.sort(np.angle(np.linalg.eigvals(U)))
    gaps = np.diff(np.concatenate([ph, [ph[0] + 2 * np.pi]]))
    nxt = np.roll(gaps, -1)
    r = np.minimum(gaps, nxt) / np.maximum(gaps, nxt)
    return float(np.mean(r))


def dephased_entropy_series(steps: int = 30) -> list[float]:
    """Entropy under unitary step + position-basis dephasing each step.

    Pinching (dephasing) never decreases von Neumann entropy and unitary
    evolution preserves it, so the series is non-decreasing: the model's
    arrow of time lives in the dephasing, not in closed dynamics.
    """
    psi = initial_state()
    rho = np.outer(psi, psi.conj())
    out = []
    for t in range(1, steps + 1):
        U = step_unitary(t)
        rho = U @ rho @ U.conj().T
        d = np.diag(rho).copy()
        # dephase in position basis: kill coherences between positions
        rho = rho.reshape(72, 3, 72, 3)
        for i in range(72):
            for j in range(72):
                if i != j:
                    rho[i, :, j, :] = 0.0
        rho = rho.reshape(DIM, DIM)
        ev = np.linalg.eigvalsh(rho).real
        ev = ev[ev > 1e-14]
        out.append(float(-np.sum(ev * np.log2(ev))))
    return out


# ------------------------------------------------------------------ layers
@dataclass
class Layer:
    number: int
    status: dict = field(default_factory=dict)     # s -> "resolved"|"pending"
    history: list = field(default_factory=list)    # radius 7: append-only
    transitions: list = field(default_factory=list)  # radius 8 records

    def record(self, s: int, status: str) -> None:
        if not isinstance(s, int) or not 1 <= s <= 72:
            raise ValueError(f"state must be in 1..72, got {s!r}")
        if status not in ("resolved", "pending"):
            raise ValueError(status)
        self.status[s] = status

    def complete(self) -> bool:
        return len(self.status) == 72 and set(self.status) == set(range(1, 73))

    def snapshot(self) -> None:
        self.history.append(dict(self.status))

    def carry_forward(self) -> list:
        return [s for s, st in sorted(self.status.items()) if st == "pending"]

    def transition(self) -> "Layer":
        """Radius-8 transition: fires only at full 72/72 coverage (0_L),
        and only once per layer."""
        if self.transitions:
            raise RuntimeError("layer already transitioned: 0_L fires once")
        if not self.complete():
            raise RuntimeError("layer incomplete: transition refused")
        self.snapshot()
        self.transitions.append({"layer": self.number, "event": "0_L",
                                 "carried": self.carry_forward()})
        nxt = Layer(self.number + 1)
        for s in self.carry_forward():
            nxt.record(s, "pending")
        return nxt


# ------------------------------------------------------------------ 27-node motif
def motif_nodes() -> list[tuple[int, int, int]]:
    """27-node motif: base-3 digit triples (a, b, c), residue rho = a+3b+9c
    in Z27. The 3-6-9 sector classes are the 9 nodes with a = 0 (rho = 0 mod 3).
    Nodes are residue classes modulo 27, not single states: each node stands
    for the class {s in 1..72 : s = rho (mod 27)} (2-3 states per node)."""
    return [(a, b, c) for a in range(3) for b in range(3) for c in range(3)]


def motif_residue(node: tuple[int, int, int]) -> int:
    a, b, c = node
    return a + 3 * b + 9 * c


def motif_representative(node: tuple[int, int, int]) -> int:
    """Smallest state s in 1..72 with s = rho (mod 27) (rho=0 -> s=27)."""
    rho = motif_residue(node)
    return rho if rho != 0 else 27


def motif_class(node: tuple[int, int, int]) -> list[int]:
    rho = motif_residue(node)
    return [s for s in range(1, 73) if s % 27 == rho]


def motif_adjacency() -> np.ndarray:
    """27x27 adjacency: nodes differing in exactly one base-3 digit."""
    nodes = motif_nodes()
    A = np.zeros((27, 27))
    for i, na in enumerate(nodes):
        for j, nb in enumerate(nodes):
            if sum(1 for x, y in zip(na, nb) if x != y) == 1:
                A[i, j] = 1.0
    return A


# ------------------------------------------------------------------ diagnostic lattice
def diagnostic_variances(width: int = 48, height: int = 24, steps: int = 20):
    """Ballistic-vs-diffusive diagnostic on a large torus (WS3 method).

    Returns dict with quantum/classical partition & radius variance series
    (drift-free, via signed displacements on the covering lattice)."""
    npos = width * height

    def tgt(pos, coin):
        r, p = divmod(pos, width)
        if coin == 0:
            return r * width + (p + 1) % width
        if coin == 1:
            return ((r + 1) % height) * width + p
        return r * width + (p - 1) % width

    start = (height // 2) * width + width // 2
    C = fourier_coin()
    psi = np.zeros(npos * 3, dtype=complex)
    psi[start * 3:start * 3 + 3] = np.array([1, 1, 1]) / np.sqrt(3)
    perm = np.empty(npos * 3, dtype=int)
    for pos in range(npos):
        for coin in range(3):
            perm[pos * 3 + coin] = tgt(pos, coin) * 3 + coin
    T = np.zeros((npos, npos))
    for pos in range(npos):
        for coin in range(3):
            T[pos, tgt(pos, coin)] += 1 / 3
    pc = np.zeros(npos)
    pc[start] = 1.0
    sr, sp = divmod(start, width)

    def variances(d):
        m = d.reshape(height, width)
        dp = np.arange(width) - sp
        dp = np.where(dp > width // 2, dp - width, dp)
        dr = np.arange(height) - sr
        dr = np.where(dr > height // 2, dr - height, dr)
        mp = float(m.sum(axis=0) @ dp)
        mr = float(m.sum(axis=1) @ dr)
        vp = float(m.sum(axis=0) @ (dp ** 2)) - mp ** 2
        vr = float(m.sum(axis=1) @ (dr ** 2)) - mr ** 2
        return vp, vr

    qv, cv = [], []
    for _ in range(steps):
        psi = psi.reshape(npos, 3) @ C.T
        out = np.empty_like(psi.reshape(-1))
        out[perm] = psi.reshape(-1)
        psi = out
        pc = pc @ T
        qv.append(variances(np.sum(np.abs(psi.reshape(npos, 3)) ** 2, axis=1)))
        cv.append(variances(pc))
    return {"quantum": qv, "classical": cv}
