"""Passive exact geometry of the six-port graph; no retained geometry bank.

The integer embedding is a candidate calibration of the existing b bank,
not a measured spacetime metric. All periodic edges use local lifted offsets.
Only the Engine changes state.
"""
from dataclasses import dataclass

from .algebra.group_2o import group
from .core.lattice import DIRECTIONS
from .core.engine import State

SCALE = 48
FRAMES = tuple(tuple(r[i][0] for i in range(3)) for r in group().rotations)


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def displacement_numerator(state, node):
    """Integer numerator of the displacement relative to the logical node."""
    if not isinstance(state, State) or state.G != 48:
        raise ValueError("geometry requires a complete 48-channel State")
    if type(node) is not int or not 0 <= node < state.N:
        raise ValueError("invalid node")
    return tuple(sum(FRAMES[g][k]*(int(state.b[g, node])-1)
                     for g in range(48)) for k in range(3))


@dataclass(frozen=True, slots=True)
class GeometryView:
    """Snapshot-only geometry. A bond's physical candidate vector is D/SCALE."""
    state: State
    node: int

    def __post_init__(self):
        displacement_numerator(self.state, self.node)

    @property
    def displacement(self):
        return displacement_numerator(self.state, self.node)

    def bond(self, direction):
        """Oriented, scaled vector; exactly opposite at the other endpoint."""
        if type(direction) is not int or not 0 <= direction < 6:
            raise ValueError("direction must be 0..5")
        other = self.state.lattice.neighbour(self.node, direction)
        p, q = self.displacement, displacement_numerator(self.state, other)
        return tuple(SCALE*d+y-x for d, x, y in zip(DIRECTIONS[direction], p, q))

    @property
    def gram(self):
        """Exact 6x6 Gram numerator; G/SCALE**2 contains lengths and angles.

        No inverse or positivity repair. A zero bond has no defined angle.
        """
        bonds = tuple(self.bond(d) for d in range(6))
        return tuple(tuple(dot(x, y) for y in bonds) for x in bonds)
