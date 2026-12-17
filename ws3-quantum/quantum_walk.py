#!/usr/bin/env python3
"""Qplus-Quantum-Walk-Results-v1 — Workstream 3 reference implementation.

Discrete-time coined quantum walk on H = C^72 (x) C^3 (216-dimensional),
over the 72-state ring-major geometry verified in Workstream 2
(Qplus-Geometry-Model-v1). Candidate implementation by Shannon Gill, for
Russell White's adjudication. Nothing here is presented as the original
specification, and nothing here is a physical quantum system: this is a
classical numerical simulation of a candidate quantum model.

Geometry (Workstream 2, ring-major): state s (1..72) sits at radius
r = floor((s-1)/12)+1 (1..6) and partition p = ((s-1) mod 12)+1 (1..12),
partition 1 at east, partitions increasing clockwise. Internally this
module uses 0-based coordinates: position index pos = r0*12 + p0 with
r0 in 0..5, p0 in 0..11, so s = pos + 1.

Basis ordering: index = pos*3 + coin, coin in {0, 1, 2}.

Conditional shift S (candidate rule, stated explicitly):
  coin 0: advance one partition clockwise, same radius: p0 -> (p0+1) mod 12
  coin 1: move one radius outward:                     r0 -> (r0+1) mod 6
  coin 2: advance one partition anticlockwise:         p0 -> (p0-1) mod 12
Boundary rule: periodic (wraparound) in both coordinates. The partition
direction is a ring by construction, so wraparound there is geometric.
For the radius, wraparound is forced by unitarity for this coin set: S
must be a permutation of the 216 basis states; coins 0 and 2 already map
bijectively onto their own sectors, so coin 1 must map bijectively onto
the coin-1 sector, and the only outward radial map with that property is
the cyclic shift (a reflecting map r -> r+1 with 5 -> 4 collides at
r = 4 and leaves r = 0 unhit). S preserves the coin index, so S is a
permutation matrix, hence unitary; this is proved by construction and
verified numerically below.

Coins:
  Fourier coin C3 = (1/sqrt(3)) [[1,1,1],[1,w,w^2],[1,w^2,w]], w = e^{2pi i/3}
    (phases 0, 2pi/3, 4pi/3), as proposed in the Aegis reply Q22.
  Grover coin G = (2/3) J - I (variant), J the all-ones matrix.

Evolution: U = S (I_72 (x) C). One step: apply the coin at every position,
then apply the conditional shift.

Classical comparison: random walk on the same 72-state torus graph with
transition probabilities 1/3 to each of the three moves above (same
boundary rule).

Spread measure: mean squared graph distance from the start state, graph
distance on the 12x6 torus with adjacency partition +-1, radius +-1
(maximum distance 9). Growth exponents are fitted on log-log axes over a
stated pre-saturation window; saturation values are reported alongside.

Runs are deterministic (unitary evolution has no randomness); the seed
below governs only the random test vectors used in the unitarity
spot-checks, and is recorded for reproducibility.
"""

import json
import math

import numpy as np

SEED = 20261217
N_PARTITIONS = 12
N_RADII = 6
N_POS = N_PARTITIONS * N_RADII          # 72
N_COIN = 3
DIM = N_POS * N_COIN                    # 216
STEPS = 100

START_R0, START_P0 = 2, 6               # radius 3, partition 7 (1-based)
START_POS = START_R0 * N_PARTITIONS + START_P0   # 30 -> state 31


# ---------------------------------------------------------------- geometry
def pos_to_rp(pos):
    return divmod(pos, N_PARTITIONS)    # (r0, p0)


def rp_to_pos(r0, p0):
    return r0 * N_PARTITIONS + p0


def state_number(pos):
    return pos + 1


def graph_distance(pos_a, pos_b):
    """Torus graph distance: partition +-1 and radius +-1 adjacency."""
    ra, pa = pos_to_rp(pos_a)
    rb, pb = pos_to_rp(pos_b)
    dp = min((pa - pb) % N_PARTITIONS, (pb - pa) % N_PARTITIONS)
    dr = min((ra - rb) % N_RADII, (rb - ra) % N_RADII)
    return dp + dr


DIST_FROM_START = np.array([graph_distance(p, START_POS) for p in range(N_POS)],
                           dtype=float)


# ------------------------------------------------------------------- coins
def fourier_coin():
    w = np.exp(2j * np.pi / 3)
    return np.array([[1, 1, 1], [1, w, w ** 2], [1, w ** 2, w]],
                    dtype=complex) / np.sqrt(3)


def grover_coin():
    return (2.0 / 3.0) * np.ones((3, 3), dtype=complex) - np.eye(3)


# ------------------------------------------------------------------- shift
def shift_target(pos, coin):
    """Destination position of basis state |pos, coin> under S."""
    r0, p0 = pos_to_rp(pos)
    if coin == 0:      # clockwise one partition
        return rp_to_pos(r0, (p0 + 1) % N_PARTITIONS)
    if coin == 1:      # outward one radius (wraparound)
        return rp_to_pos((r0 + 1) % N_RADII, p0)
    if coin == 2:      # anticlockwise one partition
        return rp_to_pos(r0, (p0 - 1) % N_PARTITIONS)
    raise ValueError(coin)


def build_shift_permutation():
    """perm[i] = index j such that S|i> = |j>. Coin index preserved."""
    perm = np.empty(DIM, dtype=int)
    for pos in range(N_POS):
        for coin in range(N_COIN):
            perm[pos * N_COIN + coin] = shift_target(pos, coin) * N_COIN + coin
    return perm


def build_U(coin):
    """U = S (I_72 (x) C) as a dense 216x216 matrix."""
    coin_block = np.kron(np.eye(N_POS), coin)
    perm = build_shift_permutation()
    S = np.zeros((DIM, DIM), dtype=complex)
    S[perm, np.arange(DIM)] = 1.0       # S|i> = |perm[i]>
    return S @ coin_block


def apply_step(psi, coin, perm):
    """One walk step without forming U: coin per position, then shift."""
    psi = psi.reshape(N_POS, N_COIN) @ coin.T
    out = np.empty_like(psi.reshape(-1))
    out[perm] = psi.reshape(-1)
    return out


# -------------------------------------------------------------- initial states
def initial_state(coin_vec):
    psi = np.zeros(DIM, dtype=complex)
    psi[START_POS * N_COIN: START_POS * N_COIN + N_COIN] = coin_vec
    return psi / np.linalg.norm(psi)


COIN_SYMMETRIC = np.array([1, 1, 1], dtype=complex) / np.sqrt(3)
COIN_LOCALISED = np.array([1, 0, 0], dtype=complex)


# ---------------------------------------------------------------- evolution
def position_distribution(psi):
    return np.sum(np.abs(psi.reshape(N_POS, N_COIN)) ** 2, axis=1)


def run_quantum(coin, coin_vec, steps=STEPS):
    """Returns (distributions, max_probability_error).

    distributions[t] is the 72-vector of position probabilities after t
    steps; distributions[0] is the initial distribution.
    """
    perm = build_shift_permutation()
    psi = initial_state(coin_vec)
    dists = [position_distribution(psi)]
    max_err = abs(dists[0].sum() - 1.0)
    for _ in range(steps):
        psi = apply_step(psi, coin, perm)
        d = position_distribution(psi)
        max_err = max(max_err, abs(d.sum() - 1.0))
        dists.append(d)
    return np.array(dists), max_err


def classical_transition():
    """72x72 row-stochastic matrix: 1/3 to each of the three moves."""
    T = np.zeros((N_POS, N_POS))
    for pos in range(N_POS):
        for coin in range(N_COIN):
            T[pos, shift_target(pos, coin)] += 1.0 / 3.0
    return T


def run_classical(steps=STEPS):
    T = classical_transition()
    p = np.zeros(N_POS)
    p[START_POS] = 1.0
    dists = [p.copy()]
    for _ in range(steps):
        p = p @ T
        dists.append(p.copy())
    return np.array(dists)


# ------------------------------------------------------------------ metrics
def mean_squared_distance(dists):
    return dists @ (DIST_FROM_START ** 2)


def participation_ratio(dists):
    return 1.0 / np.sum(dists ** 2, axis=1)


def return_probability(dists):
    return dists[:, START_POS]


def fit_exponent(times, values):
    """Least-squares slope of log(values) vs log(times); returns
    (slope, standard_error, r_squared)."""
    x = np.log(np.asarray(times, dtype=float))
    y = np.log(np.asarray(values, dtype=float))
    A = np.vstack([x, np.ones_like(x)]).T
    coef, residuals, _, _ = np.linalg.lstsq(A, y, rcond=None)
    slope, intercept = coef
    y_hat = slope * x + intercept
    ss_res = float(np.sum((y - y_hat) ** 2))
    ss_tot = float(np.sum((y - y.mean()) ** 2))
    r2 = 1.0 - ss_res / ss_tot if ss_tot > 0 else float("nan")
    dof = max(len(x) - 2, 1)
    s_err = math.sqrt(ss_res / dof / float(np.sum((x - x.mean()) ** 2)))
    return float(slope), float(s_err), float(r2)


# --------------------------------------------------------------------- main
def main():
    rng = np.random.default_rng(SEED)
    results = {"seed": SEED, "steps": STEPS,
               "start_state": state_number(START_POS),
               "start_radius_1based": START_R0 + 1,
               "start_partition_1based": START_P0 + 1,
               "boundary_rule": "periodic (wraparound) in partition and radius",
               "shift_rule": "coin0: partition+1 (clockwise); coin1: radius+1 "
                             "(outward); coin2: partition-1 (anticlockwise)"}

    print("Qplus-Quantum-Walk-Results-v1 — reference run")
    print("=" * 64)
    print(f"Hilbert space: C^72 (x) C^3, dim {DIM}; start state "
          f"{state_number(START_POS)} (radius {START_R0 + 1}, "
          f"partition {START_P0 + 1}); steps {STEPS}; seed {SEED}")

    # ---- structural verification
    perm = build_shift_permutation()
    is_perm = sorted(perm.tolist()) == list(range(DIM))
    print(f"\n[check] shift is a permutation of {DIM} basis states: {is_perm}")
    assert is_perm
    results["shift_is_permutation"] = bool(is_perm)

    coins = {"fourier": fourier_coin(), "grover": grover_coin()}
    results["coins"] = {}
    for name, C in coins.items():
        err_c = float(np.linalg.norm(C.conj().T @ C - np.eye(3)))
        U = build_U(C)
        err_u = float(np.linalg.norm(U.conj().T @ U - np.eye(DIM)))
        # spot-check: norm preservation on random vectors
        worst = 0.0
        for _ in range(20):
            v = rng.normal(size=DIM) + 1j * rng.normal(size=DIM)
            v /= np.linalg.norm(v)
            worst = max(worst, abs(np.linalg.norm(U @ v) - 1.0))
        print(f"[check] {name} coin: ||C^dag C - I||_F = {err_c:.3e}; "
              f"||U^dag U - I||_F = {err_u:.3e}; "
              f"worst norm deviation (20 random vectors) = {worst:.3e}")
        assert err_c < 1e-12 and err_u < 1e-10
        results["coins"][name] = {"coin_unitarity_error": err_c,
                                  "U_unitarity_error": err_u,
                                  "worst_norm_deviation": worst}

    # dense-U vs step-application agreement (internal consistency)
    U = build_U(coins["fourier"])
    psi = initial_state(COIN_SYMMETRIC)
    psi_dense = psi.copy()
    psi_step = psi.copy()
    for _ in range(10):
        psi_dense = U @ psi_dense
        psi_step = apply_step(psi_step, coins["fourier"], perm)
    agree = float(np.linalg.norm(psi_dense - psi_step))
    print(f"[check] dense U vs step application, 10 steps: "
          f"||difference|| = {agree:.3e}")
    assert agree < 1e-12
    results["dense_vs_step_difference_10_steps"] = agree

    # ---- runs
    runs = {}
    for label, coin_name, coin_vec in [
            ("fourier_symmetric", "fourier", COIN_SYMMETRIC),
            ("fourier_localised_coin", "fourier", COIN_LOCALISED),
            ("grover_symmetric", "grover", COIN_SYMMETRIC)]:
        dists, max_err = run_quantum(coins[coin_name], coin_vec)
        runs[label] = dists
        print(f"[check] {label}: max probability-conservation error over "
              f"{STEPS} steps = {max_err:.3e}")
        assert max_err < 1e-12
        results.setdefault("runs", {})[label] = {
            "coin": coin_name,
            "max_probability_error": max_err}

    classical = run_classical()
    runs["classical"] = classical
    row_err = float(np.max(np.abs(classical_transition().sum(axis=1) - 1.0)))
    print(f"[check] classical transition rows sum to 1: max error {row_err:.3e}")
    assert row_err < 1e-15
    results["classical_row_sum_error"] = row_err

    # ---- spread analysis
    msd = {k: mean_squared_distance(v) for k, v in runs.items()}
    msd_uniform = float(np.mean(DIST_FROM_START ** 2))
    plateau = {k: float(np.mean(v[80:101])) for k, v in msd.items()}

    # pre-saturation window: steps 1..T where quantum (fourier_symmetric)
    # MSD stays at or below 50% of the uniform-distribution MSD.
    q = msd["fourier_symmetric"]
    T_fit = 1
    for t in range(1, STEPS + 1):
        if q[t] <= 0.5 * msd_uniform:
            T_fit = t
        else:
            break
    print(f"\nUniform-distribution MSD (saturation reference): "
          f"{msd_uniform:.4f}")
    print(f"Pre-saturation fit window: t = 1..{T_fit} "
          f"(quantum MSD <= 50% of uniform MSD)")

    results["spread"] = {"msd_uniform": msd_uniform,
                         "fit_window": [1, T_fit], "runs": {}}
    times = np.arange(1, T_fit + 1)
    for label in runs:
        slope, s_err, r2 = fit_exponent(times, msd[label][1:T_fit + 1])
        # sensitivity: fixed windows
        s10, _, _ = fit_exponent(np.arange(1, 11), msd[label][1:11])
        s20, _, _ = fit_exponent(np.arange(1, 21), msd[label][1:21])
        results["spread"]["runs"][label] = {
            "exponent_presaturation": slope,
            "exponent_standard_error": s_err,
            "fit_r_squared": r2,
            "exponent_t1_10": s10,
            "exponent_t1_20": s20,
            "msd_plateau_steps_80_100": plateau[label],
            "msd_at_steps": {str(t): float(msd[label][t])
                             for t in (1, 2, 3, 5, 10, 20, 50, 100)}}
        print(f"{label:24s} exponent (t=1..{T_fit}): {slope:.3f} "
              f"+/- {s_err:.3f} (R^2={r2:.4f}); t=1..10: {s10:.3f}; "
              f"t=1..20: {s20:.3f}; plateau MSD: {plateau[label]:.3f}")

    # ---- return probability and participation ratio
    print("\nReturn probability P(start) and participation ratio:")
    print(f"{'step':>5} " + " ".join(f"{k:>22}" for k in runs))
    results["return_probability"] = {}
    results["participation_ratio"] = {}
    for label, dists in runs.items():
        rp = return_probability(dists)
        pr = participation_ratio(dists)
        results["return_probability"][label] = {
            str(t): float(rp[t]) for t in (0, 1, 2, 3, 5, 10, 20, 50, 100)}
        results["participation_ratio"][label] = {
            str(t): float(pr[t]) for t in (0, 1, 2, 3, 5, 10, 20, 50, 100)}
    for t in (0, 1, 2, 3, 5, 10, 20, 50, 100):
        row = " ".join(
            f"{return_probability(runs[k])[t]:10.4f}/"
            f"{participation_ratio(runs[k])[t]:9.2f} " for k in runs)
        print(f"{t:>5} {row}")
    print("(each cell: return probability / participation ratio)")

    # ---- radius marginals at selected steps (fourier_symmetric)
    print("\nProbability by radius (fourier_symmetric):")
    results["radius_marginals_fourier_symmetric"] = {}
    for t in (0, 5, 10, 20, 50, 100):
        d = runs["fourier_symmetric"][t].reshape(N_RADII, N_PARTITIONS)
        marg = d.sum(axis=1)
        results["radius_marginals_fourier_symmetric"][str(t)] = \
            [float(x) for x in marg]
        print(f"  t={t:3d}: " + " ".join(f"r{r + 1}:{marg[r]:.3f}"
                                         for r in range(N_RADII)))

    # ---- save distributions for entropy.py and cross-checks
    np.savez_compressed(
        "distributions.npz",
        **{k: v for k, v in runs.items()},
        dist_from_start=DIST_FROM_START)

    with open("results.json", "w") as f:
        json.dump(results, f, indent=2)
    print("\nWrote results.json and distributions.npz")
    print("All asserted checks passed.")


if __name__ == "__main__":
    main()
