"""Compile a geometry-sensitive extension of the current capacity tensor.

This is an explicit research compiler, not an alternate Engine, CLI law,
or a certificate of optical isotropy. The default capacity tensor is unchanged.
"""
from functools import lru_cache

from .group_2o import group, rotate
from ..core import Tensor
from ..core.lattice import DIRECTIONS, ZERO
from ..core.symmetry import require_equivariant
from ..geometry import FRAMES, dot

# Body-plane diagonals provide sensitivity to transverse displacement.
PROBES = tuple(rotate(r, (1, 1, 0)) for r in group().rotations)


@lru_cache(maxsize=1)
def geometry_coupling_tensor():
    """Fixed integer cubic polynomial: capacity tensor plus a shared-edge flux.

    For target g and offset e, add
      -2*(v_g.e)*(v_g.(p_j-p_i))*(q_g(j)-q_g(i)),
    q_g=(b_g-1)*(b_g-2), p=sum_h frame_h*(b_h-1).
    All products have at most three b factors on exactly one edge.
    """
    from ..model import coupling_tensor
    base = coupling_tensor()
    terms = list(base.monomials)
    for g, v in enumerate(PROBES):
        for e in DIRECTIONS:
            longitudinal = dot(v, e)
            if longitudinal == 0:
                continue
            for h, frame in enumerate(FRAMES):
                coefficient = -2*longitudinal*dot(v, frame)
                if not coefficient:
                    continue
                # Expand both differences. Constants of q cancel identically.
                for p_offset, p_sign in ((e, 1), (ZERO, -1)):
                    p_factor = (h, p_offset, "b")
                    for q_offset, q_sign in ((e, 1), (ZERO, -1)):
                        q_factor = (g, q_offset, "b")
                        c = coefficient*p_sign*q_sign
                        terms.append((g, c, (p_factor, q_factor, q_factor)))
                        terms.append((g, -3*c, (p_factor, q_factor)))
    tensor = Tensor(base.gears, terms, strict_support=True)
    require_equivariant(tensor)
    return tensor
