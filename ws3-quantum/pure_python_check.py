#!/usr/bin/env python3
"""Independent pure-Python cross-check for Qplus-Quantum-Walk-Results-v1.

Re-implements the walk from the definitions alone, using only the
standard library (cmath for the coin phases): ring-major geometry,
conditional shift, Fourier coin, 100 steps from the symmetric initial
coin state. NumPy is used only to load the reference distributions for
comparison; the evolution itself shares no code with quantum_walk.py.

Checks:
  - coin unitarity by explicit 3x3 multiplication;
  - shift target map is a permutation of the 216 basis states;
  - position distributions at steps 10, 50, 100 agree with the NumPy
    reference (distributions.npz) within 1e-12;
  - probability conservation at every step.
"""

import cmath
import json
import math

import numpy as np

NP, NR, NC = 12, 6, 3
NPOS = NP * NR
DIM = NPOS * NC
START = 2 * NP + 6          # radius 3, partition 7 (1-based) -> state 31
STEPS = 100
TOL = 1e-12


def target(pos, coin):
    r, p = divmod(pos, NP)
    if coin == 0:
        return r * NP + (p + 1) % NP
    if coin == 1:
        return ((r + 1) % NR) * NP + p
    return r * NP + (p - 1) % NP


def main():
    print("Pure-Python cross-check — Qplus-Quantum-Walk-Results-v1")
    print("=" * 64)

    # coin from the definition, via cmath
    w = cmath.exp(2j * math.pi / 3)
    s = 1.0 / math.sqrt(3)
    C = [[s, s, s],
         [s, s * w, s * w ** 2],
         [s, s * w ** 2, s * w]]

    # coin unitarity by explicit multiplication
    max_err = 0.0
    for i in range(3):
        for j in range(3):
            v = sum(C[k][i].conjugate() * C[k][j] for k in range(3))
            max_err = max(max_err, abs(v - (1.0 if i == j else 0.0)))
    print(f"coin unitarity: max |C^dag C - I| entry = {max_err:.3e}")
    assert max_err < 1e-14

    # shift permutation property, recomputed independently
    targets = [target(pos, c) * NC + c
               for pos in range(NPOS) for c in range(NC)]
    is_perm = sorted(targets) == list(range(DIM))
    print(f"shift is a permutation: {is_perm}")
    assert is_perm

    # evolution: symmetric initial coin (1,1,1)/sqrt(3) at START
    psi = [0j] * DIM
    for c in range(NC):
        psi[START * NC + c] = s
    ref = np.load("distributions.npz")["fourier_symmetric"]

    out = {"tolerance": TOL, "coin_unitarity_max_entry_error": max_err,
           "shift_is_permutation": is_perm, "distribution_checks": {}}
    ok_all = True
    for step in range(1, STEPS + 1):
        # coin at every position
        new = [0j] * DIM
        for pos in range(NPOS):
            a = psi[pos * NC: pos * NC + NC]
            for i in range(NC):
                new[pos * NC + i] = sum(C[i][j] * a[j] for j in range(NC))
        # conditional shift
        shifted = [0j] * DIM
        for pos in range(NPOS):
            for c in range(NC):
                shifted[target(pos, c) * NC + c] = new[pos * NC + c]
        psi = shifted
        total = sum(abs(x) ** 2 for x in psi)
        assert abs(total - 1.0) < 1e-12, f"probability drift at step {step}"
        if step in (10, 50, 100):
            dist = [sum(abs(psi[pos * NC + c]) ** 2 for c in range(NC))
                    for pos in range(NPOS)]
            diff = max(abs(dist[i] - float(ref[step][i]))
                       for i in range(NPOS))
            ok = diff < TOL
            ok_all &= ok
            out["distribution_checks"][f"step_{step}"] = {
                "max_difference": diff, "pass": bool(ok)}
            print(f"step {step:3d}: max |distribution diff| vs NumPy "
                  f"reference = {diff:.3e}; pass = {ok}")

    out["overall_pass"] = bool(ok_all)
    with open("pure-python-crosscheck.json", "w") as f:
        json.dump(out, f, indent=2)
    print("\nWrote pure-python-crosscheck.json")
    assert ok_all, "pure-Python cross-check FAILED"
    print("Pure-Python cross-check: PASS")


if __name__ == "__main__":
    main()
