"""Exact geometry, polynomial locality, sector preservation and replay."""
import unittest

import numpy as np

from universe24.algebra.geometric_coupling import geometry_coupling_tensor, PROBES
from universe24.core import Engine, State
from universe24.core.lattice import DIRECTIONS
from universe24.core.symmetry import act
from universe24.geometry import GeometryView, SCALE, displacement_numerator, dot
from universe24.model import coupling_tensor, prepare_occupation
from universe24.algebra.group_2o import group, rotate


class GeometryContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.base = Engine(coupling_tensor())
        cls.tensor = geometry_coupling_tensor()
        cls.engine = Engine(cls.tensor)

    def test_reciprocal_geometry_and_change(self):
        bits = np.zeros((48, 27), dtype=int)
        bits[0, 13] = 1
        seed = prepare_occupation(L=3, occupation=bits)
        after = self.base.step(seed)
        self.assertNotEqual(GeometryView(seed, 13).gram, GeometryView(after, 13).gram)
        for n in range(seed.N):
            for d in range(6):
                j = seed.lattice.neighbour(n, d)
                self.assertEqual(GeometryView(seed, n).bond(d),
                                 tuple(-x for x in GeometryView(seed, j).bond(d^1)))
        # Cubic rotations change the physical vector, not its norm.
        for k, r in enumerate(group().rotations):
            rotated = act(seed, k)
            site = seed.lattice.index(*rotate(r, seed.lattice.coords(13)))
            for d, e in enumerate(DIRECTIONS):
                target = DIRECTIONS.index(rotate(r, e))
                self.assertEqual(GeometryView(rotated, site).bond(target),
                                 rotate(r, GeometryView(seed, 13).bond(d)))

    def test_boolean_sector_preserved_and_rewind(self):
        rng = np.random.default_rng(24)
        seed = prepare_occupation(L=3, occupation=rng.integers(0, 2, (48, 27)),
                                  carry=rng.integers(1, 6, (48, 27)))
        before = seed
        for _ in range(3):
            expected = self.base.step(before)
            actual = self.engine.step(before)
            self.assertTrue(actual.same_as(expected))
            before = actual
        self.assertTrue(self.engine.rewind(before, 3).same_as(seed))

    def test_non_boolean_flux_oracle_and_inverse(self):
        rng = np.random.default_rng(240)
        shape = (48, 27)
        state = State(3, rng.integers(-2, 3, shape), rng.integers(-2, 4, shape),
                      rng.integers(0, 6, shape))
        base = self.base.inputs(state)
        actual = self.engine.inputs(state) - base
        expected = np.zeros(shape, dtype=object)
        p = [displacement_numerator(state, n) for n in range(state.N)]
        for g, v in enumerate(PROBES):
            for i in range(state.N):
                bi = int(state.b[g, i])
                qi = (bi-1)*(bi-2)
                for d, e in enumerate(DIRECTIONS):
                    j = state.lattice.neighbour(i, d)
                    bj = int(state.b[g, j])
                    qj = (bj-1)*(bj-2)
                    dp = tuple(y-x for x, y in zip(p[i], p[j]))
                    expected[g, i] += -2*dot(v, e)*dot(v, dp)*(qj-qi)
        np.testing.assert_array_equal(actual, expected)
        self.assertTrue(np.any(actual))
        self.assertTrue(np.all(actual.sum(axis=1) == 0))
        self.assertEqual(self.tensor.G, 48)
        self.assertTrue(all(m.degree <= 3 for m in self.tensor.monomials))
        self.assertTrue(all(f.field == "b" for m in self.tensor.monomials for f in m.factors))
        self.assertFalse(self.tensor.support_violations())
        self.assertTrue(self.engine.inverse_step(self.engine.step(state)).same_as(state))

    def test_transverse_geometry_changes_coupling(self):
        # g=0 probes the xy plane. On an x edge, moving its endpoint
        # transversely in y changes the correction even at fixed longitudinal projection.
        b = np.ones((48, 27), dtype=int)
        i = 13
        lat = State(3, b, b, b).lattice
        j = lat.neighbour(i, 0)
        b[0, j] = 3
        before = State(3, b.copy(), b.copy(), np.ones_like(b))
        after_b = b.copy()
        # Choose a y-directed channel different from g=0.
        from universe24.geometry import FRAMES
        h = FRAMES.index((0, 1, 0))
        after_b[h, j] += 1
        after = State(3, b.copy(), after_b, np.ones_like(b))
        v0, v1 = GeometryView(before, i).bond(0), GeometryView(after, i).bond(0)
        self.assertEqual(v0[0], v1[0])
        self.assertNotEqual(GeometryView(before, i).gram[0][2],
                            GeometryView(after, i).gram[0][2])
        correction = lambda s: int((self.engine.inputs(s)-self.base.inputs(s))[0, i])
        self.assertNotEqual(correction(before), correction(after))


if __name__ == "__main__":
    unittest.main()
