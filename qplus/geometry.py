"""State-space geometry: 72 states, ring-major coordinates."""

from .constants import N_PARTITIONS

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


