# Integer automata, exact obstructions, and finite simple groups

This document uses transition rules, integer counts and proof steps rather
than displayed formulas. The new modules are static auditors and compilers.
They do not replace the built-in law, add retained state, or certify Einstein
gravity. Every actual trajectory still uses the ordinary complete Engine.

## What the automata literature contributes

Reversible cellular automata can be constructed from finite permutations of
local words. A word has exactly one successor and one predecessor. If a
permutation also preserves the number of occupied positions, it gives both
an exact inverse and a finite occupation account. These properties are useful
for preventing integer growth on a specified invariant state domain.

Arrighi and Nesme describe reversible block representations and distinguish
exact representations from constructions that enlarge cells or add ancillary
cells [1]. That distinction matters here: a general simulation theorem does
not provide free workspace inside this project's 48 channels. Toffoli,
Capobianco and Mentrasti likewise distinguish a cellular automaton from its
lattice-gas presentation and discuss the possible increase in cell complexity
[2]. Neither paper derives the Einstein equations for this repository.

Frisch, Hasslacher and Pomeau show how Boolean lattice gases can recover fluid
equations under a specified macroscopic limit, and why insufficient lattice
symmetry leaves anisotropy [3]. The relevant lesson is to derive and check
the large-scale dynamics. Their result concerns hydrodynamics, not a general
theorem that any reversible integer automaton becomes general relativity.

Arrighi, Di Molfetta and Facchini construct quantum walks with a finite menu
of coins and tunable transport speeds [4]. This is useful evidence that a
discrete microscopic description can support a controlled continuum limit.
Their unitary walks and encoded neighborhoods cannot be inserted as an
integer Rule3 update without a separate construction. Elze's obstruction to
nonlinear Hamiltonian automata is specifically about his action and sampling
framework and its continuous local interpretation [5]. It is not a no-go
theorem for all nonlinear reversible cellular automata.

## A complete classification of the current four-slot edge gate

The following result applies to the existing partition into four slots per
edge quartet and its fixed onsite turning. It assumes that the same gate:

1. Accepts every one of the 16 Boolean input words.
2. Is a bijection and preserves the number of occupied slots.
3. Commutes with cyclic relabeling of the quartet.

These assumptions leave exactly **128 gates**. This is a complete
classification, not a sample from a search.

To prove completeness, partition the 16 words into their cyclic orbits.
The empty and full words each have an orbit of length 1. Words with one
occupied slot, three occupied slots, or two adjacent occupied slots each
have an orbit of length 4. The two opposite-occupied words form an orbit
of length 2. Conservation prevents mixing different occupation counts.
An equivariant bijection preserves orbit length, so it cannot exchange the
two different orbits with two occupied slots. Within each remaining orbit,
the image of one word fixes the whole map. There are respectively 4, 4, 4
and 2 choices for the four nontrivial orbits. Their product is 128.

Integer subset subtraction converts every truth table, and every inverse
table, to its unique multilinear coefficient table. All have degree at
most 3. To see why the possible fourth-degree terms vanish, note that their
four output coefficients must agree by cyclic symmetry. Conservation makes
their sum zero. Four equal integers with zero sum are all zero.

The exhaustive certificate checks 2,048 forward words and 16,384 individual
polynomial outputs, including the inverse. The existing gate's compiled
tensor is exactly identical to the built-in tensor. The audit does not
silently substitute another law for the current project.

## Why these gates are bounded, and why none fixes the symmetric source

The finite-map embedding prepares the entire old bank as the inverse image
of the current bank. The tensor contains the forward and inverse finite
maps, with the fixed integer scale required by Rule3. On the prepared
domain, subtraction of the old bank cancels the inverse image exactly.
The new current bank is the next finite-map image, while the previous
current bank becomes the new old bank. This proves the preparation relation
again after one update. Induction proves it for arbitrarily many updates;
the same argument applies backward.

Thus both value banks always contain only 1 and 2. Every prepared carry
stays at its original integer between 1 and 5. This bounds all 144 retained
integers per node. The complete retained magnitude needs at most 3 bits,
including carries; reporting only the value banks would give 2 bits. No
clipping, reset, discarded history, floating arithmetic or run-time gate
lookup is part of this proof. Arbitrary unprepared integer states are outside
the boundedness statement.

Now consider a central-paired input: each pair of channels related by the
central element has equal occupation. This includes the symmetric 48-slot
point source. In each quartet, the two slots at one endpoint agree, and
the two at the other endpoint agree. Only empty, full and opposite-occupied
words can occur.

Exactly 64 gates hold every such quartet. They produce no spatial transport
on this whole sector. The other 64 exchange the two endpoints, exactly as
unconditional transport does. The fixed onsite turn preserves central
pairing. Consequently this classification remains valid at every later
update, not just the first. The crossing class therefore inherits the
existing six-ray and eight-ray point-source counterexamples. The holding
class does not spread at all.

This resolves the narrow gate-replacement question: **changing only the
conservative four-slot gate cannot fix this source's isotropy**. It does not
prove that all six-neighbor, 48-channel automata are impossible.

## Reversibility and reciprocal forces are different requirements

A reversible permutation need not be the derivative of a common potential.
For each of the 128 complete compiled tensors, the audit differentiates
integer coefficients and compares every pair of cross-responses after the
required edge translation. All calculations in this new checker use integers.
There are no skipped couplings, fitted coefficients or numerical tolerances.

Exactly 4 tensors pass this positive-sign polynomial-gradient reciprocity
test. They are the four unconditional quartet rotations; all are linear.
The other 124 fail. In this particular bounded embedding and fixed onsite
architecture, there is therefore no nonlinear reciprocal-potential repair
among the 128 possibilities.

This result is deliberately scoped. It does not rule out another embedding,
another invariant alphabet, a larger interaction among the existing rows,
or another microscopic mechanism for emergent gravitational dynamics. Nor
does microscopic gradient reciprocity alone imply general relativity.

## What a finite simple group can improve

A simple group has no proper nontrivial normal subgroup. This describes its
algebraic structure; it does not mean its dynamics are simple, stable or
gravitational. The relevant example for three-dimensional rotations is
**A5**, the 60-element rotation group of an icosahedron [6]. The project's
48-element binary octahedral group is not simple: its two-element center is
a proper normal subgroup. Its physical cube rotations number 24.

Among nonabelian finite simple groups acting faithfully by ordinary rotations
of real three-dimensional space, A5 is the only choice. This follows from
the classification into cyclic, dihedral, tetrahedral, octahedral and
icosahedral rotation groups [10]. Larger finite simple groups can organize
internal states, but their abstract simplicity does not supply spatial
directions or a physical metric.

Icosahedral directions provide a precise improvement in angular sampling.
The 6 cube-face directions satisfy the uniform-sphere moment identities
through degree 3 and fail at degree 4. The 12 oriented icosahedral directions
satisfy all those identities through degree 5 and fail at degree 6 [7, 8].
The new audit checks every coordinate monomial through degree 5, rather than
only a second moment or a single axial comparison.

All calculations use integers. For the static icosahedral reference,
coordinates use pairs of integers in a fixed algebraic basis; multiplication
is a pair of integer additions and products. Denominators are cleared before
moment comparisons. No square root, decimal approximation or floating-point
coordinate enters the certificate. These pairs are construction-time audit
data, not additional state stored at the nodes. If a future dynamics used
such pairs as retained coordinates, both integers would have to be counted.

The angular test is a benchmark for a future propagation law. It does not
make a particle in the current Engine follow icosahedral directions, and it
does not prove an isotropic propagation speed. A finite directional measure
also cannot be invariant under every spatial rotation: one can rotate one
of its occupied directions to a direction absent from its finite support.
A controlled large-scale or statistical limit is still needed.

## Why A5 cannot simply replace the current group

Three restrictions must be kept separate.

| Proposed use of A5 | Exact obstruction or permission |
| --- | --- |
| Act on the six cube ports while preserving their three opposite pairs | The complete pair-preserving permutation group has 48 elements, so it cannot contain a faithful 60-element subgroup |
| Act transitively on the existing 48 channel labels | An orbit length must divide 60; 48 does not |
| Add an independent permutation action commuting with the current regular 2O action | The commuting permutation group consists of exactly 48 right multiplications, again excluding faithful A5 |
| Act on 48 abstract labels without either of the preceding representation requirements | Possible; the audit constructs four separate orbits of 12 labels and verifies faithfulness |
| Supply 12 directions for a passive angular benchmark | Possible and implemented; this does not add physical links |

A5 can also act on six abstract points [6]. Those points cannot simultaneously
be the six cube ports with their opposite-pair relation. Likewise, the
icosahedron's six unoriented axes correspond to twelve oriented directions,
not six outgoing neighbor vectors. These distinctions prevent a counting
loophole in the six-neighbor requirement.

For the centralizer statement, a permutation commuting with every left
translation is determined by the image of the identity label. Its action
on any other label is then the corresponding right multiplication. There
are exactly 48 choices. This proves completeness, rather than merely finding
48 commuting examples.

The group certificate enumerates A5 as integer permutations, checks its
conjugacy-class sizes 1, 12, 12, 15 and 20, and uses divisibility of possible
normal-subgroup sizes to certify simplicity. It also enumerates all
opposite-pair-preserving port permutations and the regular-action
centralizer. None of these computations changes the mandatory symmetry
contract.

## What has been resolved, and what is still missing

The finite invariant domain resolves integer runaway for the existing
Boolean embedding. The exhaustive classification proves that its current
four-slot gate cannot simultaneously provide the requested new nonlinear
reciprocal-potential behavior and repair the paired point source. A5 provides
a stronger exact angular benchmark, with explicit limits on fitting it into
the current representation.

The intrinsic-metric candidate remains a rejected stability example. Its
actual Engine tests reproduce growth from 2 to 72 or 84 value-bank bits in
three updates. The finite-gate and A5 audits do not alter that trajectory or
transfer their boundedness to it. The independent test suite and replay
checks for that commit passed on both supported Python versions.

A complete Einstein result still requires one stable law with a common
operational spacetime metric, calibrated matter and radiation stress,
reciprocal evolution, gravitational constraints and refinement of the
Einstein residual. These conditions concern the dynamics and its sources,
not just a finite symmetry group [9]. No such result has been derived here.
The physical-acceptance gate therefore remains blocked.

## Files, complete Engine evidence, and reproduction

| File | Responsibility |
| --- | --- |
| `algebra/finite_gate.py` | Complete four-slot classification, integer polynomial compiler and reciprocal-force certificate |
| `algebra/finite_group_audit.py` | Exact finite-group and angular-moment certificates, using integer arithmetic |
| `system/automata_checks.py` | Ordinary sealed full-Engine runs, then passive boundedness and symmetric-source measurements |
| `tests/test_finite_gate.py` | Exhaustive finite cases, exact built-in equivalence and representative complete Engine checks |
| `tests/test_finite_group_audit.py` | Simplicity, representation obstructions and complete low-degree angular checks |
| `tests/test_automata_checks.py` | Saved-run and replay checks for the composite automata audit |
| `docs/EINSTEIN_COMPATIBILITY.md` | The intrinsic-metric candidate's causal controls, instability and remaining Einstein requirements |

Run from a clean checkout, using new output directories:

```bash
python -m unittest universe24.tests.test_finite_gate universe24.tests.test_finite_group_audit -v
python -m universe24.system.automata_checks --out runs/automata-checks --steps 32
python -m unittest discover -s universe24/tests -t . -v
python -m universe24.system.checks --out runs/automata-system-smoke
```

The automata audit uses the normal schema-3 bundle and executor for every
case. The finite-gate alternatives are separate mechanical controls; their
successes are not pooled into a single claimed physical model. Stored trace
measurements never feed the update. Reports include tensor and diagnostic
source hashes. Ordinary run verification checks execution; rerunning the
auditor reproduces its composite measurements. Generated evidence belongs
under ignored `runs/`.

The complete 32-update audit produces the following exact results:

| Control | Cube side | Updates | Conserved occupation | Occupied nodes at successive point-source samples | Largest value-bank integer | Largest carry |
| --- | ---: | ---: | ---: | --- | ---: | ---: |
| Dense built-in preparation | 3 | 32 | 583 | 26 or 27 over this window | 2 | 5 |
| Symmetric crossing source | 7 | 3 | 48 | 1, 6, 12, 8 | 2 | 5 |
| Symmetric holding source | 7 | 3 | 48 | 1, 1, 1, 1 | 2 | 5 |

The crossing source agrees with the independently predicted free rays at
every measured update. The holding source retains all 48 occupations at
the original node. Exact complete replay and rewind pass for all three.
Their finite run windows check implementation; the induction above provides
the all-time bound on the stated preparation domain.

## Primary references

1. Pablo Arrighi and Vincent Nesme, [A simple block representation of reversible cellular automata with time-symmetry](https://arxiv.org/html/1201.5529v1), 2012.
2. Tommaso Toffoli, Silvio Capobianco and Patrizia Mentrasti, [When—and how—can a cellular automaton be rewritten as a lattice gas?](https://arxiv.org/abs/0709.1173), 2007.
3. Uriel Frisch, Brosl Hasslacher and Yves Pomeau, [Lattice-Gas Automata for the Navier-Stokes Equation](https://journals.aps.org/prl/pdf/10.1103/PhysRevLett.56.1505), 1986.
4. Pablo Arrighi, Giuseppe Di Molfetta and Stefano Facchini, [Quantum walking in curved spacetime: discrete metric](https://quantum-journal.org/papers/q-2018-08-22-84/), 2018.
5. Hans-Thomas Elze, [Are nonlinear discrete cellular automata compatible with quantum mechanics?](https://arxiv.org/abs/1505.03764), 2015.
6. Tim Dokchitser, [GroupNames: A5](https://www.people.maths.bris.ac.uk/~matyd/GroupNames/1/A5.html), including its five-, six- and twelve-point permutation representations.
7. Philippe Delsarte, Jean-Marie Goethals and Johan Jacob Seidel, [Spherical codes and designs](https://www.math.unipd.it/~alvise/PHD_2024/LEZIONI/SPHERE/PDF_SPHERE/DELSARTE%20Spherical%20codes%20and%20designs.pdf), 1977, Examples 5.8, 5.15 and 5.16.
8. Ronald Hardin and Neil Sloane, [Spherical Designs](https://neilsloane.com/sphdesigns/), exact octahedral and icosahedral reference configurations.
9. David Tong, [The Einstein Equations](https://www.damtp.cam.ac.uk/user/tong/gr/grhtml/S4.html), especially coupling to matter and the conservation identities.
10. Burnett Meyer, [On the Symmetries of Spherical Harmonics](https://doi.org/10.4153/CJM-1954-016-2), 1954, finite rotation groups and their invariant harmonics.
