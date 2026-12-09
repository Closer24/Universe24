"""Intrinsic co-metric and reciprocal polynomial stress-coupling candidate.

One explicit generic Tensor, not an additional supported model or Engine.
Its positive integer potential does not imply stable Rule3 integration.
The runaway controls are intentional evidence against physical acceptance.
"""
from collections import defaultdict
from fractions import Fraction
from functools import lru_cache
from itertools import product

import numpy as np

from .group_2o import group, rotate
from ..core import GearType, State, Tensor
from ..core.lattice import DIRECTIONS, ZERO
from ..core.symmetry import require_equivariant
from ..geometry import FRAMES, dot

G = group()
C = tuple(G.multiplication[g][G.central] for g in range(48))
PAIRS = tuple(g for g in range(48) if g < C[g])
# An order-three lift makes the central-odd acoustic triangle possible.
T = next(g for g, r in enumerate(G.rotations)
         if G.power(g, 3) == 0
         and rotate(r, (1,0,0)) == (0,1,0)
         and rotate(r, (0,1,0)) == (0,0,1))
TURN = tuple(G.multiplication[g][T] for g in range(48))
BACK = tuple(G.multiplication[g][G.inverses[T]] for g in range(48))
PROBES = tuple(rotate(r, (1,1,0)) for r in G.rotations)
WEIGHTS = tuple(tuple(dot(v,w)**2 for w in PROBES) for v in PROBES)


def _neg(e):
    return tuple(-x for x in e)


def _sub(e, f):
    return tuple(x-y for x,y in zip(e,f))


def _linear(g, off, odd):
    return ((1, ((g, off),)), (-1 if odd else 1, ((C[g], off),)))


def _difference(g, off, h, other):
    return _linear(g, off, True) + tuple((-c, f) for c, f in _linear(h, other, True))


def _mul(*polys):
    for choice in product(*polys):
        c = 1
        fs = ()
        for coeff, factors in choice:
            c *= coeff
            fs += factors
        yield c, fs


def _q(g, off):
    s = _linear(g, off, False)
    return s + tuple(_mul(s, s))


@lru_cache(maxsize=1)
def intrinsic_tensor():
    """Compile u = 6*b - gradient V, with a nonnegative integer potential.

    Base V is the half sum of squared spatial and onsite b differences.
    Interaction V = sum K_edge*(delta m)^2 + 2*K_onsite*(delta m)^2.
    Every differentiated monomial has integer degree <=3 and one-edge support.
    """
    terms = defaultdict(int)

    def add(target, c, fs):
        terms[target, tuple(sorted(fs))] += c

    def differentiate(c, fs):
        # Translation-invariant potential: differentiate every occurrence
        # and shift its location to the target, without runtime staging.
        for k, (g, off) in enumerate(fs):
            add(g, -c, tuple((h, _sub(p, off), "b")
                            for h, p in fs[:k] + fs[k+1:]))

    for g in range(48):
        for h, e, c in ((g,ZERO,2),(TURN[g],ZERO,1),(BACK[g],ZERO,1),
                        (g,FRAMES[g],1),(g,_neg(FRAMES[g]),1)):
            add(g,c,((h,e,"b"),))
    for g in PAIRS:
        e = FRAMES[g]
        spatial = _difference(g, ZERO, g, e)
        onsite = _difference(g, ZERO, TURN[g], ZERO)
        for h in PAIRS:
            w = WEIGHTS[g][h]
            if not w:
                continue
            for off in (ZERO,e):
                for coeff, fs in _mul(_q(h,off), spatial, spatial):
                    differentiate(w*coeff, fs)
            for coeff, fs in _mul(_q(h,ZERO), onsite, onsite):
                differentiate(2*w*coeff, fs)
    tensor = Tensor([GearType(f"intrinsic_g{g:02d}") for g in range(48)],
                    [(g,c,fs) for (g,fs),c in terms.items() if c],
                    strict_support=True)
    require_equivariant(tensor)
    return tensor


def _fields(state):
    if not isinstance(state,State) or state.G != 48:
        raise ValueError("complete 48-channel State required")
    b = state.b.astype(object)
    return b, b+b[list(C)], b-b[list(C)]


def reference_inputs(state):
    """Independent exact force formula. Never used by evolution."""
    b,s,m = _fields(state)
    q = s*(s+1)
    K = np.array(WEIGHTS,dtype=object)[:,list(PAIRS)] @ q[list(PAIRS)]
    j0 = np.zeros_like(m)
    force_m = np.zeros_like(m)
    base = np.empty_like(b)
    for g in range(48):
        base[g] = 2*b[g]+b[TURN[g]]+b[BACK[g]]
        for d in (FRAMES[g],_neg(FRAMES[g])):
            nodes = state.lattice.shift_index(d)
            base[g] += b[g,nodes]
            diff = m[g]-m[g,nodes]
            j0[g] += diff*diff
            force_m[g] += 2*(K[g]+K[g,nodes])*diff
        diff = m[g]-m[TURN[g]]
        j0[g] += 2*diff*diff
        force_m[g] += 4*(K[g]*diff+K[BACK[g]]*(m[g]-m[BACK[g]]))
    J = np.array(WEIGHTS,dtype=object)[:,list(PAIRS)] @ j0[list(PAIRS)]
    return base-force_m-(2*s+1)*J


def co_metric(state, node):
    """Exact intrinsic spatial contravariant metric C=I+16 sum q(s) v v^T.

    q=s(s+1) is nonnegative for all integer s; hence C is positive definite.
    This is an intrinsic readout, not a coordinate displacement embedding.
    """
    if not isinstance(state, State) or state.G != 48:
        raise ValueError("complete 48-channel State required")
    if type(node) is not int or not 0 <= node < state.N:
        raise ValueError("invalid node")
    s = {g:int(state.b[g,node])+int(state.b[C[g],node]) for g in PAIRS}
    return tuple(tuple(int(i==j)+16*sum(s[g]*(s[g]+1)*PROBES[g][i]*PROBES[g][j]
                                        for g in PAIRS)
                       for j in range(3)) for i in range(3))


def inverse_metric(matrix):
    """Exact inverse of a symmetric positive-definite 3x3 matrix."""
    a = [[Fraction(v) for v in row] for row in matrix]
    b = [[Fraction(int(i==j)) for j in range(3)] for i in range(3)]
    for i in range(3):
        pivot = a[i][i]
        if pivot <= 0:
            raise ValueError("nonpositive metric pivot")
        a[i] = [v/pivot for v in a[i]]
        b[i] = [v/pivot for v in b[i]]
        for j in range(3):
            if j == i:
                continue
            f = a[j][i]
            a[j] = [x-f*y for x,y in zip(a[j],a[i])]
            b[j] = [x-f*y for x,y in zip(b[j],b[i])]
    return tuple(tuple(row) for row in b)


def shared_length_squared(state, node, direction):
    """Inverse of the symmetric endpoint co-metric, along the logical edge."""
    if type(direction) is not int or not 0 <= direction < 6:
        raise ValueError("invalid direction")
    other = state.lattice.neighbour(node,direction)
    a,b = co_metric(state,node),co_metric(state,other)
    gamma = inverse_metric(tuple(tuple(Fraction(x+y,2) for x,y in zip(r,s))
                                 for r,s in zip(a,b)))
    return gamma[direction//2][direction//2]


def angle_gram(state, node):
    """Node tangent Gram of the six logical directions; exact angle ratios.

    Node angles and shared edge lengths are two passive metric readouts.
    No embedding or continuous spacetime is thereby certified.
    """
    gamma = inverse_metric(co_metric(state,node))
    return tuple(tuple(sum(e[i]*gamma[i][j]*f[j] for i in range(3) for j in range(3))
                       for f in DIRECTIONS) for e in DIRECTIONS)


def prepare_probe(L=3, *, kind="acoustic", amplitude=3):
    """Complete central-odd preparations in a flat initial spatial metric.

    'acoustic' is uniform in one internal triangle at a single site;
    'gapped' has an internal triangle contrast and is spatially homogeneous.
    These are not physical photons or identified rest masses.
    """
    if type(amplitude) is not int or amplitude < 1:
        raise ValueError("positive integer amplitude required")
    if kind not in ("acoustic","gapped","kinetic","vacuum"):
        raise ValueError("unknown probe")
    a = np.zeros((48,L**3),dtype=object)
    b = a.copy()
    i = (L**3)//2
    if kind in ("acoustic","kinetic"):
        field = a if kind=="kinetic" else b
        for g in (0,TURN[0],BACK[0]):
            field[g,i]=amplitude
            field[C[g],i]=-amplitude
    elif kind=="gapped":
        for g, sign in ((0,1),(TURN[0],-1)):
            b[g,:]=sign*amplitude
            b[C[g],:]=-sign*amplitude
    return State(L,a,b,np.full(a.shape,5,dtype=int))
