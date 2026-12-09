"""Finite proof checks plus complete-Engine checks of the bounded embedding."""
import unittest

import numpy as np

from universe24.algebra.finite_gate import (
    BUILTIN_SPEC, compile_gate, gate_certificate, gate_specs,
    paired_class, polynomial, reciprocity_certificate, truth_table, _integer_reciprocal,
)
from universe24.core import Engine, GearType, State, Tensor
from universe24.model import G, ONSITE, coupling_tensor, edge_quartets


def _word(index):
    return tuple((index >> slot) & 1 for slot in range(4))


def _index(word):
    return sum(int(bit) << slot for slot, bit in enumerate(word))


def _map(bits, L, spec, inverse=False):
    """Independent finite permutation oracle; never advances Engine state."""
    table = truth_table(spec, inverse=inverse)
    permutation = G.inverses[ONSITE] if inverse else ONSITE
    channels = [G.multiplication[g][permutation] for g in range(48)]
    source = bits[channels] if inverse else bits
    result = np.empty_like(source)
    for quartet in edge_quartets(L):
        word = tuple(source[g, node] for g, node in quartet)
        for (g, node), bit in zip(quartet, table[_index(word)]):
            result[g, node] = bit
    return result if inverse else result[channels]


class FiniteGateTests(unittest.TestCase):
    def test_exhaustive_integer_gate_certificate(self):
        certificate = gate_certificate()
        self.assertEqual(certificate["distinct_gates"], 128)
        self.assertEqual(certificate["cyclic_word_orbits"], 6)
        self.assertEqual(certificate["maximum_polynomial_degree"], 3)
        self.assertEqual(certificate["polynomial_output_checks"], 16384)
        self.assertEqual(certificate["paired_holding_gates"], 64)
        self.assertEqual(certificate["paired_crossing_gates"], 64)
        self.assertTrue(all(type(value) is int for value in certificate.values()))
        tables = {truth_table(spec) for spec in gate_specs()}
        self.assertEqual(len(tables), 128)
        # Derive the cyclic orbits independently of the specification layout.
        remaining = set(range(16))
        orbits = []
        while remaining:
            word = _word(min(remaining))
            orbit = {_index(word[k:] + word[:k]) for k in range(4)}
            orbits.append((sum(word), len(orbit)))
            remaining -= orbit
        self.assertEqual(sorted(orbits), [(0, 1), (1, 4), (2, 2), (2, 4), (3, 4), (4, 1)])
        count = 1
        for _, length in orbits:
            count *= length
        self.assertEqual(count, len(tables))

    def test_builtin_compiles_to_identical_tensor(self):
        self.assertEqual(compile_gate(BUILTIN_SPEC).to_dict(), coupling_tensor().to_dict())
        self.assertEqual(polynomial(BUILTIN_SPEC),
                         ((1, (0, 1, 2)), (1, (3,)), (-1, (1, 2, 3))))

    def test_every_gate_has_only_the_two_paired_behaviors(self):
        for spec in gate_specs():
            forward = truth_table(spec)
            backward = truth_table(spec, inverse=True)
            for left in (0, 1):
                for right in (0, 1):
                    word = (left, right, left, right)
                    expected = word if paired_class(spec) == "holding" else (right, left, right, left)
                    self.assertEqual(forward[_index(word)], expected)
                    self.assertEqual(backward[_index(word)], expected)

    def test_only_four_linear_gates_have_full_polynomial_reciprocity(self):
        certificate = reciprocity_certificate()
        self.assertEqual(certificate["checked_complete_tensors"], 128)
        self.assertEqual(certificate["potential_reciprocal_gates"], 4)
        self.assertEqual(certificate["nonreciprocal_gates"], 124)
        self.assertEqual(certificate["nonlinear_gates"], 124)
        self.assertEqual(certificate["nonlinear_potential_reciprocal_gates"], 0)
        self.assertEqual(certificate["reciprocal_specifications"],
                         ((0, 0, 0, 0), (1, 1, 1, 1), (2, 2, 2, 0), (3, 3, 3, 1)))

    def test_integer_jacobian_check_handles_edge_translation_and_multiplicity(self):
        # Differentiating the repeated neighbor factor produces two equal
        # contributions.  Reversing the derivative shifts the origin by one
        # edge.  Neither a missing partner nor a wrong multiplicity may pass.
        gears = [GearType("left"), GearType("right")]
        squared = (0, 3, ((1, (1, 0, 0), "b"), (1, (1, 0, 0), "b")))
        partner = (1, 6, ((0, (-1, 0, 0), "b"), (1, (0, 0, 0), "b")))
        self.assertTrue(_integer_reciprocal(Tensor(gears, [squared, partner], strict_support=True)))
        self.assertFalse(_integer_reciprocal(Tensor(gears, [squared], strict_support=True)))
        wrong = (1, 3, partner[2])
        self.assertFalse(_integer_reciprocal(Tensor(gears, [squared, wrong], strict_support=True)))

    def test_prepared_sectors_are_bounded_on_full_engine_and_rewind(self):
        L = 3
        rng = np.random.default_rng(128)
        bits = rng.integers(0, 2, (48, L ** 3))
        carry = rng.integers(1, 6, bits.shape)
        # Nontrivial representatives of both paired classes, beyond the
        # built-in law.  All 128 finite tables were certified above.
        for spec in ((3, 2, 1, 0), (2, 3, 0, 1)):
            tensor = compile_gate(spec)
            self.assertEqual(tensor.G, 48)
            self.assertFalse(tensor.support_violations())
            engine = Engine(tensor)
            state = State(L, _map(bits, L, spec, inverse=True) + 1, bits + 1, carry)
            seed = state.copy()
            expected = bits.copy()
            for _ in range(6):
                expected = _map(expected, L, spec)
                state = engine.step(state)
                np.testing.assert_array_equal(state.b, expected + 1)
                np.testing.assert_array_equal(state.r, carry)
                self.assertTrue(np.all((state.a == 1) | (state.a == 2)))
                self.assertTrue(np.all((state.b == 1) | (state.b == 2)))
                self.assertEqual(int((state.b - 1).sum()), int(bits.sum()))
            self.assertTrue(engine.rewind(state, 6).same_as(seed))

    def test_invalid_specifications_are_rejected_before_compilation(self):
        for spec in ((1, 0, 1), (1, 0, 1, 2), (4, 0, 1, 1),
                     (True, 0, 1, 1), (1, 0, 1, 1.0), None):
            with self.assertRaises(ValueError):
                compile_gate(spec)
        with self.assertRaises(ValueError):
            polynomial(BUILTIN_SPEC, output=True)
        with self.assertRaises(ValueError):
            truth_table(BUILTIN_SPEC, inverse=1)
