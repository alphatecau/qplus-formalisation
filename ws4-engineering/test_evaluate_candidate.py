"""Tests for evaluate_candidate.py (candidate definitions, standard library only)."""

import math
import unittest

from evaluate_candidate import (
    candidate_consequence,
    decode_matrix,
    embed_scalar,
    evaluate_candidate,
    generate_layer,
    generate_next_layer,
    global_state_id,
    is_equilibrium,
    layer_is_complete,
    matrix_trace,
    residual,
    sequence_123,
    sequence_369,
    weighted_x,
)


class ResidualTests(unittest.TestCase):
    def test_equilibrium_example_from_aegis_reply(self):
        # 3 + 6 - 3^2 = 0
        self.assertEqual(residual(3, 6, 3, 1), 0.0)
        self.assertTrue(is_equilibrium(3, 6, 3, 1))

    def test_non_equilibrium_case(self):
        self.assertEqual(residual(3, 6, 2, 1), 5.0)
        self.assertFalse(is_equilibrium(3, 6, 2, 1))

    def test_negative_sigma(self):
        self.assertEqual(residual(9, 6, 3, -1), -6.0)
        self.assertTrue(is_equilibrium(15, 6, 3, -1))

    def test_tolerance(self):
        self.assertTrue(is_equilibrium(3, 6, 3.0000000001, 1, tol=1e-6))
        self.assertFalse(is_equilibrium(3, 6, 3.1, 1, tol=1e-6))

    def test_invalid_sigma_values_rejected(self):
        for bad in (0, 2, -2, 100):
            with self.assertRaises(ValueError):
                residual(3, 6, 3, bad)

    def test_non_integer_sigma_rejected(self):
        for bad in (1.0, "1", True, None):
            with self.assertRaises(TypeError):
                residual(3, 6, 3, bad)

    def test_candidate_consequence(self):
        self.assertEqual(candidate_consequence(3, 6, 1), 3.0)
        self.assertAlmostEqual(candidate_consequence(2, 2, 1), 2.0)
        with self.assertRaises(ValueError):
            candidate_consequence(1, 6, -1)


class WeightedXTests(unittest.TestCase):
    def test_equal_weights_average(self):
        self.assertEqual(weighted_x(10, 20, 1, 1), 15.0)

    def test_weighted_result(self):
        self.assertAlmostEqual(weighted_x(0, 10, 3, 1), 2.5)

    def test_single_nonzero_weight(self):
        self.assertEqual(weighted_x(7, 99, 1, 0), 7.0)
        self.assertEqual(weighted_x(7, 99, 0, 2), 99.0)

    def test_zero_denominator_rejected(self):
        with self.assertRaises(ValueError):
            weighted_x(1, 2, 0, 0)

    def test_negative_weights_rejected(self):
        with self.assertRaises(ValueError):
            weighted_x(1, 2, -1, 2)
        with self.assertRaises(ValueError):
            weighted_x(1, 2, 1, -0.5)


class SequenceTests(unittest.TestCase):
    def test_369_sequence(self):
        self.assertEqual([sequence_369(n) for n in range(1, 10)], [3, 6, 9, 3, 6, 9, 3, 6, 9])

    def test_123_sequence(self):
        self.assertEqual([sequence_123(n) for n in range(1, 7)], [1, 2, 3, 1, 2, 3])

    def test_invalid_n_rejected(self):
        with self.assertRaises(ValueError):
            sequence_369(0)
        with self.assertRaises(TypeError):
            sequence_369(1.5)


class EmbeddingTests(unittest.TestCase):
    def test_round_trip(self):
        for x in (0.0, 1.0, -2.5, 42.25):
            for n in (1, 2, 3, 72):
                self.assertEqual(decode_matrix(embed_scalar(x, n)), x)

    def test_embedding_shape_and_values(self):
        m = embed_scalar(5, 3)
        self.assertEqual(m, ((5.0, 0.0, 0.0), (0.0, 5.0, 0.0), (0.0, 0.0, 5.0)))
        self.assertEqual(matrix_trace(m), 15.0)

    def test_decode_general_matrix(self):
        self.assertEqual(decode_matrix([[1, 99], [99, 3]]), 2.0)

    def test_invalid_matrices_rejected(self):
        with self.assertRaises(ValueError):
            decode_matrix([])
        with self.assertRaises(ValueError):
            decode_matrix([[1, 2], [3]])
        with self.assertRaises(TypeError):
            decode_matrix([[1, "x"], [0, 1]])
        with self.assertRaises(ValueError):
            embed_scalar(1, 0)


class LayerTests(unittest.TestCase):
    def test_global_state_ids(self):
        self.assertEqual(global_state_id(1, 1), 1)
        self.assertEqual(global_state_id(1, 72), 72)
        self.assertEqual(global_state_id(2, 1), 73)
        self.assertEqual(global_state_id(3, 72), 216)

    def test_layer_generation_counts_and_uniqueness(self):
        layer = generate_layer(2)
        self.assertEqual(len(layer), 72)
        ids = [record.global_id for record in layer]
        self.assertEqual(len(set(ids)), 72)
        self.assertEqual(ids, list(range(73, 145)))

    def test_incomplete_layer_not_complete(self):
        self.assertFalse(layer_is_complete(generate_layer(1)))

    def test_complete_layer_and_next_layer(self):
        layer = generate_layer(1, statuses=["recorded"] * 72)
        self.assertTrue(layer_is_complete(layer))
        nxt = generate_next_layer(layer)
        self.assertEqual(len(nxt), 72)
        self.assertEqual(nxt[0].global_id, 73)
        self.assertEqual(nxt[0].layer, 2)

    def test_carry_forward_statuses_complete(self):
        statuses = ["recorded"] * 70 + ["unresolved", "active-pending"]
        layer = generate_layer(1, statuses=statuses)
        self.assertTrue(layer_is_complete(layer))
        self.assertTrue(layer[-1].carries_forward)
        self.assertTrue(layer[-2].carries_forward)
        self.assertFalse(layer[0].carries_forward)

    def test_next_layer_rejected_when_incomplete(self):
        with self.assertRaises(ValueError):
            generate_next_layer(generate_layer(1))

    def test_invalid_layer_inputs_rejected(self):
        with self.assertRaises(ValueError):
            global_state_id(1, 73)
        with self.assertRaises(ValueError):
            global_state_id(0, 1)
        with self.assertRaises(ValueError):
            generate_layer(1, statuses=["recorded"] * 71)
        with self.assertRaises(ValueError):
            generate_layer(1, statuses=["unknown"] * 72)


class InvalidInputTests(unittest.TestCase):
    def test_non_numeric_inputs_rejected(self):
        with self.assertRaises(TypeError):
            residual("3", 6, 3, 1)
        with self.assertRaises(TypeError):
            weighted_x(None, 2, 1, 1)
        with self.assertRaises(TypeError):
            residual(True, 6, 3, 1)

    def test_non_finite_inputs_rejected(self):
        with self.assertRaises(ValueError):
            residual(math.inf, 6, 3, 1)
        with self.assertRaises(ValueError):
            residual(3, math.nan, 3, 1)
        with self.assertRaises(ValueError):
            weighted_x(1, 2, math.inf, 1)


class EvaluateCandidateTests(unittest.TestCase):
    def test_full_evaluation(self):
        result = evaluate_candidate(3, 6, 3, 1, 10, 20, 1, 1)
        self.assertEqual(result["residual"], 0.0)
        self.assertTrue(result["equilibrium"])
        self.assertEqual(result["X"], 15.0)


if __name__ == "__main__":
    unittest.main()
