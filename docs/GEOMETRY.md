# Topology and dynamical geometry (research, not physical acceptance)

The [finite-group audit](AUTOMATA_FINITE_GROUPS.md) now compares the six
cube-face directions with an exact 12-direction icosahedral reference.
The latter passes angular moments through degree 5, with a retained
degree-6 failure, using integer arithmetic. This static comparison does not
add neighbors, move node state, or supply a dynamical metric. The obstruction
to a faithful A5 action on the current ports concerns their declared logical
opposite-pair relation, even when a candidate physical geometry assigns
changing lengths or non-right angles to those links.

## Separate adjacency from geometry

The periodic logical cube is an address space, not a calibrated physical cube.
Each node keeps exactly six reciprocal ports, indexed by the existing logical
offsets e. No neighbor is added, removed, or rewired. The 48 channel labels
still form the binary-octahedral orbit, and the Engine retains exactly 144
integers per node. In this candidate, physical bond vectors need not be
orthogonal or have fixed length.

For a snapshot define the integer vector p_i = sum_g R_g e_x (b_g(i)-1).
With S=48, the candidate displacement from the logical position is p_i/S.
For the port i -> j with logical offset e, define

    D_ij = S e + p_j - p_i
    length_ij^2 = dot(D_ij,D_ij)/S^2
    cos(theta_jik) = dot(D_ij,D_ik) / (|D_ij| |D_ik|).

The same edge is seen as D_ji = -D_ij, including periodic boundaries (use the
lifted logical offset, not subtraction of wrapped node addresses).
The exact Gram numerator, exposed by geometry.GeometryView and NodeView.geometry,
contains the angle and length information. It changes when the directional
moment of the existing state changes. It is a passive candidate calibration,
not an additional array, clock, queue, or update. A degenerate bond has an
undefined angle; no projection or clipping is performed. This is an embedded
displacement geometry, not a general curved or Lorentzian metric.

## Fixed polynomial coupling candidate

An independent covariant reference calculation used an inverse Gram matrix
and a two-exchange gradient/divergence. That reference is distinct from the
earlier moving-mesh experiment with scalar bond-length weights.
Arbitrary inverse metrics are
rational functions of state; mixed derivatives can require two adjacent
edges. They cannot simply be inserted into a single integer cubic monomial
with one-edge support. Do not bypass Rule3 or add hidden stage state.

Instead geometric_coupling_tensor() in algebra/geometric_coupling.py compiles
an explicit first-order, angle-sensitive candidate into the existing Tensor.
It extends the capacity-scatter tensor with the following integer input term
for channel g and every existing face e:

    v_g = R_g (1,1,0)
    q_g = (b_g-1)(b_g-2)
    delta_u_g(i,j) = -2 (v_g dot e) (v_g dot (p_j-p_i))
                         (q_g(j)-q_g(i)).

The first two factors are proportional to one directional contribution to
the linearized inverse metric: for F=I+H, (F^T F)^-1=I-H-H^T+O(H^2).
The transverse projection of p_j-p_i affects the coefficient, unlike a
length-only first-order correction. The integer coefficient is scaled by S;
this is a proposed interaction, not a calibrated inverse metric or a
stability claim. Its sign need not be positive outside a small-deformation
domain. q_g is a polynomial defect, not optical amplitude.

The coefficient is symmetric when the edge is reversed, and the difference
of q is antisymmetric. Thus sum_i delta_u_g(i)=0 for each g. This is an
identity for polynomial inputs, not a new conservation law for b under
arbitrary carries. Because q vanishes identically on the proved Boolean
sector, the original positive reversible capacity law, Q continuity, gate,
free control, and all its results remain exactly unchanged in that sector.
The extension only affects non-Boolean states; it has not solved the original
Boolean sector's optical anisotropy.

Expansion gives degree <=3, b-only, target plus at most one existing edge,
integer coefficients, and the exact joint 2O action. Tensor validates support
and require_equivariant checks the complete coefficient map. The Engine
applies the unchanged divmod(2*u+r,6), a'=b, b'=ell-a to all channels from
one snapshot. No alternate evolution path or extra state is used.
The default prepare-model tensor, schema, observer and CLI are unchanged.
The compiler is a research construction for explicit generic Tensor use,
not a second built-in model and not an experiment menu. Non-Boolean
stability, bit growth over long runs, physical positivity, calibrated
proper time, Maxwell polarization, ballistic fronts and rotational
isotropy are unresolved.

## Verification and next acceptance gate

Run python -m unittest universe24.tests.test_geometry_contract -v
and the full unittest discovery / independent system smoke in README.
Tests compare the compiled input to an independent edge formula, check
reciprocal geometry and cube rotations, isolate a transverse perturbation,
check the original Boolean sector and exact inverse with nonzero carries.
Next, a counted coherent wave/geometry sector with a well-defined refinement
limit must be derived and tested for directional phase/group speed,
point-source front and angular energy distribution, with frozen geometry
and length-only controls. Near-isotropy of an external floating-point
experiment is not evidence for this integer coupling.

Background for the geometry-aware gradient and dispersion limitation:
- O'Reilly and Petersson, [Energy conservative SBP discretizations of the acoustic wave equation in covariant form on staggered curvilinear grids](https://arxiv.org/abs/1907.01105).
- Seibold, [Minimal positive stencils in meshfree finite difference methods for the Poisson equation](https://arxiv.org/abs/0802.2674).
- Thampi et al., [Isotropic discrete Laplacian operators from lattice hydrodynamics](https://arxiv.org/abs/1202.3299).

These are numerical comparison methods, not derivations of Universe24 physics.

## Full Engine obstruction: preserving the whole Boolean map

The exact correction above is zero for every Boolean b field. On the proved
sector it therefore gives the same u, quotient, carry and next a,b as the
built-in tensor. The sector is invariant. Induction on the number of Engine
steps gives identical complete trajectories for every Boolean preparation;
bijectivity gives identical rewind in this sector. This is not merely a
failure to tune coefficients. Any correction vanishing on the whole sector
has the same obstruction.

For the symmetric point source (all 48 occupied at one node, no halo), the
gate remains inactive by central-pair symmetry. A single carrier advances
through three orthogonal logical steps, with three-step displacement
R_g(1,1,1). At step 3m, before periodic wrapping, the 48 carriers occupy
exactly the eight corners (±m,±m,±m), six per corner. At step 1 they occupy
the six axial neighbors, eight each. The candidate displacement p at the
source is zero by cubic symmetry; at each corner the threefold rotation
fixing that corner forces p to be parallel to its radial direction. In
the Boolean sector each component of p lies in [-8,8], so S=48 ensures
no reversal of a nonzero axial or diagonal ray in this test. The
dynamic embedding cannot turn those eight rays into a sphere.

For each nonzero physical ray D and occupation weight q, define the exact
fourth-order angular diagnostic

    A4 = sum_i q_i*(D_ix^4+D_iy^4+D_iz^4)/|D_i|^4 / sum_i q_i - 3/5.

The uniform sphere has A4=0; equal axial rays have A4=2/5 and equal body
diagonal rays have A4=-4/15. Thus the second moment can be isotropic while
the fourth moment is not. The following are analytic expectations encoded
in the full Engine regression, not a measurement of electromagnetic energy:

| Step | Occupied sites | A4 in candidate physical coordinates |
| --- | --- | --- |
| 1 | 6 | 2/5 |
| 3 | 8 | -4/15 |
| 6 | 8 | -4/15 |

Run:

    python -m unittest universe24.tests.test_isotropy_engine -v

The test evolves both complete 48-channel tensors using Engine.step on a
7^3 periodic cube from the same explicit seed, with carries 5, checks
exact state equality at every step, verifies angular moments using rational
arithmetic and the state-derived embedding, checks conserved Q=48 and
bounded a,b (two bits), and rewinds all three banks. No observer feeds the
evolution. The correction's failure is a regression result to retain, not
a successful isotropy acceptance test.

To make the light propagation genuinely different, the model must either
derive a physically distinct invariant wave sector of the same fixed
tensor (and demonstrate nondegenerate, stable, reciprocal metric coupling
there), or explicitly replace the Boolean evolution map with a new law
and reprove the affected conservation and sector claims. Merely preserving
the full current map while relabeling its rays cannot work. No extra
channels, hidden geometry, or relaxation of the fixed-six arithmetic is
authorized by this result. A smooth scalar wave under a separate tensor
or moving-mesh solver is not evidence of isotropy of the built-in law.

See [COHERENT_WAVE.md](COHERENT_WAVE.md) for a distinct replacement-law
candidate with an exact coherent differential wave on a counted alternating
geometry. It now includes positive reduced-wave energy, phase/group
dispersion, a full four-bundle Engine audit and an arbitrary-amplitude carry
bound. Its positive results do not transfer to the Boolean tensor.
Within its special marker domain, changing marker direction can change
decoded angles without changing the signal recurrence. Outside that domain,
identical physical bonds can even yield different signals. These explicit
controls prevent interpreting its scalar gate as a general Gram coupling.

For intrinsic geometry and the Einstein acceptance boundary, see
[EINSTEIN_COMPATIBILITY.md](EINSTEIN_COMPATIBILITY.md). The new positive
spatial co-metric is independent of displacement embedding; its reciprocal
cubic interaction has severe instability and is not the supported law.
