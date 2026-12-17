#!/usr/bin/env python3
"""Supplementary spread analysis for Qplus-Quantum-Walk-Results-v1.

The 72-state torus has maximum graph distance 9, so boundary saturation
begins within a few steps and a single short-window exponent fit can
mislead. This script:

1. tabulates mean squared graph distance (MSD) step by step for the
   quantum and classical walks on the 72-state torus, with their ratio;
2. fits growth exponents over several windows (sensitivity analysis);
3. computes the time-averaged (Cesaro) quantum distribution and compares
   its MSD and participation ratio with the classical stationary
   (uniform) distribution;
4. runs a diagnostic on a larger torus (48 partitions x 24 radii, same
   coin and shift rules) where the wavefront does not reach the boundary
   during the fit window. The diagnostic separates "the walk is not
   ballistic" from "the 72-state boundary hides the ballistic regime".
   It is a property of the walk rules, not a Q+ claim: the Q+ geometry
   remains the 72-state torus.
"""

import json

import numpy as np

import quantum_walk as qw


def generalised_run(n_partitions, n_radii, steps, coin, coin_vec,
                    start_r0, start_p0):
    """Same shift rules on an n_partitions x n_radii torus.

    Returns (quantum_msd, classical_msd, quantum_dists, classical_dists).
    """
    n_pos = n_partitions * n_radii

    def target(pos, c):
        r0, p0 = divmod(pos, n_partitions)
        if c == 0:
            return r0 * n_partitions + (p0 + 1) % n_partitions
        if c == 1:
            return ((r0 + 1) % n_radii) * n_partitions + p0
        return r0 * n_partitions + (p0 - 1) % n_partitions

    perm = np.empty(n_pos * 3, dtype=int)
    for pos in range(n_pos):
        for c in range(3):
            perm[pos * 3 + c] = target(pos, c) * 3 + c
    assert sorted(perm.tolist()) == list(range(n_pos * 3))

    start = start_r0 * n_partitions + start_p0
    psi = np.zeros(n_pos * 3, dtype=complex)
    psi[start * 3:start * 3 + 3] = coin_vec
    psi /= np.linalg.norm(psi)

    dists = [np.sum(np.abs(psi.reshape(n_pos, 3)) ** 2, axis=1)]
    for _ in range(steps):
        psi = (psi.reshape(n_pos, 3) @ coin.T).reshape(-1)
        out = np.empty_like(psi)
        out[perm] = psi
        psi = out
        dists.append(np.sum(np.abs(psi.reshape(n_pos, 3)) ** 2, axis=1))
    dists = np.array(dists)

    # classical counterpart
    p = np.zeros(n_pos)
    p[start] = 1.0
    cdists = [p.copy()]
    for _ in range(steps):
        q = np.zeros(n_pos)
        for pos in range(n_pos):
            if p[pos] == 0.0:
                continue
            for c in range(3):
                q[target(pos, c)] += p[pos] / 3.0
        p = q
        cdists.append(p.copy())
    cdists = np.array(cdists)

    def dist_from_start(pos):
        r0, p0 = divmod(pos, n_partitions)
        dp = min((p0 - start_p0) % n_partitions,
                 (start_p0 - p0) % n_partitions)
        dr = min((r0 - start_r0) % n_radii, (start_r0 - r0) % n_radii)
        return dp + dr

    d2 = np.array([dist_from_start(p) ** 2 for p in range(n_pos)],
                  dtype=float)
    return dists @ d2, cdists @ d2, dists, cdists


def coordinate_variances(dists, n_partitions, n_radii, start_r0, start_p0):
    """Variance of signed partition and radius displacements.

    Displacements are taken in (-N/2, N/2]; valid while probability mass
    at the wrap boundary is negligible (checked by the caller).
    Returns (var_partition, var_radius, mean_partition, mean_radius,
    boundary_mass) per step.
    """
    n_pos = n_partitions * n_radii
    dp = np.empty(n_pos)
    dr = np.empty(n_pos)
    for pos in range(n_pos):
        r0, p0 = divmod(pos, n_partitions)
        x = (p0 - start_p0) % n_partitions
        dp[pos] = x - n_partitions if x > n_partitions // 2 else x
        y = (r0 - start_r0) % n_radii
        dr[pos] = y - n_radii if y > n_radii // 2 else y
    boundary = ((np.abs(dp) == n_partitions // 2)
                | (np.abs(dr) == n_radii // 2))
    mean_p = dists @ dp
    mean_r = dists @ dr
    var_p = dists @ (dp ** 2) - mean_p ** 2
    var_r = dists @ (dr ** 2) - mean_r ** 2
    bmass = dists @ boundary.astype(float)
    return var_p, var_r, mean_p, mean_r, bmass


def main():
    data = np.load("distributions.npz")
    qd = data["fourier_symmetric"]
    cd = data["classical"]
    d2 = data["dist_from_start"] ** 2
    q_msd = qd @ d2
    c_msd = cd @ d2

    out = {"msd_table": {}, "window_fits": {}, "time_averaged": {},
           "large_lattice_diagnostic": {}}

    print("MSD (mean squared graph distance from start), 72-state torus")
    print(f"{'t':>4} {'quantum':>10} {'classical':>10} {'ratio q/c':>10}")
    for t in range(0, 21):
        ratio = q_msd[t] / c_msd[t] if c_msd[t] > 0 else float("nan")
        out["msd_table"][str(t)] = {"quantum": float(q_msd[t]),
                                    "classical": float(c_msd[t]),
                                    "ratio": float(ratio)}
        print(f"{t:>4} {q_msd[t]:>10.4f} {c_msd[t]:>10.4f} {ratio:>10.4f}")

    print("\nExponent fits log(MSD) vs log(t), several windows:")
    for (a, b) in [(1, 5), (2, 6), (2, 8), (2, 10), (1, 10), (2, 15)]:
        times = np.arange(a, b + 1)
        qs, qe, qr = qw.fit_exponent(times, q_msd[a:b + 1])
        cs, ce, cr = qw.fit_exponent(times, c_msd[a:b + 1])
        out["window_fits"][f"t{a}_{b}"] = {
            "quantum": {"slope": qs, "se": qe, "r2": qr},
            "classical": {"slope": cs, "se": ce, "r2": cr}}
        print(f"  t={a}..{b:2d}: quantum {qs:.3f} +/- {qe:.3f} "
              f"(R^2={qr:.4f});  classical {cs:.3f} +/- {ce:.3f} "
              f"(R^2={cr:.4f})")

    # time-averaged quantum distribution vs classical stationary (uniform)
    q_avg = qd[1:].mean(axis=0)
    msd_avg = float(q_avg @ d2)
    pr_avg = float(1.0 / np.sum(q_avg ** 2))
    msd_unif = float(np.mean(d2))
    out["time_averaged"] = {
        "quantum_msd": msd_avg, "quantum_participation_ratio": pr_avg,
        "uniform_msd": msd_unif, "uniform_participation_ratio": 72.0,
        "quantum_return_probability_avg": float(q_avg[qw.START_POS]),
        "uniform_return_probability": 1.0 / 72.0}
    print(f"\nTime-averaged quantum distribution (t=1..100): "
          f"MSD {msd_avg:.4f}, participation ratio {pr_avg:.2f}, "
          f"P(start) {q_avg[qw.START_POS]:.4f}")
    print(f"Classical stationary (uniform): MSD {msd_unif:.4f}, "
          f"participation ratio 72.00, P(start) {1/72:.4f}")

    # larger-lattice diagnostic
    print("\nLarge-lattice diagnostic (48x24 torus, same rules, 40 steps):")
    lq, lc, lqd, lcd = generalised_run(48, 24, 40, qw.fourier_coin(),
                                        qw.COIN_SYMMETRIC, 12, 24)
    for (a, b) in [(2, 10), (2, 15), (2, 20)]:
        times = np.arange(a, b + 1)
        qs, qe, qr = qw.fit_exponent(times, lq[a:b + 1])
        cs, ce, cr = qw.fit_exponent(times, lc[a:b + 1])
        out["large_lattice_diagnostic"][f"t{a}_{b}"] = {
            "quantum": {"slope": qs, "se": qe, "r2": qr},
            "classical": {"slope": cs, "se": ce, "r2": cr}}
        print(f"  t={a}..{b}: quantum {qs:.3f} +/- {qe:.3f} "
              f"(R^2={qr:.4f});  classical {cs:.3f} +/- {ce:.3f} "
              f"(R^2={cr:.4f})")
    out["large_lattice_diagnostic"]["msd_at_steps"] = {
        str(t): {"quantum": float(lq[t]), "classical": float(lc[t])}
        for t in (5, 10, 15, 20, 30, 40)}
    for t in (5, 10, 15, 20, 30, 40):
        print(f"  t={t:2d}: quantum MSD {lq[t]:9.3f}, "
              f"classical MSD {lc[t]:9.3f}, ratio {lq[t]/lc[t]:.3f}")

    # drift-free coordinate variances on the large lattice
    print("\nCoordinate variances (large lattice, signed displacements;")
    print("classical partition variance is exactly (2/3)t by construction):")
    qvp, qvr, qmp, qmr, qbm = coordinate_variances(lqd, 48, 24, 12, 24)
    cvp, cvr, cmp_, cmr, cbm = coordinate_variances(lcd, 48, 24, 12, 24)
    out["large_lattice_diagnostic"]["coordinate_variances"] = {}
    for (a, b) in [(2, 10), (2, 12), (3, 12)]:
        times = np.arange(a, b + 1)
        qps, qpe, qpr = qw.fit_exponent(times, qvp[a:b + 1])
        cps, cpe, cpr = qw.fit_exponent(times, cvp[a:b + 1])
        qrs, qre, qrr = qw.fit_exponent(times, qvr[a:b + 1])
        crs, cre, crr = qw.fit_exponent(times, cvr[a:b + 1])
        out["large_lattice_diagnostic"]["coordinate_variances"][
            f"t{a}_{b}"] = {
            "quantum_partition": {"slope": qps, "se": qpe, "r2": qpr},
            "classical_partition": {"slope": cps, "se": cpe, "r2": cpr},
            "quantum_radius": {"slope": qrs, "se": qre, "r2": qrr},
            "classical_radius": {"slope": crs, "se": cre, "r2": crr},
            "max_boundary_mass_quantum": float(np.max(qbm[a:b + 1])),
            "max_boundary_mass_classical": float(np.max(cbm[a:b + 1]))}
        print(f"  t={a}..{b}: partition variance exponent: "
              f"quantum {qps:.3f} +/- {qpe:.3f} (R^2={qpr:.4f}), "
              f"classical {cps:.3f} +/- {cpe:.3f} (R^2={cpr:.4f})")
        print(f"           radius variance exponent:    "
              f"quantum {qrs:.3f} +/- {qre:.3f} (R^2={qrr:.4f}), "
              f"classical {crs:.3f} +/- {cre:.3f} (R^2={crr:.4f})")
        print(f"           max wrap-boundary mass in window: "
              f"quantum {np.max(qbm[a:b + 1]):.2e}, "
              f"classical {np.max(cbm[a:b + 1]):.2e}")
    out["large_lattice_diagnostic"]["mean_displacements"] = {
        str(t): {"quantum_partition": float(qmp[t]),
                 "quantum_radius": float(qmr[t]),
                 "classical_partition": float(cmp_[t]),
                 "classical_radius": float(cmr[t])}
        for t in (5, 10, 12)}
    for t in (5, 10, 12):
        print(f"  t={t:2d}: mean displacement (partition, radius): "
              f"quantum ({qmp[t]:+.3f}, {qmr[t]:+.3f}), "
              f"classical ({cmp_[t]:+.3f}, {cmr[t]:+.3f}) "
              f"[classical radius drift t/3 = {t/3:.3f}]")
    print(f"  classical partition variance check at t=12: "
          f"{cvp[12]:.4f} vs (2/3)*12 = {8.0:.4f}")

    with open("spread-analysis.json", "w") as f:
        json.dump(out, f, indent=2)
    print("\nWrote spread-analysis.json")


if __name__ == "__main__":
    main()
