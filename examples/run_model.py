#!/usr/bin/env python3
"""Runnable example: walk the 72-state geometry and print the numbers.

Run from the repository root after `pip install -e .`:

    python examples/run_model.py

Prints the quantum walk's spread, entropy and equilibrium behaviour
against the classical null model, and saves examples/example-summary.json.
"""

import json
from pathlib import Path

import numpy as np

import qplus as q


def main():
    steps = 100
    dists, psis = q.run_quantum(steps)
    classical = q.run_classical(steps)

    pr_q = q.participation_ratio(dists)
    pr_c = q.participation_ratio(classical)
    msd_q = q.msd(dists)
    msd_c = q.msd(classical)
    vn = [q.reduced_coin_entropy(p) for p in psis]
    sm = q.sector_mass(dists)

    # Equilibrium judged against walk evolution (sigma = +1):
    # A = unit-sector mass x Lambda, B = 3-6-9-sector mass x Lambda.
    lam = q.LAMBDA_CUTOFF
    c = 0.0
    max_r = 0.0
    for t in range(1, steps + 1):
        a = (1.0 - sm[t]) * lam
        b = sm[t] * lam
        out = q.evaluate(a, b, +1, 0.0, 1.0, 0.0, 1.0, c_prev=c)
        c = out.c_value
        if t >= 20:
            max_r = max(max_r, abs(out.residual_value))

    dv = q.diagnostic_variances()
    times = list(range(2, 13))
    qv = [dv["quantum"][t - 1][0] for t in times]
    cv = [dv["classical"][t - 1][0] for t in times]
    exp_q, se_q = q.fit_exponent(times, qv)
    exp_c, _ = q.fit_exponent(times, cv)

    summary = {
        "steps": steps,
        "participation_ratio_t100": {
            "quantum": float(pr_q[-1]), "classical": float(pr_c[-1])},
        "msd_t100": {"quantum": float(msd_q[-1]),
                     "classical": float(msd_c[-1])},
        "von_neumann_entropy_bits": {
            "t10": vn[10], "t50": vn[50], "t100": vn[100],
            "max_log2_3": float(np.log2(3))},
        "sector369_mass_t100": float(sm[-1]),
        "equilibrium_max_abs_residual_t_ge_20": float(max_r),
        "spread_exponent_partition": {
            "quantum": exp_q, "quantum_se": se_q, "classical": exp_c},
    }

    print("Q+ Working Model — example run (72-state geometry, 100 steps)")
    print(f"  Participation ratio t=100 : quantum {pr_q[-1]:.2f} | classical {pr_c[-1]:.2f}")
    print(f"  MSD t=100                 : quantum {msd_q[-1]:.3f} | classical {msd_c[-1]:.3f}")
    print(f"  von Neumann entropy       : t10 {vn[10]:.3f} | t50 {vn[50]:.3f} | t100 {vn[100]:.3f} bits (max {np.log2(3):.3f})")
    print(f"  3-6-9 sector mass t=100   : {sm[-1]:.4f}")
    print(f"  Equilibrium max |R| (t>=20): {max_r:.4f}")
    print(f"  Spread exponent           : quantum {exp_q:.3f} +- {se_q:.3f} | classical {exp_c:.3f}")

    out_path = Path(__file__).with_name("example-summary.json")
    out_path.write_text(json.dumps(summary, indent=2) + "\n")
    print(f"  Wrote {out_path.name}")
    return summary


if __name__ == "__main__":
    main()
