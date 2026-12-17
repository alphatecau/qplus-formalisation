"""Layers and the 27-node motif."""

from dataclasses import dataclass, field

import numpy as np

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


