#!/usr/bin/env python3
"""Tests for Qplus-Quantum-Walk-Results-v1 (Workstream 3).

Run: python3 -m unittest test_quantum_walk -v
"""

import unittest

import numpy as np

import quantum_walk as qw


class TestCoins(unittest.TestCase):
    def test_fourier_coin_unitary(self):
        C = qw.fourier_coin()
        err = np.linalg.norm(C.conj().T @ C - np.eye(3))
        self.assertLess(err, 1e-12)

    def test_grover_coin_unitary(self):
        C = qw.grover_coin()
        err = np.linalg.norm(C.conj().T @ C - np.eye(3))
        self.assertLess(err, 1e-12)

    def test_fourier_coin_phases(self):
        # C3[1,1] / C3[0,0] = omega = e^{2 pi i / 3}; C3[1,2] / C3[0,0] = omega^2
        C = qw.fourier_coin()
        w = np.exp(2j * np.pi / 3)
        self.assertAlmostEqual(C[1, 1] / C[0, 0], w, places=12)
        self.assertAlmostEqual(C[1, 2] / C[0, 0], w ** 2, places=12)
        self.assertAlmostEqual(abs(C[0, 0]), 1 / np.sqrt(3), places=12)


class TestShift(unittest.TestCase):
    def test_shift_is_permutation(self):
        perm = qw.build_shift_permutation()
        self.assertEqual(sorted(perm.tolist()), list(range(qw.DIM)))

    def test_shift_moves(self):
        # coin 0: partition +1 (clockwise), radius unchanged, with wraparound
        self.assertEqual(qw.shift_target(qw.rp_to_pos(2, 6), 0),
                         qw.rp_to_pos(2, 7))
        self.assertEqual(qw.shift_target(qw.rp_to_pos(2, 11), 0),
                         qw.rp_to_pos(2, 0))
        # coin 2: partition -1 (anticlockwise), with wraparound
        self.assertEqual(qw.shift_target(qw.rp_to_pos(2, 6), 2),
                         qw.rp_to_pos(2, 5))
        self.assertEqual(qw.shift_target(qw.rp_to_pos(2, 0), 2),
                         qw.rp_to_pos(2, 11))
        # coin 1: radius +1 (outward), with wraparound at the outer radius
        self.assertEqual(qw.shift_target(qw.rp_to_pos(2, 6), 1),
                         qw.rp_to_pos(3, 6))
        self.assertEqual(qw.shift_target(qw.rp_to_pos(5, 6), 1),
                         qw.rp_to_pos(0, 6))

    def test_geometry_ring_major(self):
        # state 1 at (r=1, p=1); state 10 at (r=1, p=10); state 72 at (r=6, p=12)
        self.assertEqual(qw.pos_to_rp(0), (0, 0))
        self.assertEqual(qw.pos_to_rp(9), (0, 9))
        self.assertEqual(qw.pos_to_rp(71), (5, 11))
        self.assertEqual(qw.state_number(qw.START_POS), 31)


class TestEvolution(unittest.TestCase):
    def test_U_unitary_both_coins(self):
        for coin in (qw.fourier_coin(), qw.grover_coin()):
            U = qw.build_U(coin)
            err = np.linalg.norm(U.conj().T @ U - np.eye(qw.DIM))
            self.assertLess(err, 1e-10)

    def test_probability_conservation_50_steps(self):
        for coin_vec in (qw.COIN_SYMMETRIC, qw.COIN_LOCALISED):
            dists, max_err = qw.run_quantum(qw.fourier_coin(), coin_vec,
                                            steps=50)
            self.assertLess(max_err, 1e-12)
            self.assertTrue(np.all(dists >= -1e-15))

    def test_dense_U_matches_step_application(self):
        U = qw.build_U(qw.fourier_coin())
        perm = qw.build_shift_permutation()
        psi_dense = qw.initial_state(qw.COIN_SYMMETRIC)
        psi_step = qw.initial_state(qw.COIN_SYMMETRIC)
        for _ in range(15):
            psi_dense = U @ psi_dense
            psi_step = qw.apply_step(psi_step, qw.fourier_coin(), perm)
        self.assertLess(np.linalg.norm(psi_dense - psi_step), 1e-12)

    def test_initial_distribution_localised(self):
        dists, _ = qw.run_quantum(qw.fourier_coin(), qw.COIN_SYMMETRIC,
                                  steps=1)
        self.assertAlmostEqual(dists[0][qw.START_POS], 1.0, places=14)
        self.assertAlmostEqual(dists[0].sum(), 1.0, places=14)


class TestClassical(unittest.TestCase):
    def test_transition_rows_sum_to_one(self):
        T = qw.classical_transition()
        self.assertTrue(np.allclose(T.sum(axis=1), 1.0, atol=1e-15))
        self.assertTrue(np.all(T >= 0))

    def test_classical_conserves_probability(self):
        dists = qw.run_classical(steps=50)
        self.assertTrue(np.allclose(dists.sum(axis=1), 1.0, atol=1e-12))

    def test_classical_first_step(self):
        # after one step: 1/3 on each of the three neighbours of the start
        dists = qw.run_classical(steps=1)
        for coin in range(3):
            nb = qw.shift_target(qw.START_POS, coin)
            self.assertAlmostEqual(dists[1][nb], 1.0 / 3.0, places=14)


class TestMetrics(unittest.TestCase):
    def test_graph_distance(self):
        self.assertEqual(qw.graph_distance(qw.START_POS, qw.START_POS), 0)
        # opposite partition (6 steps either way), opposite radius (3)
        far = qw.rp_to_pos((qw.START_R0 + 3) % 6, (qw.START_P0 + 6) % 12)
        self.assertEqual(qw.graph_distance(qw.START_POS, far), 9)
        # wraparound: partition 12 to partition 1 is one step
        self.assertEqual(qw.graph_distance(qw.rp_to_pos(0, 11),
                                           qw.rp_to_pos(0, 0)), 1)

    def test_participation_ratio_bounds(self):
        dists, _ = qw.run_quantum(qw.fourier_coin(), qw.COIN_SYMMETRIC,
                                  steps=20)
        pr = qw.participation_ratio(dists)
        self.assertAlmostEqual(pr[0], 1.0, places=12)
        self.assertTrue(np.all(pr >= 1.0 - 1e-12))
        self.assertTrue(np.all(pr <= 72.0 + 1e-9))
        uniform = np.full((1, 72), 1.0 / 72)
        self.assertAlmostEqual(qw.participation_ratio(uniform)[0], 72.0,
                               places=10)

    def test_fit_exponent_recovers_power_law(self):
        t = np.arange(1, 30, dtype=float)
        slope, _, r2 = qw.fit_exponent(t, 3.0 * t ** 2)
        self.assertAlmostEqual(slope, 2.0, places=10)
        self.assertAlmostEqual(r2, 1.0, places=10)
        slope1, _, _ = qw.fit_exponent(t, 0.5 * t)
        self.assertAlmostEqual(slope1, 1.0, places=10)


class TestReproducibility(unittest.TestCase):
    def test_deterministic_reproducibility(self):
        d1, _ = qw.run_quantum(qw.fourier_coin(), qw.COIN_SYMMETRIC,
                               steps=30)
        d2, _ = qw.run_quantum(qw.fourier_coin(), qw.COIN_SYMMETRIC,
                               steps=30)
        self.assertTrue(np.array_equal(d1, d2))

    def test_seed_recorded(self):
        self.assertEqual(qw.SEED, 20261217)


if __name__ == "__main__":
    unittest.main()
