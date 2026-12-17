#!/usr/bin/env python3
"""Entropy analysis for Qplus-Quantum-Walk-Results-v1 (Workstream 3).

Shannon entropy H(P) = -sum_i p_i log2 p_i (bits) for:
  - the uniform distribution over 72 states (maximum, log2 72);
  - the quantum and classical walk position distributions at selected
    steps (loaded from distributions.npz);
  - the distribution class yielding H = 2.34 bits (Aegis reply Q43):
    at least six outcomes are required, since H <= log2(n) for n
    outcomes and log2(5) = 2.3219 < 2.34. Two structurally different
    explicit distributions over the 72 states with H = 2.34 are
    exhibited, showing the value alone does not identify a distribution.
    The original probabilities remain unrecovered (Class C).
"""

import json
import math

import numpy as np

TARGET = 2.34


def entropy(p):
    p = np.asarray(p, dtype=float)
    p = p[p > 0]
    return float(-np.sum(p * np.log2(p)))


def bisect(f, lo, hi, tol=1e-12, max_iter=200):
    flo, fhi = f(lo), f(hi)
    assert flo * fhi < 0, "bisection bracket does not straddle root"
    for _ in range(max_iter):
        mid = 0.5 * (lo + hi)
        if f(mid) * flo > 0:
            lo, flo = mid, f(mid)
        else:
            hi = mid
        if hi - lo < tol:
            break
    return 0.5 * (lo + hi)


def main():
    out = {}
    print("Entropy analysis — Qplus-Quantum-Walk-Results-v1")
    print("=" * 64)

    # uniform over 72 states
    h_unif = math.log2(72)
    out["uniform_72_bits"] = h_unif
    print(f"H(uniform over 72 states) = log2(72) = {h_unif:.6f} bits "
          f"(Aegis Q43: approx 6.1699)")

    # walk distributions
    data = np.load("distributions.npz")
    steps = (0, 1, 2, 3, 5, 10, 20, 50, 100)
    out["walk_entropy_bits"] = {}
    print(f"\n{'step':>5} {'quantum (Fourier, sym)':>24} {'classical':>12}")
    for t in steps:
        hq = entropy(data["fourier_symmetric"][t])
        hc = entropy(data["classical"][t])
        out["walk_entropy_bits"][str(t)] = {"quantum": hq, "classical": hc}
        print(f"{t:>5} {hq:>24.4f} {hc:>12.4f}")

    q_avg = data["fourier_symmetric"][1:].mean(axis=0)
    out["time_averaged_quantum_entropy_bits"] = entropy(q_avg)
    print(f"\nTime-averaged quantum distribution: H = {entropy(q_avg):.4f} "
          f"bits (uniform maximum {h_unif:.4f})")

    # the 2.34-bit class
    print("\nThe 2.34-bit figure (Aegis Q43):")
    print(f"  H <= log2(n) for n outcomes. log2(5) = {math.log2(5):.6f} "
          f"< 2.34, so at least six outcomes are required. "
          f"log2(6) = {math.log2(6):.6f} >= 2.34, so six suffice.")
    out["min_outcomes_for_2.34"] = 6
    out["log2_5"] = math.log2(5)
    out["log2_6"] = math.log2(6)

    # Example 1: six outcomes, p = (a, (1-a)*w) with fixed shape w
    w = np.array([0.35, 0.25, 0.18, 0.12, 0.10])
    w = w / w.sum()

    def h_example1(a):
        p = np.concatenate([[a], (1 - a) * w])
        return entropy(p) - TARGET

    a = bisect(h_example1, 0.05, 0.6)
    p1 = np.concatenate([[a], (1 - a) * w])
    out["example_1_six_outcomes"] = {
        "probabilities": [float(x) for x in p1],
        "entropy_bits": entropy(p1)}
    print(f"  Example 1 (six outcomes, embedded in 72 with zeros):")
    print(f"    p = {[round(float(x), 6) for x in p1]}")
    print(f"    H = {entropy(p1):.6f} bits")

    # Example 2: geometric distribution over all 72 states, p_k ~ q^k
    k = np.arange(72)

    def h_example2(q):
        p = q ** k
        p = p / p.sum()
        return entropy(p) - TARGET

    q = bisect(h_example2, 0.5, 0.999)
    p2 = q ** k
    p2 = p2 / p2.sum()
    out["example_2_geometric_72"] = {
        "q": float(q), "entropy_bits": entropy(p2),
        "largest_probabilities": [float(x) for x in p2[:6]]}
    print(f"  Example 2 (geometric over all 72 states, p_k ~ q^k):")
    print(f"    q = {q:.6f}; largest probabilities "
          f"{[round(float(x), 4) for x in p2[:6]]} ...")
    print(f"    H = {entropy(p2):.6f} bits")

    print("\n  Two structurally different distributions over the 72 states")
    print("  share H = 2.34 bits; the value alone does not identify the")
    print("  original distribution. The original probabilities remain")
    print("  unrecovered (Class C): recovering them requires the original")
    print("  calculation or its inputs from Russell.")

    with open("entropy-results.json", "w") as f:
        json.dump(out, f, indent=2)
    print("\nWrote entropy-results.json")


if __name__ == "__main__":
    main()
