"""Counted coherent-wave replacement candidate; not the built-in law.

Central-pair sums are wave variables and differences are geometry markers.
One fixed integer cubic tensor; all 48 rows are live. No runtime stages.
The special alternating geometry is exactly solvable, not arbitrary GR.
"""
from functools import lru_cache
import numpy as np

from .group_2o import group
from ..core import GearType, State, Tensor
from ..core.lattice import ZERO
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
    if state.G != 48:
        raise ValueError("48 channels required")
    return tuple(sum(FRAMES[g][d]*(int(state.b[g,node])-int(state.b[C[g],node]))**2
                     for g in PAIRS) for d in range(3))


def bond(state, node, direction):
    """Scaled bond vector; no additional retained coordinates."""
    from ..core.lattice import DIRECTIONS
    j = state.lattice.neighbour(node,direction)
    p,q = marker_displacement(state,node),marker_displacement(state,j)
    return tuple(SCALE*e+y-x for e,x,y in zip(DIRECTIONS[direction],p,q))


def prepare_alternating(L, steps, *, moving=True, signal=True):
    """Complete preparation; no ongoing source or external geometry schedule.

    a differences zero; b has one unit difference at each even-parity node.
    Both copies of each pair have equal carries. For a differential signal
    divisible by 3**steps, carries in the two matched runs agree for steps.
    """
    if type(L) is not int or L < 4 or L % 2:
        raise ValueError("even L >=4 required")
    if type(steps) is not int or steps < 1:
        raise ValueError("positive integer horizon required")
    a = np.zeros((48,L**3),dtype=object)
    b = a.copy()
    r = np.full(a.shape,5,dtype=int)
    if moving:
        for i,(x,y,z) in enumerate(np.ndindex(L,L,L)):
            if (x+y+z)%2 == 0:
                b[0,i] = 1
    if signal:
        i = np.ravel_multi_index((L//2,)*3,(L,L,L))
        b[:,i] += 3**steps
    return State(L,a,b,r)


def acoustic_phase_speeds(wavelength, directions):
    """Independent Bloch diagnostic for the exact two-tick reduced wave.

    Floating point is used only for this passive dispersion calculation.
    P averages each three-cycle of right T on the 24 central pairs.
    PEP has eight triangle rows and reciprocal phase-weighted edges.
    """
    cls, triangles = {}, []
    for g in PAIRS:
        if g in cls:
            continue
        rows = {min(h,C[h]) for h in (g,TURN[g],BACK[g])}
        assert len(rows)==3
        for h in rows:
            cls[h]=len(triangles)
        triangles.append(rows)
    assert len(triangles)==8
    k = 2*np.pi/wavelength
    result=[]
    for direction in directions:
        v=np.asarray(direction,dtype=float)
        v *= k/np.linalg.norm(v)
        mat=np.zeros((8,8),dtype=complex)
        for g in PAIRS:
            h=EDGE[g]
            mat[cls[g],cls[min(h,C[h])]] += np.exp(1j*np.dot(v,FRAMES[g]))/3
        if not np.allclose(mat,mat.conj().T):
            raise AssertionError("nonreciprocal Bloch matrix")
        mu=np.linalg.eigvalsh(mat)[-1]
        result.append(float(np.arccos(np.clip((1+2*mu)/3,-1,1))/(2*k)))
    return result
