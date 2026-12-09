# Topology and dynamical geometry (research, not physical acceptance)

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

The previous floating-point moving-mesh experiment used an inverse Gram
matrix and a two-exchange gradient/divergence. Arbitrary inverse metrics are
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
