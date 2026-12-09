"""Exact finite-group and angular-design certificates; no evolution rule.

A5 offers stronger finite angular symmetry, but does not replace the installed
48-row action or its six opposite-paired ports. All arithmetic here is integer
arithmetic. Golden-ratio coordinates are *static* pairs of integer coefficients,
not extra Engine state or rounded physical coordinates.
"""
from collections import Counter
from itertools import permutations, product

from .group_2o import group


def _compose(p, q):
    return tuple(p[i] for i in q)


def _inverse(p):
    return tuple(p.index(i) for i in range(len(p)))


def _order(p):
    identity = tuple(range(len(p)))
    current, count = identity, 0
    while True:
        current = _compose(current, p)
        count += 1
        if current == identity:
            return count


def _pairings(items):
    if not items:
        yield frozenset()
        return
    first, rest = items[0], items[1:]
    for second in rest:
        for other in _pairings(tuple(i for i in rest if i != second)):
            yield other | {frozenset((first, second))}


def a5_certificate():
    """Enumerate A5, prove simplicity by its conjugacy-class sizes, and
    distinguish abstract actions on 6 or 48 labels from cube-port symmetry.

    A normal subgroup is a union of whole conjugacy classes containing the
    identity; its size must divide the group order. These necessary conditions
    leave only the identity subgroup and the whole group for the classes found
    below. The assertion is specific to this enumerated group.
    """
    identity = tuple(range(5))
    elements = tuple(p for p in permutations(range(5))
                     if sum(p[i] > p[j] for i in range(5)
                            for j in range(i + 1, 5)) % 2 == 0)
    element_set = set(elements)
    inverses = {p: _inverse(p) for p in elements}
    if any(_compose(p, q) not in element_set
           for p in elements for q in elements):
        raise ArithmeticError("A5 closure failed")
    classes, remaining = [], set(elements)
    while remaining:
        p = min(remaining)
        conjugates = frozenset(_compose(_compose(q, p), inverses[q])
                              for q in elements)
        classes.append(conjugates)
        remaining -= conjugates
    nonidentity_sizes = [len(c) for c in classes if identity not in c]
    normal_union_sizes = sorted({1 + sum(size for size, use in
                                        zip(nonidentity_sizes, mask) if use)
                                 for mask in product((0, 1),
                                                     repeat=len(nonidentity_sizes))})
    possible_normal_orders = tuple(n for n in normal_union_sizes
                                   if len(elements) % n == 0)

    # Conjugation on the six subgroups of order five gives a faithful action
    # on SIX abstract labels. It preserves no partition into opposite pairs.
    subgroups = set()
    for p in elements:
        if _order(p) == 5:
            powers, current = [], identity
            for _ in range(5):
                powers.append(current)
                current = _compose(current, p)
            subgroups.add(frozenset(powers))
    subgroups = tuple(sorted(subgroups, key=lambda h: tuple(sorted(h))))
    six_action = tuple(tuple(subgroups.index(frozenset(
        _compose(_compose(p, h), inverses[p]) for h in subgroup))
                             for subgroup in subgroups) for p in elements)
    pairings = tuple(_pairings(tuple(range(len(subgroups)))))
    invariant_pairings = tuple(pairing for pairing in pairings
                              if all(frozenset(frozenset(p[i] for i in pair)
                                               for pair in pairing) == pairing
                                     for p in six_action))

    # Conversely 48 labels can carry a faithful, NONTRANSITIVE A5 action:
    # four copies of its twelve-coset action. Thus "60 exceeds 48" alone
    # is not an obstruction to all representations on 48 channels.
    subgroup = subgroups[0]
    cosets = tuple(sorted({frozenset(_compose(p, h) for h in subgroup)
                          for p in elements}, key=lambda h: tuple(sorted(h))))
    twelve_action = tuple(tuple(cosets.index(frozenset(_compose(p, h)
                                                     for h in coset))
                                for coset in cosets) for p in elements)
    action48 = tuple(tuple(12 * block + image for block in range(4)
                          for image in p) for p in twelve_action)
    return {
        "order": len(elements),
        "element_order_counts": dict(sorted(Counter(map(_order, elements)).items())),
        "conjugacy_class_sizes": tuple(sorted(map(len, classes))),
        "possible_normal_subgroup_orders": possible_normal_orders,
        "simple": possible_normal_orders == (1, len(elements)),
        "nonabelian": any(_compose(p, q) != _compose(q, p)
                          for p in elements for q in elements),
        "six_point_action_order": len(set(six_action)),
        "opposite_pairings_checked": len(pairings),
        "invariant_opposite_pairings": len(invariant_pairings),
        "faithful_48_point_action_order": len(set(action48)),
        "48_point_action_orbit_sizes": tuple(len({p[i] for p in action48})
                                             for i in (0, 12, 24, 36)),
        "transitive_48_point_action_possible": len(elements) % 48 == 0,
        "regular_action_slots": len(elements),
    }


def cube_port_certificate():
    """Enumerate opposite-pair-preserving ports and the current centralizer.

    A permutation commuting with the left regular action is fixed completely
    by its value at the identity: all its other images are forced to be right
    multiplication by that value. We verify all 48 resulting permutations.
    This excludes an additional *commuting permutation* copy of A5, not all
    possible internal A5 representations or all 48-channel laws.
    """
    ports = tuple(p for p in permutations(range(6))
                  if all(p[i ^ 1] == (p[i] ^ 1) for i in range(6)))
    algebra = group()
    table = algebra.multiplication
    right = tuple(tuple(table[g][h] for g in range(48)) for h in range(48))
    commutes = all(right[h][table[k][g]] == table[k][right[h][g]]
                   for h in range(48) for k in range(48) for g in range(48))
    centre = tuple(h for h in range(48)
                   if all(table[h][k] == table[k][h] for k in range(48)))
    if not 1 < len(centre) < len(table):
        raise ArithmeticError("expected a proper nontrivial centre in current 2O")
    return {
        "opposite_preserving_port_order": len(ports),
        "port_element_order_counts": dict(sorted(Counter(map(_order, ports)).items())),
        "contains_order_five_port_permutation": any(_order(p) == 5 for p in ports),
        "faithful_a5_port_action_possible": len(ports) % 60 == 0,
        "current_group_order": len(table),
        "current_rotation_order": len(set(algebra.rotations)),
        "current_centre_order": len(centre),
        # The computed proper centre is a specific normal-subgroup witness.
        # A trivial or full centre would not, by itself, certify simplicity.
        "current_group_simple": False,
        "regular_action_centralizer_order": len(set(right)),
        "right_actions_commute": commutes,
        "centralizer_identity_images": tuple(sorted(p[0] for p in right)),
        "faithful_commuting_a5_permutation_possible": len(right) % 60 == 0,
    }


def _add(a, b):
    return a[0] + b[0], a[1] + b[1]


def _scale(n, a):
    return n * a[0], n * a[1]


def _multiply(a, b):
    # The second basis element satisfies: its square is itself plus one.
    return a[0] * b[0] + a[1] * b[1], (
        a[0] * b[1] + a[1] * b[0] + a[1] * b[1])


def _power(a, n):
    result = (1, 0)
    for _ in range(n):
        result = _multiply(result, a)
    return result


def _moment(vertices, powers):
    total = (0, 0)
    for vertex in vertices:
        value = (1, 0)
        for coordinate, exponent in zip(vertex, powers):
            value = _multiply(value, _power(coordinate, exponent))
        total = _add(total, value)
    return total


def _double_factorial(n):
    result = 1
    while n > 0:
        result *= n
        n -= 2
    return result


def _moment_residuals(vertices, radius_squared, degree):
    """All homogeneous moments at one degree, with denominators cleared."""
    rows = []
    for a in range(degree + 1):
        for b in range(degree - a + 1):
            powers = a, b, degree - a - b
            observed = _moment(vertices, powers)
            if any(exponent % 2 for exponent in powers):
                residual = observed
            else:
                numerator = len(vertices)
                for exponent in powers:
                    numerator *= _double_factorial(exponent - 1)
                denominator = _double_factorial(degree + 1)
                expected = _scale(numerator,
                                  _power(radius_squared, degree // 2))
                residual = _add(_scale(denominator, observed), _scale(-1, expected))
            rows.append({"powers": powers, "residual": residual})
    return tuple(rows)


def integer_angular_certificate():
    """Check every angular monomial through degree five, then retain failures.

    Two integers represent a coefficient pair in the golden-ratio basis.
    Equality of pairs is exact. Denominator-cleared sphere moments make this
    a full static design check, not just one axial or second-moment comparison.
    No physical edge, temporal metric, light field or Einstein source is added.
    """
    zero = (0, 0)
    ico = []
    for first, second in product((-1, 1), repeat=2):
        vertex = (zero, (first, 0), (0, second))
        ico.extend((vertex, vertex[1:] + vertex[:1], vertex[2:] + vertex[:2]))
    ico = tuple(ico)
    cube = tuple(tuple((sign, 0) if j == axis else zero for j in range(3))
                 for axis in range(3) for sign in (-1, 1))
    ico_radius, cube_radius = (2, 1), (1, 0)
    # Check equal radii explicitly; physical coordinate normalization is absent.
    for vertices, radius in ((ico, ico_radius), (cube, cube_radius)):
        for vertex in vertices:
            total = zero
            for coordinate in vertex:
                total = _add(total, _multiply(coordinate, coordinate))
            if total != radius:
                raise ArithmeticError("nonuniform angular radius")
    ico_lower = tuple(row for degree in range(6)
                      for row in _moment_residuals(ico, ico_radius, degree))
    cube_lower = tuple(row for degree in range(4)
                       for row in _moment_residuals(cube, cube_radius, degree))
    return {
        "integer_basis": "one and the positive root whose square is itself plus one",
        "icosahedron_directions": len(ico),
        "icosahedron_radius_squared": ico_radius,
        "icosahedron_moments_through_five": ico_lower,
        "icosahedron_degree_six_moments": _moment_residuals(ico, ico_radius, 6),
        "icosahedron_fourth_contrast": _add(_moment(ico, (4, 0, 0)),
                                             _scale(-3, _moment(ico, (2, 2, 0)))),
        "icosahedron_sixth_contrast": _add(_moment(ico, (6, 0, 0)),
                                            _scale(-5, _moment(ico, (4, 2, 0)))),
        "cube_directions": len(cube),
        "cube_moments_through_three": cube_lower,
        "cube_degree_four_moments": _moment_residuals(cube, cube_radius, 4),
        "cube_fourth_contrast": _add(_moment(cube, (4, 0, 0)),
                                      _scale(-3, _moment(cube, (2, 2, 0)))),
    }


def finite_group_audit():
    """Return integer certificates and explicit limits; never call Engine."""
    return {"schema": "universe24/finite-group-audit/1",
            "scope": "static finite algebra; no replacement evolution or Einstein proof",
            "a5": a5_certificate(), "current_ports": cube_port_certificate(),
            "angular": integer_angular_certificate()}
