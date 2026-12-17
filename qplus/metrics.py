"""Metrics: entropies, sector mass, participation, MSD, spectral ratio, diagnostic lattice."""

import math

import numpy as np

from .constants import DIM, START_POS
from .evolution import initial_state
from .geometry import graph_distance
from .operators import fourier_coin, step_unitary
from .residues import SECTOR369_MASK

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
