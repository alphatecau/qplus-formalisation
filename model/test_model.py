#!/usr/bin/env python3
"""Q+ Working Model v1.0 — test suite. Run: python3 -m unittest test_model -v"""

import math
import unittest

import numpy as np

import qplus_model as q


class GeometryTests(unittest.TestCase):
    def test_ring_major_bijection(self):
        self.assertEqual(sorted(q.ring_major(s) for s in range(1, 73)),
                         sorted((r, p) for r in range(1, 7) for p in range(1, 13)))

    def test_orientation_anchors(self):
        self.assertEqual(q.spoke_angle_deg(q.ring_major(1)[1]), 0)
        self.assertEqual(q.spoke_angle_deg(q.ring_major(10)[1]), 90)

    def test_global_id_roundtrip(self):
        for L in (1, 2, 10):
            for s in (1, 36, 72):
                n = q.global_id(L, s)
                self.assertEqual(((n - 1) // 72 + 1, (n - 1) % 72 + 1), (L, s))

    def test_graph_distance_bounds(self):
        ds = [q.graph_distance(0, p) for p in range(72)]
        self.assertEqual(max(ds), 9)
        self.assertEqual(q.graph_distance(5, 5), 0)

    def test_mean_and_rms_distance(self):
        ds = [q.graph_distance(i, j) for i in range(72) for j in range(72)]
        self.assertAlmostEqual(float(np.mean(ds)), 4.5)
        self.assertAlmostEqual(float(np.sqrt(np.mean(np.square(ds)))),
                               4.932882862316247, places=12)


class ResidueTests(unittest.TestCase):
    def test_digital_root(self):
        self.assertEqual([q.digital_root(n) for n in (1, 9, 10, 18, 72)],
                         [1, 9, 1, 9, 9])

    def test_sector_sizes(self):
        self.assertEqual(len(q.SECTOR_369), 24)
        self.assertEqual(len(q.SECTOR_UNIT), 48)

    def test_primes(self):
        self.assertEqual(len(q.PRIMES_72), 20)
        self.assertEqual(sorted({q.ring_major(s)[1] for s in q.PRIMES_72 if s > 3}),
                         [1, 5, 7, 11])

    def test_letter_value_map(self):
        self.assertEqual([q.letter_value(c) for c in "ABCDEFGHIJ"],
                         [1, 2, 3, 4, 5, 6, 7, 8, 9, 1])

    def test_blue_register_and_36_closure(self):
        self.assertEqual(q.blue_mark(1), "A")
        self.assertEqual(q.blue_mark(26), "Z")
        self.assertEqual(q.blue_mark(36), "0")
        self.assertEqual([q.superscript_36(n) for n in range(27, 37)],
                         [1, 2, 3, 4, 5, 6, 7, 8, 9, 0])
        self.assertTrue(q.is_cycle_closure(36))
        self.assertFalse(q.is_cycle_closure(35))

    def test_sequences(self):
        self.assertEqual([q.seq_value(n) for n in range(1, 7)], [3, 6, 9, 3, 6, 9])
        self.assertEqual([q.saturating_369(n) for n in range(1, 7)],
                         [3, 6, 9, 9, 9, 9])
        self.assertEqual([q.coupling_ramp(t) for t in (1, 2, 3, 9)],
                         [1 / 3, 2 / 3, 1.0, 1.0])

    def test_grand_cycle(self):
        self.assertEqual(q.T_GRAND_CYCLE, 6936)
        self.assertEqual(q.grand_cycle_phase(6936), 0)


class OperatorTests(unittest.TestCase):
    def test_doubling_is_permutation_and_sector_preserving(self):
        D = q.doubling_permutation()
        self.assertEqual(sorted(D.tolist()), list(range(72)))
        for i in range(72):
            self.assertEqual(q.digital_root(int(D[i]) + 1) in (3, 6, 9),
                             q.digital_root(i + 1) in (3, 6, 9))

    def test_doubling_residue_action(self):
        D = q.doubling_permutation()
        for i in range(72):
            expect = (2 * ((i + 1) % 9)) % 9
            got = (int(D[i]) + 1) % 9
            self.assertEqual(got, expect)

    def test_gamma_shifts_residue_by_two(self):
        G = q.gamma_permutation()
        for i in range(72):
            self.assertEqual((int(G[i]) + 1) % 9, ((i + 1) % 9 + 2) % 9)

    def test_gamma_moves_24_unit_states_into_369(self):
        G = q.gamma_permutation()
        moves = sum(1 for s in q.SECTOR_UNIT if int(G[s - 1]) + 1 in q.SECTOR_369)
        self.assertEqual(moves, 24)

    def test_shift_is_permutation(self):
        self.assertEqual(sorted(q.shift_permutation().tolist()), list(range(216)))

    def test_coins_unitary(self):
        for C in (q.fourier_coin(), q.grover_coin()):
            err = np.linalg.norm(C.conj().T @ C - np.eye(3))
            self.assertLess(err, 1e-12)

    def test_step_unitary(self):
        U = q.step_unitary(3)
        self.assertLess(np.linalg.norm(U.conj().T @ U - np.eye(216)), 1e-10)

    def test_coupling_unitary_theta0_is_identity(self):
        U = q.coupling_unitary(0.0)
        self.assertLess(np.linalg.norm(U - np.eye(216)), 1e-12)

    def test_prime_phase_unitary(self):
        U = q.prime_phase_unitary()
        self.assertLess(np.linalg.norm(U.conj().T @ U - np.eye(216)), 1e-12)


class EquationTests(unittest.TestCase):
    def test_residual_equilibrium(self):
        self.assertEqual(q.residual(3, 6, 3, +1), 0.0)
        self.assertEqual(q.residual(12, 3, 3, -1), 0.0)
        self.assertEqual(q.residual(3, 6, 2, +1), 5.0)

    def test_consequence_target(self):
        self.assertEqual(q.consequence_target(3, 6, +1), (3.0, True))
        self.assertEqual(q.consequence_target(3, 6, -1), (0.0, False))

    def test_phi_invertible(self):
        self.assertAlmostEqual(q.phi_map(3.0, 2.0, 1.0), 7.0)
        with self.assertRaises(ValueError):
            q.phi_map(3.0, 0.0, 1.0)

    def test_weighted_g(self):
        self.assertAlmostEqual(q.weighted_g(10, 3, 4, 1), 8.5)
        with self.assertRaises(ValueError):
            q.weighted_g(10, 0, 4, 0)

    def test_relaxation_geometric(self):
        cs, rs = q.relax_series(3.0, 6.0, +1, 80, c0=0.0)
        self.assertLess(abs(rs[-1]), 1e-8)
        self.assertAlmostEqual(abs(rs[61] / rs[60]), 0.75, places=3)

    def test_relaxation_unattainable_floor(self):
        _, rs = q.relax_series(3.0, 6.0, -1, 80, c0=1.0)
        self.assertAlmostEqual(rs[-1], -3.0, places=9)

    def test_evaluate_unattainable_true_residual_and_sign(self):
        c = q.evaluate(3, 6, -1, 10, 1, 4, 1, c_prev=2.0)
        self.assertEqual(c.status, "0_U")
        self.assertAlmostEqual(c.c_value, 1.5)            # decayed: 2*(1-eta)
        self.assertAlmostEqual(c.residual_value, -3.0 - 1.5 ** 2)
        self.assertEqual(c.root_sign, 1)

    def test_evaluate_records_root_sign(self):
        c = q.evaluate(3, 6, +1, 10, 1, 4, 1, c_prev=-3.0)
        self.assertEqual(c.root_sign, -1)
        self.assertAlmostEqual(c.c_value, -1.5)

    def test_evaluate_statuses(self):
        c = q.evaluate(3, 6, +1, 10, 1, 4, 1, c_prev=3.0)
        self.assertEqual(c.status, "Recorded")
        c2 = q.evaluate(3, 6, -1, 10, 1, 4, 1)
        self.assertEqual(c2.status, "0_U")
        self.assertIsNone(c2.x_num)

    def test_diagram_matrix_det_zero(self):
        for x, y, z in ((4, 2, 5), (0, 0, 0), (1.5, -2, 7)):
            self.assertAlmostEqual(float(np.linalg.det(q.diagram_M(x, y, z))),
                                   0.0, places=9)

    def test_diagram_decode(self):
        S = q.diagram_M(4, 2, 5) + q.diagram_N()
        self.assertAlmostEqual(q.decode_matrix(S), 7.539344662916631, places=12)

    def test_embed_decode_roundtrip(self):
        self.assertAlmostEqual(q.decode_matrix(q.embed_scalar(2.5, 3)), 2.5)


class KMatrixTests(unittest.TestCase):
    def test_k_adjacency_degree(self):
        K = q.k_adjacency()
        self.assertTrue(np.all(K.sum(axis=1) == 4))
        self.assertTrue(np.allclose(K, K.T))

    def test_k_transition_stochastic(self):
        T = q.k_transition()
        self.assertTrue(np.all(T >= 0))
        self.assertTrue(np.allclose(T.sum(axis=1), 1.0))

    def test_u_k_unitary_and_distinct_from_stochastic(self):
        U = q.u_k()
        self.assertLess(np.linalg.norm(U.conj().T @ U - np.eye(216)), 1e-10)
        self.assertTrue(np.any(np.abs(U.imag) > 0.01))  # not a stochastic matrix

    def test_k_relevance_range(self):
        K = q.k_relevance()
        self.assertTrue(np.all((K > 0) & (K <= 1)))
        self.assertTrue(np.allclose(np.diag(K), 1.0))


class DynamicsTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.dists, cls.psis = q.run_quantum(100)
        cls.classical = q.run_classical(100)

    def test_probability_conservation(self):
        self.assertLess(float(np.max(np.abs(self.dists.sum(axis=1) - 1))), 1e-12)

    def test_bare_walk_light_cone(self):
        d, _ = q.run_quantum(30, coupling=False, prime=False)
        for t in range(31):
            far = q.DIST_FROM_START > t
            self.assertTrue(np.all(d[t][far] <= 1e-15))

    def test_return_probability_parity_bare(self):
        d, _ = q.run_quantum(20, coupling=False, prime=False)
        for t in range(1, 20, 2):
            self.assertAlmostEqual(float(d[t][q.START_POS]), 0.0, places=12)

    def test_classical_converges_uniform_parity(self):
        self.assertAlmostEqual(float(self.classical[100][q.START_POS]),
                               2 / 72, places=4)

    def test_sector_mass_bounds(self):
        m = q.sector_mass(self.dists)
        self.assertTrue(np.all((m >= 0) & (m <= 1)))

    def test_entropy_bounds(self):
        for d in self.dists[::10]:
            h = q.shannon_entropy(d)
            self.assertGreaterEqual(h, -1e-12)
            self.assertLessEqual(h, math.log2(72) + 1e-9)

    def test_von_neumann_bounds(self):
        for p in self.psis[::10]:
            s = q.reduced_coin_entropy(p)
            self.assertGreaterEqual(s, -1e-12)
            self.assertLessEqual(s, math.log2(3) + 1e-9)

    def test_dephased_entropy_monotone(self):
        s = q.dephased_entropy_series(15)
        for t in range(len(s) - 1):
            self.assertGreaterEqual(s[t + 1], s[t] - 1e-9)

    def test_eigenphase_ratio_near_cue(self):
        r = q.eigenphase_spacing_ratio(q.step_unitary(3))
        self.assertGreater(r, 0.5)
        self.assertLess(abs(r - 0.6027), abs(r - 0.3863))

    def test_walk_driven_equilibrium(self):
        m = q.sector_mass(self.dists)
        c = 0.0
        res = []
        for t in range(101):
            A, B = 10 * (1 - m[t]), 10 * m[t]
            target, ok = q.consequence_target(A, B, +1)
            self.assertTrue(ok)
            c += q.ETA * (target - c)
            res.append(q.residual(A, B, c, +1))
        self.assertLess(max(abs(x) for x in res[20:]), 0.05)


class LayerTests(unittest.TestCase):
    def test_transition_refused_when_incomplete(self):
        lay = q.Layer(1)
        for s in range(1, 72):
            lay.record(s, "pending")
        with self.assertRaises(RuntimeError):
            lay.transition()

    def test_transition_and_carry_forward(self):
        lay = q.Layer(1)
        for s in range(1, 73):
            lay.record(s, "pending" if s % 4 == 0 else "resolved")
        nxt = lay.transition()
        self.assertEqual(nxt.number, 2)
        self.assertEqual(sorted(nxt.status), [s for s in range(1, 73) if s % 4 == 0])
        self.assertEqual(len(lay.history), 1)
        self.assertEqual(lay.transitions[0]["event"], "0_L")

    def test_record_rejects_invalid_states(self):
        lay = q.Layer(1)
        for bad in (0, 73, 100, -1):
            with self.assertRaises(ValueError):
                lay.record(bad, "resolved")
        for s in range(100, 172):
            with self.assertRaises(ValueError):
                lay.record(s, "resolved")
        self.assertFalse(lay.complete())

    def test_transition_fires_once(self):
        lay = q.Layer(1)
        for s in range(1, 73):
            lay.record(s, "resolved")
        lay.transition()
        with self.assertRaises(RuntimeError):
            lay.transition()

    def test_history_append_only(self):
        lay = q.Layer(1)
        for s in range(1, 73):
            lay.record(s, "resolved")
        lay.snapshot()
        snap = dict(lay.history[0])
        lay.record(3, "pending")
        self.assertEqual(lay.history[0], snap)


class MotifTests(unittest.TestCase):
    def test_27_nodes(self):
        self.assertEqual(len(q.motif_nodes()), 27)

    def test_representatives_distinct_and_sector_classes(self):
        reps = [q.motif_representative(n) for n in q.motif_nodes()]
        self.assertEqual(len(set(reps)), 27)
        sector_nodes = [n for n in q.motif_nodes() if n[0] == 0]
        self.assertEqual(len(sector_nodes), 9)
        for n in sector_nodes:
            self.assertIn(q.digital_root(q.motif_representative(n)), (3, 6, 9))
        # classes partition the 72 states
        all_states = [s for n in q.motif_nodes() for s in q.motif_class(n)]
        self.assertEqual(sorted(all_states), list(range(1, 73)))

    def test_adjacency_hamming_degrees(self):
        A = q.motif_adjacency()
        self.assertTrue(np.all(A.sum(axis=1) == 6))
        self.assertTrue(np.allclose(A, A.T))


class RobustnessTests(unittest.TestCase):
    def test_zero_coin_vector_raises(self):
        with self.assertRaises(ValueError):
            q.initial_state(np.zeros(3, dtype=complex))

    def test_origin_state(self):
        self.assertEqual(q.ORIGIN_STATE, 31)


class DiagnosticTests(unittest.TestCase):
    def test_ballistic_vs_diffusive(self):
        diag = q.diagnostic_variances(steps=12)
        ts = list(range(2, 13))
        qexp, _ = q.fit_exponent(ts, [diag["quantum"][t - 1][0] for t in ts])
        cexp, _ = q.fit_exponent(ts, [diag["classical"][t - 1][0] for t in ts])
        self.assertGreater(qexp, 1.6)
        self.assertAlmostEqual(cexp, 1.0, places=3)


if __name__ == "__main__":
    unittest.main()
