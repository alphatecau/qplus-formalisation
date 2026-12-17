"""Evolution: quantum walk (the model dynamics) and classical null."""

import numpy as np

from .constants import DIM, PHI_PRIME, START_POS, THETA_MAX
from .operators import _perm_matrix, gamma_permutation, shift_target, step_unitary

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


