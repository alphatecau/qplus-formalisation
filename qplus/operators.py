"""Walk operators: coins, shift, doubling D, sector coupling Gamma, prime phase."""

import numpy as np

from .constants import DIM, PHI_PRIME, THETA_MAX
from .geometry import pos_to_rp, rp_to_pos
from .residues import PRIME_MASK, coupling_ramp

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


