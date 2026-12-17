"""Matrices K (adjacency/transition/relevance/unitary), M and N_c."""

import math

import numpy as np

from .constants import LAMBDA_CUTOFF, PHI, PSI_C
from .geometry import graph_distance, pos_to_rp, rp_to_pos
from .operators import walk_unitary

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


