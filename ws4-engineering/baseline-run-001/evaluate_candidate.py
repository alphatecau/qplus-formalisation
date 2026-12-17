"""Candidate evaluation engine for Q+ Omnium candidate definitions.

CANDIDATE IMPLEMENTATION — Shannon Gill candidate definitions (Workstream 1
candidate formalisation). This module is NOT evaluate_original() and does
not represent the original Q+ specification. It implements candidate
definitions for independent experimentation, separately versioned and
attributed, pending author adjudication.

Candidate definitions implemented:
  - Residual form: R(A, B, C) = A + sigma*B - C^2, sigma in {-1, +1}.
    Equilibrium is R = 0 (within a stated tolerance). This candidate
    resolves the C^2 = 0 problem identified in the Aegis reply of
    7 December 2026 (Q2) while preserving the original notation.
  - Weighted conclusion: X = (w_Z*Z + w_Y*Y) / (w_Z + w_Y), where w_Z and
    w_Y are candidate evidence weights (Aegis reply Q4). The denominator
    must be non-zero and weights must be non-negative.
  - 3-6-9 sequence: p(n) = 1 + ((n - 1) mod 3), f(n) = 3*p(n) for
    integer n >= 1 (Aegis reply Q8).
  - Scalar-matrix embedding: E(x) = x * I_n and decoding
    D(M) = tr(M) / n, satisfying D(E(x)) = x (Aegis reply Q34).
  - 72-state layer generation: global identifier N = 72*(L - 1) + s for
    layer L >= 1 and local state s in 1..72 (Aegis reply Q26, U-002).
    A layer is complete when every state has a recorded result or status;
    unresolved and active-pending states may carry forward (Aegis reply
    Q45). Completion permits generation of the next layer.

Standard library only. No external dependencies.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Iterable, Optional, Sequence

__all__ = [
    "residual",
    "is_equilibrium",
    "candidate_consequence",
    "weighted_x",
    "sequence_369",
    "sequence_123",
    "embed_scalar",
    "decode_matrix",
    "matrix_trace",
    "global_state_id",
    "StateRecord",
    "generate_layer",
    "layer_is_complete",
    "generate_next_layer",
    "evaluate_candidate",
]

STATES_PER_LAYER = 72

_ALLOWED_STATUSES = frozenset(
    {"recorded", "unresolved", "active-pending", "reopened"}
)
_CARRY_FORWARD_STATUSES = frozenset({"unresolved", "active-pending"})


def _require_finite_number(value: object, name: str) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{name} must be a real number, got {type(value).__name__}")
    result = float(value)
    if not math.isfinite(result):
        raise ValueError(f"{name} must be finite, got {result!r}")
    return result


def _require_sigma(sigma: object) -> int:
    if isinstance(sigma, bool) or not isinstance(sigma, int):
        raise TypeError(f"sigma must be the integer -1 or +1, got {type(sigma).__name__}")
    if sigma not in (-1, 1):
        raise ValueError(f"sigma must be -1 or +1, got {sigma}")
    return sigma


def _require_positive_int(value: object, name: str) -> int:
    if isinstance(value, bool) or not isinstance(value, int):
        raise TypeError(f"{name} must be an integer, got {type(value).__name__}")
    if value < 1:
        raise ValueError(f"{name} must be >= 1, got {value}")
    return value


def residual(a: float, b: float, c: float, sigma: int) -> float:
    """Return R(A, B, C) = A + sigma*B - C^2.

    Equilibrium is R = 0. A, B and C must be finite real numbers and
    sigma must be -1 or +1.
    """
    a_f = _require_finite_number(a, "A")
    b_f = _require_finite_number(b, "B")
    c_f = _require_finite_number(c, "C")
    s = _require_sigma(sigma)
    return a_f + s * b_f - c_f * c_f


def is_equilibrium(
    a: float, b: float, c: float, sigma: int, tol: float = 1e-9
) -> bool:
    """Return True when |R(A, B, C)| <= tol."""
    tol_f = _require_finite_number(tol, "tol")
    if tol_f < 0:
        raise ValueError(f"tol must be >= 0, got {tol_f}")
    return abs(residual(a, b, c, sigma)) <= tol_f


def candidate_consequence(a: float, b: float, sigma: int) -> float:
    """Return the non-negative C satisfying A + sigma*B - C^2 = 0.

    Raises ValueError when A + sigma*B < 0, because no real C then
    satisfies the equilibrium condition under this candidate.
    """
    a_f = _require_finite_number(a, "A")
    b_f = _require_finite_number(b, "B")
    s = _require_sigma(sigma)
    value = a_f + s * b_f
    if value < 0:
        raise ValueError(
            f"no real consequence satisfies equilibrium: A + sigma*B = {value} < 0"
        )
    return math.sqrt(value)


def weighted_x(z: float, y: float, w_z: float, w_y: float) -> float:
    """Return X = (w_Z*Z + w_Y*Y) / (w_Z + w_Y).

    Weights are candidate evidence weights: each must be a finite,
    non-negative real number, and their sum must be non-zero.
    """
    z_f = _require_finite_number(z, "Z")
    y_f = _require_finite_number(y, "Y")
    wz = _require_finite_number(w_z, "w_Z")
    wy = _require_finite_number(w_y, "w_Y")
    if wz < 0 or wy < 0:
        raise ValueError(f"weights must be non-negative, got w_Z={wz}, w_Y={wy}")
    denominator = wz + wy
    if denominator == 0:
        raise ValueError("w_Z + w_Y must be non-zero")
    return (wz * z_f + wy * y_f) / denominator


def sequence_123(n: int) -> int:
    """Return p(n) = 1 + ((n - 1) mod 3) for integer n >= 1."""
    n_i = _require_positive_int(n, "n")
    return 1 + ((n_i - 1) % 3)


def sequence_369(n: int) -> int:
    """Return f(n) = 3 * p(n), the repeating 3-6-9 sequence, for n >= 1."""
    return 3 * sequence_123(n)


def embed_scalar(x: float, n: int) -> tuple[tuple[float, ...], ...]:
    """Return E(x) = x * I_n as an immutable n x n matrix."""
    x_f = _require_finite_number(x, "x")
    n_i = _require_positive_int(n, "n")
    return tuple(
        tuple(x_f if i == j else 0.0 for j in range(n_i)) for i in range(n_i)
    )


def _validate_square_matrix(
    matrix: Sequence[Sequence[float]],
) -> tuple[tuple[float, ...], ...]:
    if isinstance(matrix, (str, bytes)):
        raise TypeError("matrix must be a sequence of rows, not a string")
    rows = tuple(tuple(row) for row in matrix)
    if len(rows) == 0:
        raise ValueError("matrix must be non-empty")
    n = len(rows)
    validated: list[tuple[float, ...]] = []
    for i, row in enumerate(rows):
        if len(row) != n:
            raise ValueError(
                f"matrix must be square: row {i} has length {len(row)}, expected {n}"
            )
        validated.append(
            tuple(_require_finite_number(v, f"M[{i}][{j}]") for j, v in enumerate(row))
        )
    return tuple(validated)


def matrix_trace(matrix: Sequence[Sequence[float]]) -> float:
    """Return tr(M), the sum of the diagonal entries of a square matrix."""
    m = _validate_square_matrix(matrix)
    return sum(m[i][i] for i in range(len(m)))


def decode_matrix(matrix: Sequence[Sequence[float]]) -> float:
    """Return D(M) = tr(M) / n for an n x n matrix.

    Together with embed_scalar this satisfies D(E(x)) = x.
    """
    m = _validate_square_matrix(matrix)
    return sum(m[i][i] for i in range(len(m))) / len(m)


def global_state_id(layer: int, local_state: int) -> int:
    """Return N = 72*(L - 1) + s for layer L >= 1, local state s in 1..72."""
    layer_i = _require_positive_int(layer, "layer")
    s = _require_positive_int(local_state, "local_state")
    if s > STATES_PER_LAYER:
        raise ValueError(f"local_state must be in 1..{STATES_PER_LAYER}, got {s}")
    return STATES_PER_LAYER * (layer_i - 1) + s


@dataclass(frozen=True)
class StateRecord:
    """One state in a generated layer.

    status is one of: recorded, unresolved, active-pending, reopened.
    result holds the recorded result or status text; it may be None only
    while the state has not yet reached X.
    """

    global_id: int
    layer: int
    local_state: int
    status: Optional[str] = None
    result: Optional[str] = None

    @property
    def carries_forward(self) -> bool:
        return self.status in _CARRY_FORWARD_STATUSES

    @property
    def has_recorded_status(self) -> bool:
        return self.status in _ALLOWED_STATUSES


def generate_layer(
    layer: int,
    statuses: Optional[Iterable[Optional[str]]] = None,
    results: Optional[Iterable[Optional[str]]] = None,
) -> tuple[StateRecord, ...]:
    """Generate the 72 fresh states of a layer.

    statuses and results, when supplied, must each contain exactly 72
    entries. A status, when present, must be one of the allowed values.
    """
    layer_i = _require_positive_int(layer, "layer")
    status_list = list(statuses) if statuses is not None else [None] * STATES_PER_LAYER
    result_list = list(results) if results is not None else [None] * STATES_PER_LAYER
    if len(status_list) != STATES_PER_LAYER:
        raise ValueError(
            f"statuses must contain {STATES_PER_LAYER} entries, got {len(status_list)}"
        )
    if len(result_list) != STATES_PER_LAYER:
        raise ValueError(
            f"results must contain {STATES_PER_LAYER} entries, got {len(result_list)}"
        )
    records: list[StateRecord] = []
    for index in range(STATES_PER_LAYER):
        status = status_list[index]
        result = result_list[index]
        if status is not None and status not in _ALLOWED_STATUSES:
            raise ValueError(
                f"status must be one of {sorted(_ALLOWED_STATUSES)}, got {status!r}"
            )
        if result is not None and not isinstance(result, str):
            raise TypeError(f"result must be a string or None, got {type(result).__name__}")
        local_state = index + 1
        records.append(
            StateRecord(
                global_id=global_state_id(layer_i, local_state),
                layer=layer_i,
                local_state=local_state,
                status=status,
                result=result,
            )
        )
    return tuple(records)


def layer_is_complete(records: Sequence[StateRecord]) -> bool:
    """Return True when a layer satisfies the candidate completion rule.

    Completion rule (candidate, from the author-defined layer rules in
    the Aegis reply Q45): the layer contains exactly 72 states, their
    global identifiers are unique and consecutive for one layer, and
    every state has a recorded result or status. Unresolved and
    active-pending states satisfy completion and may carry forward.
    """
    if len(records) != STATES_PER_LAYER:
        return False
    layers = {record.layer for record in records}
    if len(layers) != 1:
        return False
    layer = records[0].layer
    expected_ids = {global_state_id(layer, s) for s in range(1, STATES_PER_LAYER + 1)}
    actual_ids = [record.global_id for record in records]
    if set(actual_ids) != expected_ids or len(set(actual_ids)) != STATES_PER_LAYER:
        return False
    return all(record.has_recorded_status for record in records)


def generate_next_layer(records: Sequence[StateRecord]) -> tuple[StateRecord, ...]:
    """Generate the next layer after a complete layer.

    Raises ValueError when the supplied layer is incomplete. Carried-
    forward states are reported by StateRecord.carries_forward on the
    previous layer; the new layer contains 72 fresh states.
    """
    if not layer_is_complete(records):
        raise ValueError("previous layer is not complete; next layer cannot be generated")
    return generate_layer(records[0].layer + 1)


def evaluate_candidate(
    a: float,
    b: float,
    c: float,
    sigma: int,
    z: float,
    y: float,
    w_z: float,
    w_y: float,
    tol: float = 1e-9,
) -> dict[str, object]:
    """Evaluate the candidate definitions for one Agenda/Behaviour case.

    Returns a dictionary with the residual, the equilibrium flag, the
    weighted conclusion X, and the inputs echoed for traceability.
    This is a candidate evaluation only; it is not evaluate_original().
    """
    r = residual(a, b, c, sigma)
    return {
        "candidate": "Shannon Gill candidate definitions v1",
        "A": float(a),
        "B": float(b),
        "C": float(c),
        "sigma": sigma,
        "residual": r,
        "equilibrium": is_equilibrium(a, b, c, sigma, tol=tol),
        "Z": float(z),
        "Y": float(y),
        "w_Z": float(w_z),
        "w_Y": float(w_y),
        "X": weighted_x(z, y, w_z, w_y),
    }
