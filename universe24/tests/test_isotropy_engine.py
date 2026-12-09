"""Full Engine counterexample: dynamic embedding is not optical isotropy.

No external moving mesh, oracle stepping, random scattering, or floating point.
"""
from fractions import Fraction
import itertools
import unittest

import numpy as np

from universe24.algebra.geometric_coupling import geometry_coupling_tensor
from universe24.core import Engine
from universe24.geometry import SCALE, displacement_numerator
from universe24.model import coupling_tensor, prepare_occupation


def angular_moment(state, source):
    """Exact weighted fourth-order cubic harmonic of occupied physical rays.

    Use the candidate embedding in units of 1/SCALE, relative to the current
    source position. Called only in the no-wrap window. This is an occupation
    proxy, not an electromagnetic energy density or a proper-time observable.
    """
    p0 = displacement_numerator(state, state.lattice.index(*source))
    total, moment = 0, Fraction()
    rays = {}
    for i in range(state.N):
        q = sum(int(v)-1 for v in state.b[:, i])
        if q == 0:
            continue
        if q < 0:
            raise ValueError("Boolean occupation required")
        offset = tuple(x-y for x, y in zip(state.lattice.coords(i), source))
        p = displacement_numerator(state, i)
        d = tuple(SCALE*x+y-z for x, y, z in zip(offset, p, p0))
        norm2 = sum(x*x for x in d)
        if norm2 == 0:
            raise ValueError("undefined ray at source")
        rays[offset] = (d, q)
        moment += q*Fraction(sum(x**4 for x in d), norm2**2)
        total += q
    return moment/total - Fraction(3, 5), rays


class FullEngineIsotropyCounterexample(unittest.TestCase):
    def test_symmetric_point_source_remains_eight_rays(self):
        L = 7
        center = (L//2,)*3
        bits = np.zeros((48, L**3), dtype=int)
        source = (center[0]*L + center[1])*L + center[2]
        bits[:, source] = 1
        # Nonzero carries exercise exact replay. No halo or ongoing injection.
        seed = prepare_occupation(L=L, occupation=bits,
                                  carry=np.full(bits.shape, 5, dtype=int))
        baseline = Engine(coupling_tensor())
        candidate = Engine(geometry_coupling_tensor())
        frozen = moved = seed
        for t in range(1, 7):
            frozen = baseline.step(frozen)
            moved = candidate.step(moved)
            self.assertTrue(moved.same_as(frozen), t)
            self.assertTrue(np.all((moved.b == 1) | (moved.b == 2)))
            self.assertEqual(sum(int(v)-1 for v in moved.b.flat), 48)
            self.assertLessEqual(moved.max_abs().bit_length(), 2)
            if t in (1, 3, 6):
                a4, rays = angular_moment(moved, center)
                if t == 1:
                    self.assertEqual(len(rays), 6)
                    self.assertEqual(a4, Fraction(2, 5))
                    self.assertTrue(all(q == 8 for _, q in rays.values()))
                else:
                    n = t//3
                    corners = set(itertools.product((-n, n), repeat=3))
                    self.assertEqual(set(rays), corners)
                    for offset, (d, q) in rays.items():
                        self.assertEqual(q, 6)
                        # A radial displacement changes distance, not direction.
                        self.assertGreater(sum(x*y for x, y in zip(offset, d)), 0)
                        self.assertTrue(all(d[a]*offset[b] == d[b]*offset[a]
                                            for a in range(3) for b in range(3)))
                    self.assertEqual(a4, -Fraction(4, 15))
        self.assertTrue(candidate.rewind(moved, 6).same_as(seed))
        self.assertTrue(baseline.rewind(frozen, 6).same_as(seed))


if __name__ == "__main__":
    unittest.main()
