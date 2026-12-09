"""Verify the reciprocal candidate on the actual Engine; retain failures."""
import unittest
import numpy as np

from universe24.core import Engine
from universe24.core.reciprocity import check_reciprocity
from universe24.algebra.intrinsic_metric import (
    C, PAIRS, TURN, intrinsic_tensor, reference_inputs, co_metric,
    shared_length_squared, angle_gram, prepare_probe,
)
from universe24.system.einstein_audit import d, divergence, einstein8, trace_reversed_twice


class IntrinsicMetricTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tensor=intrinsic_tensor()
        cls.engine=Engine(cls.tensor)

    def test_exact_polynomial_contract(self):
        self.assertEqual(self.tensor.G,48)
        self.assertFalse(self.tensor.support_violations())
        self.assertTrue(all(m.degree<=3 for m in self.tensor.monomials))
        self.assertTrue(all(f.field=="b" for m in self.tensor.monomials for f in m.factors))
        report=check_reciprocity(self.tensor)
        report.raise_if_failed()
        self.assertFalse(report.designated)
        state=prepare_probe()
        rng=np.random.default_rng(24)
        state.a[:]=rng.integers(-2,3,state.a.shape)
        state.b[:]=rng.integers(-1,2,state.b.shape)
        state.r[:]=rng.integers(0,6,state.r.shape)
        np.testing.assert_array_equal(self.engine.inputs(state), reference_inputs(state))
        self.assertTrue(self.engine.inverse_step(self.engine.step(state)).same_as(state))

    def test_both_probe_types_source_intrinsic_geometry_and_rewind(self):
        identity=((1,0,0),(0,1,0),(0,0,1))
        for kind, expected in (("acoustic",[2,8,25,72]),("gapped",[2,9,29,84])):
            seed=prepare_probe(kind=kind)
            source=seed.N//2
            self.assertEqual(co_metric(seed,source),identity)
            state=seed
            widths=[state.max_abs().bit_length()]
            for tick in range(3):
                # All numbers in this oracle are exact Python integers.
                np.testing.assert_array_equal(self.engine.inputs(state),reference_inputs(state))
                state=self.engine.step(state)
                widths.append(state.max_abs().bit_length())
                if tick==0:
                    self.assertNotEqual(co_metric(state,source),identity)
                    self.assertNotEqual(angle_gram(state,source)[0][2],0)
                    self.assertNotEqual(shared_length_squared(state,source,0),1)
                    for direction in range(6):
                        j=state.lattice.neighbour(source,direction)
                        self.assertEqual(shared_length_squared(state,source,direction),
                                         shared_length_squared(state,j,direction^1))
            # This test keeps the adverse growth rather than asserting stability.
            self.assertEqual(widths,expected)
            self.assertTrue(self.engine.rewind(state,3).same_as(seed))

    def test_geometry_changes_odd_signal_and_kinetic_blind_spot(self):
        seed=prepare_probe()
        changed=seed.copy()
        i=seed.N//2
        changed.b[0,i]+=1
        changed.b[C[0],i]+=1
        self.assertNotEqual(co_metric(seed,i),co_metric(changed,i))
        self.assertNotEqual(angle_gram(seed,i)[0][2],angle_gram(changed,i)[0][2])
        np.testing.assert_array_equal(seed.b-seed.b[list(C)],changed.b-changed.b[list(C)])
        a,b=self.engine.step(seed),self.engine.step(changed)
        self.assertFalse(np.array_equal(a.b-a.b[list(C)],b.b-b.b[list(C)]))
        # The interaction is b-only: a kinetic-only seed has a nonzero odd
        # time difference but no instantaneous intrinsic-metric source.
        k=prepare_probe(kind="kinetic")
        v=prepare_probe(kind="vacuum")
        self.assertFalse(k.same_as(v))
        a,b=self.engine.step(k),self.engine.step(v)
        for node in range(k.N):
            self.assertEqual(co_metric(a,node),co_metric(b,node))


class LinearizedEinsteinAuditTests(unittest.TestCase):
    def test_bianchi_and_gauge_identity(self):
        rng=np.random.default_rng(95)
        xi=rng.integers(-4,5,(4,4,4,4,4)).astype(object)
        gauge=np.array([[d(xi[j],i)+d(xi[i],j) for j in range(4)] for i in range(4)])
        self.assertTrue(np.all(einstein8(gauge)==0))
        h=rng.integers(-2,3,(4,4,4,4,4,4)).astype(object)
        h=h+h.swapaxes(0,1)
        curvature=einstein8(h)
        self.assertTrue(np.any(curvature))
        self.assertTrue(np.all(divergence(curvature)==0))
        # Linearized Hamiltonian constraint has no spatial zero mode.
        self.assertTrue(np.all(curvature[0,0].sum(axis=(1,2,3))==0))

    def test_two_tt_reference_polarizations(self):
        f=np.zeros((5,5,5,5),dtype=object)
        for t in range(5):
            for z in range(5):
                f[t,:,:,z]=[0,1,3,-1,-2][(z-t)%5]
        for cross in (False,True):
            h=np.zeros((4,4,5,5,5,5),dtype=object)
            if cross:
                h[1,2]=h[2,1]=f
            else:
                h[1,1]=f
                h[2,2]=-f
            self.assertTrue(np.all(einstein8(h)==0))

    def test_equal_energy_dust_and_light_require_distinct_ricci_sources(self):
        dust=np.diag([3,0,0,0])
        null=np.array([1,1,0,0])
        light=3*np.outer(null,null)
        self.assertEqual(dust[0,0],light[0,0])
        np.testing.assert_array_equal(trace_reversed_twice(dust),np.diag([3,3,3,3]))
        np.testing.assert_array_equal(trace_reversed_twice(light),2*light)
        self.assertFalse(np.array_equal(trace_reversed_twice(dust),trace_reversed_twice(light)))
