"""Counted coherent-wave replacement candidate; not the built-in law.

Central-pair sums are wave variables and differences are geometry markers.
One fixed integer cubic tensor; all 48 rows are live. No runtime stages.
The special alternating geometry is exactly solvable, not arbitrary GR.
"""
from functools import lru_cache
from fractions import Fraction
from math import isfinite
import numpy as np

from .group_2o import group
from ..core import GearType, State, Tensor
from ..core.engine import exact_array
from ..core.lattice import DIRECTIONS, ZERO, lattice
from ..core.symmetry import require_equivariant
from ..geometry import FRAMES, SCALE

G = group()
C = tuple(G.multiplication[g][G.central] for g in range(48))
PAIRS = tuple(g for g in range(48) if g < C[g])
T = next(g for g,r in enumerate(G.rotations)
         if tuple(r[k][0] for k in range(3)) == (0,1,0)
         and tuple(r[k][1] for k in range(3)) == (0,0,1))
E = next(g for g,r in enumerate(G.rotations)
         if r == ((-1,0,0),(0,-1,0),(0,0,1)))
TURN = tuple(G.multiplication[g][T] for g in range(48))
BACK = tuple(G.multiplication[g][G.inverses[T]] for g in range(48))
EDGE = tuple(G.multiplication[g][E] for g in range(48))


@lru_cache(maxsize=1)
def coherent_tensor():
    """u_g = s_gT+s_gT^-1+s_h(j) - M_ij*(s_h(j)-s_g(i)).

    s_g=b_g+b_cg, M_ij=sum over central pairs of (b_h-b_ch)^2
    at both ends, h=gE and j=i+R_g e_x. u_cg=u_g.
    M_ij is exactly squared bond deviation in the one-hot separated-marker
    domain; the polynomial is defined even outside that domain.
    """
    terms = []
    for g in range(48):
        e, h = FRAMES[g], EDGE[g]
        for k, off in ((TURN[g],ZERO),(BACK[g],ZERO),(h,e)):
            for row in (k,C[k]):
                terms.append((g,1,((row,off,"b"),)))
        for off in (ZERO,e):
            for k in PAIRS:
                a,b = (k,off,"b"),(C[k],off,"b")
                square = ((1,(a,a)),(-2,(a,b)),(1,(b,b)))
                for c, factors in square:
                    for row, where, sign in ((h,e,-1),(C[h],e,-1),
                                              (g,ZERO,1),(C[g],ZERO,1)):
                        terms.append((g,c*sign,factors+((row,where,"b"),)))
    tensor = Tensor([GearType(f"coherent_g{g:02d}") for g in range(48)],
                    terms, strict_support=True)
    require_equivariant(tensor)
    return tensor


def marker_displacement(state, node):
    """Integer displacement numerator, from the central differences only."""
    if not isinstance(state, State) or state.G != 48:
        raise ValueError("48 channels required")
    if type(node) is not int or not 0 <= node < state.N:
        raise ValueError("node must be a Python integer inside the lattice")
    return tuple(sum(FRAMES[g][d]*(int(state.b[g,node])-int(state.b[C[g],node]))**2
                     for g in PAIRS) for d in range(3))


def bond(state, node, direction):
    """Scaled bond vector; no additional retained coordinates."""
    if type(direction) is not int or not 0 <= direction < 6:
        raise ValueError("direction must be a Python integer in 0..5")
    p = marker_displacement(state, node)
    j = state.lattice.neighbour(node,direction)
    q = marker_displacement(state,j)
    return tuple(SCALE*e+y-x for e,x,y in zip(DIRECTIONS[direction],p,q))


def prepare_alternating(L, steps, *, moving=True, signal=True, amplitude=None):
    """Complete preparation; no ongoing source or external geometry schedule.

    a differences zero; b has one unit difference at each even-parity node.
    Both copies of each pair have equal carries. For a differential signal
    divisible by 3**steps, carries in the two matched runs agree for steps.
    An explicit positive integer amplitude also permits quantization controls.
    In that case equal carries between the matched runs are not guaranteed.
    """
    if type(L) is not int or L < 4 or L % 2:
        raise ValueError("even L >=4 required")
    if type(steps) is not int or steps < 1:
        raise ValueError("positive integer horizon required")
    if type(moving) is not bool or type(signal) is not bool:
        raise TypeError("moving and signal must be bools")
    if amplitude is None:
        amplitude = 3**steps
    if type(amplitude) is not int or amplitude < 1:
        raise ValueError("amplitude must be a positive Python integer")
    a = np.zeros((48,L**3),dtype=object)
    b = a.copy()
    r = np.full(a.shape,5,dtype=int)
    if moving:
        for i,(x,y,z) in enumerate(np.ndindex(L,L,L)):
            if (x+y+z)%2 == 0:
                b[0,i] = 1
    if signal:
        i = np.ravel_multi_index((L//2,)*3,(L,L,L))
        b[:,i] += amplitude
    return State(L,a,b,r)


def wave_energy_numerator(current, previous, L):
    """Positive local density equal in total to six times the reduced energy.

    The inputs are two consecutive odd-time differential b fields, both
    central-even and uniform on the onsite triangles. They are read from
    saved matched runs. This function neither evolves nor retains state.
    Conservation requires the exact reduced recurrence (in particular,
    matched carries); an arbitrary integer signal need not satisfy it.

    With v=y-z, w=y+z and reciprocal edge permutation F, the density is
    sum_g [2*v_g**2 + (v_g+(Fv)_g)**2 + (w_g-(Fw)_g)**2].
    Python integers avoid overflow in the squares and their sums.
    """
    lat = lattice(L)
    fields = [exact_array(value, (48, lat.N)).astype(object)
              for value in (current, previous)]
    for value in fields:
        if not (np.array_equal(value, value[list(C)])
                and np.array_equal(value, value[list(TURN)])):
            raise ValueError("reduced energy requires central-even triangle-uniform fields")
    v, w = fields[0] - fields[1], fields[0] + fields[1]
    ev, ew = np.empty_like(v), np.empty_like(w)
    for g in range(48):
        nodes = lat.shift_index(FRAMES[g])
        ev[g] = v[EDGE[g], nodes]
        ew[g] = w[EDGE[g], nodes]
    return np.sum(2*v*v + (v+ev)**2 + (w-ew)**2, axis=0)


def quantization_rms_bound(tick):
    """Absolute RMS error bound for the alternating-marker differential wave.

    Compare actual matched Engine runs with the unrounded rational recurrence
    starting from the same two differential fields. Both runs start with
    pair-equal odd carries. The bound is uniform in lattice size and signal
    amplitude, and uses RMS over all 48*L**3 entries. Dividing by a source
    amplitude gives an amplitude-normalized error, not relative field error.
    See COHERENT_WAVE.md for the forced-recurrence proof and its domain.
    """
    if type(tick) is not int or tick < 0:
        raise ValueError("tick must be a nonnegative Python integer")
    if tick == 0:
        return Fraction(0)
    n = tick//2
    if tick % 2:
        return Fraction(4, 3)*(3*n*n+7*n+4)
    return Fraction(4, 3)*(7*n*n+10*n+4)


@lru_cache(maxsize=1)
def _triangle_classes():
    """The eight onsite triangles of central pairs, in canonical order."""
    cls = {}
    for g in PAIRS:
        if g in cls:
            continue
        rows = {min(h,C[h]) for h in (g,TURN[g],BACK[g])}
        if len(rows) != 3:
            raise AssertionError("expected a three-cycle on central pairs")
        index = len(cls)//3
        for h in rows:
            cls[h] = index
    if len(cls) != 24:
        raise AssertionError("expected eight onsite triangles")
    return tuple(cls[min(g,C[g])] for g in range(48))


def acoustic_dispersion(wavelength, directions):
    """Phase and group velocities of the passive eight-row Bloch operator.

    Floating point is used only for this passive dispersion calculation.
    P averages each three-cycle of right T on the 24 central pairs.
    PEP has eight triangle rows and reciprocal phase-weighted edges.
    Group velocity uses the eigenvalue derivative, not a finite difference.
    The returned speeds use logical links per ordinary Engine tick.
    """
    if isinstance(wavelength, (bool, np.bool_)):
        raise ValueError("wavelength must be finite and positive")
    wavelength = float(wavelength)
    if not isfinite(wavelength) or wavelength <= 0:
        raise ValueError("wavelength must be finite and positive")
    k = 2*np.pi/wavelength
    if not isfinite(k) or k <= 0:
        raise ValueError("wavelength is outside floating-point diagnostic range")
    cls = _triangle_classes()
    result = []
    for direction in directions:
        unit = np.array(direction, dtype=float, copy=True)
        if unit.shape != (3,) or not np.all(np.isfinite(unit)) or not np.any(unit):
            raise ValueError("directions must be finite nonzero three-vectors")
        unit /= np.max(np.abs(unit))
        unit /= np.linalg.norm(unit)
        v = k*unit
        mat = np.zeros((8,8),dtype=complex)
        derivative = np.zeros((3,8,8),dtype=complex)
        for g in PAIRS:
            row, column = cls[g], cls[EDGE[g]]
            phase = np.exp(1j*np.dot(v,FRAMES[g]))/3
            mat[row,column] += phase
            for d in range(3):
                derivative[d,row,column] += 1j*FRAMES[g][d]*phase
        if not np.allclose(mat,mat.conj().T):
            raise AssertionError("nonreciprocal Bloch matrix")
        values, vectors = np.linalg.eigh(mat)
        # Two tetrahedral blocks give the ordinary acoustic multiplicity two.
        # At any additional crossing the chosen eigenvector cannot define a
        # unique group velocity for the largest-eigenvalue branch.
        gap = values[-1]-values[-3]
        if gap <= 64*np.finfo(float).eps*max(1.,float(np.max(np.abs(values)))):
            raise ValueError("group velocity is undefined at an acoustic band crossing")
        mu, eigenvector = values[-1], vectors[:,-1]
        cosine = np.clip((1+2*mu)/3, -1, 1)
        sine = np.sqrt(max(0., 1-cosine*cosine))
        if sine == 0:
            raise ValueError("group velocity is unresolved at this Bloch degeneracy")
        gradient = np.array([np.vdot(eigenvector, d@eigenvector).real
                             for d in derivative])
        velocity = -gradient/(3*sine)
        result.append({
            "phase_speed": float(np.arccos(cosine)/(2*k)),
            "group_velocity": tuple(float(x) for x in velocity),
            "group_speed": float(np.linalg.norm(velocity)),
            "radial_group_speed": float(np.dot(unit, velocity)),
        })
    return result


def acoustic_phase_speeds(wavelength, directions):
    """Compatibility readout returning just the acoustic phase speeds."""
    return [mode["phase_speed"] for mode in acoustic_dispersion(wavelength, directions)]
