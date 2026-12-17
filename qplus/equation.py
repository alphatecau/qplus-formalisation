"""The model equation: residual equilibrium R = A + sigma*B - C^2."""

import math
from dataclasses import dataclass

from .constants import ETA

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


