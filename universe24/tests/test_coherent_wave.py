"""Full exact Engine tests for the counted alternating-geometry wave."""
import unittest
from fractions import Fraction
import numpy as np
from universe24.core import Engine, State
from universe24.core.symmetry import act
from universe24.algebra.group_2o import group
from universe24.algebra.coherent_wave import (
    C, PAIRS, TURN, BACK, EDGE, FRAMES, coherent_tensor, bond,
    marker_displacement, prepare_alternating, acoustic_phase_speeds,
    acoustic_dispersion, wave_energy_numerator, quantization_rms_bound,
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
        odd=old.copy()  # Prepared differential field at time -1.
        energy=[]
        self.assertEqual(self.tensor.G,48)
        self.assertFalse(self.tensor.support_violations())
        self.assertTrue(all(m.degree<=3 for m in self.tensor.monomials))
        self.assertTrue(all(f.field=="b" for m in self.tensor.monomials for f in m.factors))
        b0,b1=bond(s,0,0),bond(s,0,2)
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
                density=wave_energy_numerator(actual,odd,L)
                self.assertTrue(np.all(density>=0))
                energy.append(sum(int(value) for value in density))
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
        self.assertEqual(energy,[1152*3**(2*steps)]*3)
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

    def test_compiler_matches_edge_formula_on_general_integer_states(self):
        rng=np.random.default_rng(938)
        state=State(3,rng.integers(-4,5,(48,27)),
                    rng.integers(-3,4,(48,27)),rng.integers(0,6,(48,27)))
        field=state.b.astype(object)
        sums=field+field[list(C)]
        differences=field-field[list(C)]
        magnitude=sum(differences[g]**2 for g in PAIRS)
        expected=np.empty_like(field)
        for g in range(48):
            nodes=state.lattice.shift_index(FRAMES[g])
            strength=magnitude+magnitude[nodes]
            expected[g]=(sums[TURN[g]]+sums[BACK[g]]
                         +(1-strength)*sums[EDGE[g],nodes]+strength*sums[g])
        np.testing.assert_array_equal(self.engine.inputs(state),expected)
        self.assertTrue(self.engine.inverse_step(self.engine.step(state)).same_as(state))

    def test_acoustic_dispersion(self):
        directions=((1,0,0),(1,1,0),(1,1,1),(1,2,3))
        gaps=[]
        for wavelength in (8,16,32,64):
            v=acoustic_phase_speeds(wavelength,directions)
            gaps.append((max(v)-min(v))/np.mean(v))
        self.assertLess(gaps[-1],0.00015)
        self.assertTrue(all(x>3.8*y for x,y in zip(gaps,gaps[1:])))
        self.assertLess(max(abs(x-1/6) for x in v),0.00004)
        group_gaps=[]
        for wavelength in (8,16,32,64):
            modes=acoustic_dispersion(wavelength,directions)
            speed=[m["radial_group_speed"] for m in modes]
            group_gaps.append((max(speed)-min(speed))/np.mean(speed))
        self.assertLess(group_gaps[-1],0.00041)
        self.assertTrue(all(x>3.8*y for x,y in zip(group_gaps,group_gaps[1:])))
        # Compare the analytic eigenvalue derivative with an independent
        # symmetric radial finite difference of omega(k).
        k=2*np.pi/16
        delta=1e-5
        plus=acoustic_phase_speeds(2*np.pi/(k+delta),directions)
        minus=acoustic_phase_speeds(2*np.pi/(k-delta),directions)
        for mode,vp,vm in zip(acoustic_dispersion(16,directions),plus,minus):
            self.assertAlmostEqual(mode["radial_group_speed"],
                                   ((k+delta)*vp-(k-delta)*vm)/(2*delta),places=8)

    def test_arbitrary_amplitude_has_bounded_quantization_error(self):
        steps=6
        seed=prepare_alternating(4,steps,amplitude=7)
        reference=prepare_alternating(4,steps,signal=False,amplitude=7)
        s,z=seed,reference
        old=np.zeros(s.b.shape,dtype=object)
        ideal=(s.b-z.b).astype(object)
        ideal=np.array([Fraction(int(x)) for x in ideal.flat],dtype=object).reshape(ideal.shape)
        carry_difference_seen=False
        for t in range(steps):
            edge=ideal if t%2==0 else physical_edge(ideal,s)
            new=Fraction(2,3)*(ideal[list(TURN)]+ideal[list(BACK)]+edge)-old
            s,z=self.engine.step(s),self.engine.step(z)
            actual=(s.b-z.b).astype(object)
            error=actual-new
            mse=sum(x*x for x in error.flat)/error.size
            self.assertLessEqual(mse,quantization_rms_bound(t+1)**2)
            carry_difference_seen |= not np.array_equal(s.r,z.r)
            old,ideal=ideal,new
        self.assertTrue(carry_difference_seen)
        self.assertTrue(self.engine.rewind(s,steps).same_as(seed))
        self.assertTrue(self.engine.rewind(z,steps).same_as(reference))

    def test_marker_geometry_is_covariant_but_not_a_complete_metric_coupling(self):
        seed=prepare_alternating(4,2,signal=False)
        for k in range(48):
            rotated=act(seed,k)
            rotation=group().rotations[k]
            p=marker_displacement(seed,0)
            expected=tuple(sum(rotation[d][j]*p[j] for j in range(3)) for d in range(3))
            self.assertEqual(marker_displacement(rotated,0),expected)
        # Uniform displacement leaves every bond unchanged. M nevertheless
        # changes from 0 to 2, outside the separated-marker proof domain.
        flat=prepare_alternating(4,2,moving=False,signal=False)
        uniform=flat.copy()
        uniform.b[0,:]=1
        for n in range(flat.N):
            for d in range(6):
                self.assertEqual(bond(flat,n,d),bond(uniform,n,d))
        flat_signal,uniform_signal=flat.copy(),uniform.copy()
        source=flat.lattice.index(2,2,2)
        flat_signal.b[:,source]+=9
        uniform_signal.b[:,source]+=9
        df=self.engine.step(flat_signal).b-self.engine.step(flat).b
        du=self.engine.step(uniform_signal).b-self.engine.step(uniform).b
        self.assertFalse(np.array_equal(df,du))
        self.assertEqual((int(df[0,source]),int(du[0,source])),(12,24))
        # Within the admitted marker domain, changing the marker orientation
        # also changes decoded geometry without changing the signal recurrence.
        oriented=seed.copy()
        oriented.b[0,source]=0
        transverse=next(g for g in PAIRS if FRAMES[g]==(0,1,0))
        oriented.b[transverse,source]=1
        self.assertNotEqual(bond(seed,source,0),bond(oriented,source,0))
        signal_a,signal_b=seed.copy(),oriented.copy()
        signal_a.b[:,source]+=9
        signal_b.b[:,source]+=9
        delta_a=self.engine.step(signal_a).b-self.engine.step(seed).b
        delta_b=self.engine.step(signal_b).b-self.engine.step(oriented).b
        np.testing.assert_array_equal(delta_a,delta_b)

    def test_passive_readouts_validate_and_preserve_inputs(self):
        directions=np.array([[1.,2.,3.]])
        before=directions.copy()
        acoustic_dispersion(16,directions)
        np.testing.assert_array_equal(directions,before)
        for bad in (0,-1,float("nan"),float("inf"),True):
            with self.assertRaises(ValueError):
                acoustic_phase_speeds(bad,((1,0,0),))
        for bad in ((0,0,0),(1,2),(float("nan"),0,0)):
            with self.assertRaises(ValueError):
                acoustic_dispersion(16,(bad,))
        with self.assertRaisesRegex(ValueError,"band crossing"):
            acoustic_dispersion(2,((1,0,0),))
        state=prepare_alternating(4,2,signal=False)
        for bad in (-1,state.N,True,1.5):
            with self.assertRaises(ValueError):
                marker_displacement(state,bad)
        for bad in (-1,6,True,0.5):
            with self.assertRaises(ValueError):
                bond(state,0,bad)
        for bad in (0,-1,True,1.5):
            with self.assertRaises(ValueError):
                prepare_alternating(4,2,amplitude=bad)
        large=np.full((48,64),1<<80,dtype=object)
        zero=np.zeros_like(large)
        self.assertEqual(sum(wave_energy_numerator(large,zero,4)),6*48*64*(1<<160))
        large[0,0]+=1
        with self.assertRaises(ValueError):
            wave_energy_numerator(large,zero,4)
        for bad in (-1,True,1.5):
            with self.assertRaises(ValueError):
                quantization_rms_bound(bad)
