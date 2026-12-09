"""Exhaustive, integer-only audit of the existing four-slot edge architecture.

The 128 gates here are all conservative reversible Boolean edge gates that
commute with the cyclic relabeling of the quartet.  This is a static compiler
and a finite proof certificate, not a new model menu or an evolution engine.
Every gate and its inverse have integer multilinear degree at most three.
Their prepared sectors are bounded under the ordinary Rule3 Engine; their
unrestricted polynomial extensions need not be bounded or potential-derived.
"""
from collections import defaultdict
from functools import lru_cache
from itertools import product

from ..core import GearType, Tensor
from ..core.symmetry import require_equivariant


# Independent rotation counts for the one-occupied, three-occupied,
# adjacent-pair and opposite-pair cyclic word orbits.
BUILTIN_SPEC = (1, 0, 1, 1)


def _spec(spec):
    try:
        values = tuple(spec)
    except TypeError as error:
        raise ValueError("four exact integer rotation counts required") from error
    limits = (4, 4, 4, 2)
    if len(values) != 4 or any(type(v) is not int or not 0 <= v < limit
                               for v, limit in zip(values, limits)):
        raise ValueError("rotation counts must lie in 0..3, 0..3, 0..3, 0..1")
    return values


def _word(index):
    return tuple((index >> slot) & 1 for slot in range(4))


def _index(word):
    return sum(bit << slot for slot, bit in enumerate(word))


def _rotate(word, steps):
    return tuple(word[(slot - steps) % 4] for slot in range(4))


@lru_cache(maxsize=1)
def gate_specs():
    """Return all 128 specifications, in a fixed reproducible order."""
    return tuple(product(range(4), range(4), range(4), range(2)))


def truth_table(spec, *, inverse=False):
    """Sixteen output words, indexed with slot zero as the lowest input bit.

    Empty and full words are fixed.  On each other cyclic orbit, a bijection
    commuting with the cyclic action is uniquely a rotation of that orbit.
    The two weight-two orbits have different lengths, so cannot be exchanged.
    """
    spec = _spec(spec)
    if type(inverse) is not bool:
        raise ValueError("inverse must be Boolean")
    return _table(spec, inverse)


@lru_cache(maxsize=256)
def _table(spec, inverse):
    table = []
    for index in range(16):
        word = _word(index)
        count = sum(word)
        if count in (0, 4):
            steps = 0
        elif count == 1:
            steps = spec[0]
        elif count == 3:
            steps = spec[1]
        elif word[0] == word[2]:
            steps = spec[3]
        else:
            steps = spec[2]
        table.append(_rotate(word, -steps if inverse else steps))
    return tuple(table)


def polynomial(spec, *, inverse=False, output=0):
    """Exact multilinear coefficient/factor tuples for one gate output.

    Integer subset subtraction is the Boolean truth-table transform.  No
    interpolation solver, real coefficients, rounding or runtime gate is used.
    """
    if type(output) is not int or not 0 <= output < 4:
        raise ValueError("output must be an exact integer in 0..3")
    coefficients = [word[output] for word in truth_table(spec, inverse=inverse)]
    for slot in range(4):
        bit = 1 << slot
        for mask in range(16):
            if mask & bit:
                coefficients[mask] -= coefficients[mask ^ bit]
    return tuple((coefficient, tuple(slot for slot in range(4) if mask & (1 << slot)))
                 for mask, coefficient in enumerate(coefficients) if coefficient)


def paired_class(spec):
    """Classify the entire central-paired sector, not merely one trajectory."""
    return "crossing" if _spec(spec)[3] else "holding"


def gate_certificate():
    """Exhaust all finite cases and return integer counts of verified facts.

    Completeness follows from six cyclic word orbits.  Conservation separates
    different weights.  The only equal-weight orbits have lengths two and
    four, and equivariant bijections preserve orbit length.  On each remaining
    orbit the image of one word uniquely determines a rotation.

    The fourth-degree output coefficients are equal by cyclic equivariance.
    Conservation makes their sum zero, hence each is zero.  The enumeration
    below checks this argument's finite consequences for both directions.

    For every compiled gate, prepare current values as one plus occupation,
    and old values as one plus its inverse image.  The tensor's multiples of
    three leave every carry unchanged, and Rule3 advances exactly one finite
    gate map.  Induction bounds both retained value banks by one and two for
    all times.  This statement assumes that full preparation relation.
    """
    tables = set()
    classes = {"holding": 0, "crossing": 0}
    max_degree = 0
    for spec in gate_specs():
        forward, backward = truth_table(spec), truth_table(spec, inverse=True)
        packed = tuple(_index(word) for word in forward)
        if set(packed) != set(range(16)):
            raise ArithmeticError("gate is not a bijection")
        tables.add(packed)
        classes[paired_class(spec)] += 1
        for index in range(16):
            word = _word(index)
            if sum(forward[index]) != sum(word) or backward[packed[index]] != word:
                raise ArithmeticError("capacity or inverse certificate failed")
            if forward[_index(_rotate(word, 1))] != _rotate(forward[index], 1):
                raise ArithmeticError("cyclic covariance certificate failed")
            if word[0] == word[2] and word[1] == word[3]:
                if forward[index] != _rotate(word, spec[3]):
                    raise ArithmeticError("central-paired classification failed")
        for inverse in (False, True):
            table = backward if inverse else forward
            for output in range(4):
                terms = polynomial(spec, inverse=inverse, output=output)
                max_degree = max(max_degree, max((len(fs) for _, fs in terms), default=0))
                if any(len(fs) > 3 for _, fs in terms):
                    raise ArithmeticError("fourth-degree coefficient did not vanish")
                for index in range(16):
                    word = _word(index)
                    value = 0
                    for coefficient, factors in terms:
                        term = coefficient
                        for slot in factors:
                            term *= word[slot]
                        value += term
                    if value != table[index][output]:
                        raise ArithmeticError("integer polynomial certificate failed")
    if len(tables) != 128 or classes != {"holding": 64, "crossing": 64}:
        raise ArithmeticError("exhaustive gate count failed")
    return {
        "cyclic_word_orbits": 6,
        "distinct_gates": len(tables),
        "input_words_per_gate": 16,
        "forward_word_checks": 128 * 16,
        "polynomial_output_checks": 128 * 2 * 4 * 16,
        "maximum_polynomial_degree": max_degree,
        "paired_holding_gates": classes["holding"],
        "paired_crossing_gates": classes["crossing"],
        "counted_channels_per_node": 48,
        "retained_integers_per_node": 144,
        "prepared_value_minimum": 1,
        "prepared_value_maximum": 2,
        "positive_carry_minimum": 1,
        "positive_carry_maximum": 5,
    }


def compile_gate(spec):
    """Compile one audited gate into the unchanged 48-row Rule3 interface.

    This uses the built-in edge partition and onsite permutation.  All gate
    tables and inverse tables are expanded before any Engine evolution.
    The built-in specification has exactly the built-in canonical tensor.
    No polynomial force-reciprocity or Einstein claim follows from bijection.
    """
    return _compile(_spec(spec))


def reciprocity_certificate():
    """Check all 128 complete tensors for polynomial-gradient reciprocity.

    This stronger algebraic condition is different from an invertible finite
    gate, or from reciprocal causal influence between occupied endpoints.
    With the fixed quartet and onsite architecture, only the four
    unconditional rotations pass.  Their complete tensors are linear.
    This finite exclusion does not cover other counted CA architectures or
    establish any impossibility theorem for emergent gravity in general.
    """
    reciprocal = []
    linear = 0
    nonlinear_reciprocal = 0
    for spec in gate_specs():
        tensor = compile_gate(spec)
        degree = max((m.degree for m in tensor.monomials), default=0)
        linear += int(degree <= 1)
        if _integer_reciprocal(tensor):
            reciprocal.append(spec)
            nonlinear_reciprocal += int(degree > 1)
    expected = tuple((r, r, r, r % 2) for r in range(4))
    if tuple(reciprocal) != expected or linear != 4 or nonlinear_reciprocal:
        raise ArithmeticError("exhaustive polynomial reciprocity certificate failed")
    return {
        "checked_complete_tensors": 128,
        "potential_reciprocal_gates": len(reciprocal),
        "nonreciprocal_gates": 128 - len(reciprocal),
        "linear_gates": linear,
        "nonlinear_gates": 128 - linear,
        "nonlinear_potential_reciprocal_gates": nonlinear_reciprocal,
        "reciprocal_specifications": tuple(reciprocal),
    }


def _integer_reciprocal(tensor):
    """Compare both mixed polynomial derivatives with integer coefficients.

    Differentiate each factor occurrence, then translate the reversed target
    to its origin.  A missing reverse derivative has coefficient zero.  This
    checks the complete signed Jacobian without constructing potential
    coefficients, rational numbers, or any additional evolution state.
    """
    derivatives = defaultdict(int)
    for monomial in tensor.monomials:
        if tensor.is_designated(monomial) is not None:
            raise ArithmeticError("finite gate unexpectedly bypassed reciprocity")
        if any(f.field != "b" for f in monomial.factors):
            raise ArithmeticError("finite gate unexpectedly reads an old history")
        coefficient = tensor.gears[monomial.target].sign * monomial.coeff
        for k, factor in enumerate(monomial.factors):
            remaining = tuple(sorted((f.gear, f.offset)
                                     for f in monomial.factors[:k] + monomial.factors[k + 1:]))
            key = (monomial.target, factor.gear, factor.offset, remaining)
            derivatives[key] += coefficient
    for (target, source, offset, remaining), coefficient in derivatives.items():
        reverse_offset = tuple(-v for v in offset)
        translated = tuple(sorted((g, tuple(p - q for p, q in zip(place, offset)))
                                  for g, place in remaining))
        reverse = (source, target, reverse_offset, translated)
        if derivatives.get(reverse, 0) != coefficient:
            return False
    return True


@lru_cache(maxsize=128)
def _compile(spec):
    # Reuse the single project's fixed quartet/turn architecture.  This module
    # does not register another built-in model or replace its default law.
    from ..model import G, FRAMES, EDGE_POWERS, ONSITE, ZERO

    table = G.multiplication
    terms = []
    forward, backward = polynomial(spec), polynomial(spec, inverse=True)
    for target in range(48):
        root = table[target][ONSITE]
        forward_vars = [(table[root][p], ZERO if k % 2 == 0 else FRAMES[root], "b")
                        for k, p in enumerate(EDGE_POWERS)]
        backward_vars = [(table[table[target][p]][G.inverses[ONSITE]],
                          ZERO if k % 2 == 0 else FRAMES[target], "b")
                         for k, p in enumerate(EDGE_POWERS)]
        for prototype, variables in ((forward, forward_vars), (backward, backward_vars)):
            for coefficient, monomial in prototype:
                factors = [variables[k] for k in monomial]
                for keep in product((False, True), repeat=len(factors)):
                    terms.append((target, 3 * coefficient * (-1) ** (len(factors) - sum(keep)),
                                  [v for v, use in zip(factors, keep) if use]))
        terms.append((target, 6, []))
    tensor = Tensor([GearType(f"load_g{g:02d}", "official") for g in range(48)],
                    terms, strict_support=True)
    require_equivariant(tensor)
    return tensor
