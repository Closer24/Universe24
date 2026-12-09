"""Full exact Engine tests for the counted alternating-geometry wave."""
import unittest
import numpy as np
from universe24.core import Engine
from universe24.algebra.coherent_wave import (
    C, PAIRS, TURN, BACK, EDGE, FRAMES, coherent_tensor, bond,
    marker_displacement, prepare_alternating, acoustic_phase_speeds,
)


def physical_edge(x, state):
    out=np.empty_like(x)
    for g in range(48):
        out[g]=x[EDGE[g],state.lattice.shift_index(FRAMES[g])]
    return out


class CoherentWaveContract(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tensor=coherent_tensor()
        cls.engine=Engine(cls.tensor)

    def test_full_engine_differential_wave_and_geometry(self):
        L, steps=4, 6
        seed=prepare_alternating(L,steps)
        control=prepare_alternating(L,steps,signal=False)
        s,z=seed,control
        old=s.a-z.a
        x=s.b-z.b
        peak=max(seed.max_abs(),control.max_abs())
        previous_odd=None
        odd=None
        self.assertEqual(self.tensor.G,48)
        self.assertFalse(self.tensor.support_violations())
        self.assertTrue(all(m.degree<=3 for m in self.tensor.monomials))
        self.assertTrue(all(f.field=="b" for m in self.tensor.monomials for f in m.factors))
        b0,b1=b(s,0,0),b(s,0,2)
        dot0=sum(a*c for a,c in zip(b0,b1))
        self.assertNotEqual(dot0,0)
        for t in range(steps):
            edge=x if t%2==0 else physical_edge(x,s)
            numerator=2*(x[list(TURN)]+x[list(BACK)]+edge)
            self.assertTrue(np.all(numerator%3==0))
            expected=numerator//3-old
            s=self.engine.step(s)
            z=self.engine.step(z)
            peak=max(peak,s.max_abs(),z.max_abs())
            actual=s.b-z.b
            np.testing.assert_array_equal(actual,expected)
            np.testing.assert_array_equal(actual,actual[list(C)])
            np.testing.assert_array_equal(s.r,z.r)
            for node in range(s.N):
                self.assertEqual(marker_displacement(s,node),marker_displacement(z,node))
                self.assertEqual(marker_displacement(s,node)==(0,0,0),
                                 (t%2==0) or (sum(s.lattice.coords(node))%2==1))
            if t%2==0:
                # Odd time samples obey the exact projected two-tick wave.
                np.testing.assert_array_equal(actual,actual[list(TURN)])
                if previous_odd is not None:
                    h=physical_edge(odd,s)
                    projected_num=h+h[list(TURN)]+h[list(BACK)]
                    num=6*odd+4*projected_num
                    self.assertTrue(np.all(num%9==0))
                    np.testing.assert_array_equal(actual,num//9-previous_odd)
                previous_odd,odd=odd,actual.copy()
            old,x=x,actual
        self.assertEqual(peak,1459)
        self.assertEqual(peak.bit_length(),11)
        self.assertTrue(self.engine.rewind(s,steps).same_as(seed))
        self.assertTrue(self.engine.rewind(z,steps).same_as(control))

    def test_transverse_change_and_reciprocal_bond(self):
        a=prepare_alternating(4,2,signal=False)
        z=self.engine.step(a)
        self.assertNotEqual(bond(a,0,2),bond(z,0,2))
        self.assertNotEqual(sum(x*x for x in bond(a,0,2)),sum(x*x for x in bond(z,0,2)))
        self.assertEqual(sum(x*y for x,y in zip(bond(z,0,0),bond(z,0,2))),0)
        for n in range(a.N):
            for d in range(6):
                j=a.lattice.neighbour(n,d)
                self.assertEqual(bond(a,n,d),tuple(-x for x in bond(a,j,d^1)))

    def test_geometry_changes_actual_signal(self):
        m=prepare_alternating(4,2)
        mz=prepare_alternating(4,2,signal=False)
        f=prepare_alternating(4,2,moving=False)
        fz=prepare_alternating(4,2,moving=False,signal=False)
        moved=self.engine.step(m).b-self.engine.step(mz).b
        flat=self.engine.step(f).b-self.engine.step(fz).b
        self.assertFalse(np.array_equal(moved,flat))
        # Active markers close spatial hops on the first tick.
        self.assertEqual(np.count_nonzero(np.any(moved!=0,axis=0)),1)
        self.assertGreater(np.count_nonzero(np.any(flat!=0,axis=0)),1)

    def test_acoustic_dispersion(self):
        directions=((1,0,0),(1,1,0),(1,1,1),(1,2,3))
        gaps=[]
        for wavelength in (8,16,32,64):
            v=acoustic_phase_speeds(wavelength,directions)
            gaps.append((max(v)-min(v))/np.mean(v))
        self.assertLess(gaps[-1],0.00015)
        self.assertTrue(all(x>3.8*y for x,y in zip(gaps,gaps[1:])))
        self.assertLess(max(abs(x-1/6) for x in v),0.00004)


# Alias kept local to the test, not a second geometry implementation.
b=bond
