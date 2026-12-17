"""Residue structure: digital roots, sectors, primes, letter map, 36^0 rule."""

import numpy as np

from .constants import T_GRAND_CYCLE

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


