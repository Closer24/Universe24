# Einstein compatibility: intrinsic metric and reciprocal sources

This note distinguishes an actual general-relativistic acceptance test from
an analogy. The new construction below is a falsified stability candidate,
not the built-in law and not a successful Einstein model. The existing
Boolean and coherent-wave results retain their separate domains.

## Why moving positions alone cannot establish intrinsic curvature

If a smooth nondegenerate displacement map X(t,x) embeds a spatial slice into
Euclidean R^3, gamma_ij = partial_i X^a partial_j X^a is the pullback of the
flat Euclidean metric. Its intrinsic spatial Riemann curvature is zero.
If the complete spacetime metric is also the pullback of Minkowski under
(t,x)->(t,X), its spacetime curvature is zero, including the appropriate
shift and lapse. Choosing a different time metric may introduce spacetime
curvature, but it does not derive the Einstein equations. The argument
requires a smooth invertible map; arbitrary graph distances or singular
embeddings are not covered. A flat spatial slicing alone does not exclude
GR (e.g. flat FLRW).

There is a separate exact obstruction for the alternating-marker coherent
candidate. At equal paired carries u_g=u_c(g) implies m_next=-m_old_a.
For matched signal/reference preparations all marker histories coincide.
If the entire metric is decoded solely from those marker histories, both
metrics and hence both Einstein tensors coincide. For any fixed nonzero
kappa and Lambda, subtracting G+Lambda*g=kappa*T would require the two
stress tensors to coincide. A nonzero additional optical stress cannot
satisfy that equality. This rejects that decoder and dynamics as a
backreacting Einstein interpretation, not all possible six-port models.

## A reciprocal intrinsic spatial co-metric in the 48 rows

Use the same central pairs, now with s=b_g+b_c(g) as geometric coordinates
and m=b_g-b_c(g) as the signed signal. Choose the order-three lift T of the
body-axis cycle. Set v_g=R_g(1,1,0), q(s)=s(s+1), and define

    C_i = I + 16 sum_{g in pairs} q(s_g(i)) v_g v_g^T
    K_g(i) = sum_{h in pairs} (v_g dot v_h)^2 q(s_h(i)).

The candidate C is an intrinsic contravariant spatial metric, not a
Jacobian of positions. For every integer s, q(s)>=0, so C is strictly
positive definite even far outside the test domain. This positivity is
asserted on the integer lattice, not for all real interpolations.
gamma=C^-1 is a passive exact rational readout. A shared edge length squared
is e^T[(C_i+C_j)/2]^-1 e. Local angles are from the six-direction Gram
e^T gamma_i f (the local angle need not use the averaged edge lengths).
The same length is obtained from either endpoint.

All of the following interaction is one fixed polynomial, not a runtime
metric inverse. Define V0 as half the sum over every raw channel and node
of squared forward spatial differences along n_g=R_g e_x and squared
onsite differences along g->gT. Define

    V_int = sum_{i,g in pairs} [
      (K_g(i)+K_g(i+n_g)) (m_g(i+n_g)-m_g(i))^2
      + 2 K_g(i) (m_gT(i)-m_g(i))^2
    ]
    u_g = 6*b_g - partial_(b_g) (V0+V_int).

The interaction is nonnegative on integer b and its gradient is an integer
polynomial of degree <=3. Each term uses only one logical edge or one node.
Central-pair sign changes leave the squared differences invariant; left
2O action rotates the probes and logical offsets together. The compiler
expands and differentiates the translation-invariant potential, then checks
the exact 2O certificate. The ordinary reciprocity checker independently
checks the whole coefficient map, not merely paired simulations.
There are still 48 rows and 144 retained integers, no extra state.

The odd spatial edge stiffness is 1+4(K_i+K_j) =
v_g^T(C_i+C_j)v_g/4. Its onsite counterpart is 1+8 K_i =
v_g^T C_i v_g/2. Thus both depend on one common intrinsic tensor and respond
to its mixed entries through diagonal probes. These projections do not
by themselves establish the continuum inverse-metric wave operator.

The even (geometry) force from the interaction contains -(2s_g+1) J_g,
where J_g is a weighted sum of squared spatial signal differences and
twice the squared onsite signal differences. Unlike a central-odd marker,
it can be sourced at s=0. The onsite term also sources geometry from a
spatially uniform internal contrast. Both directions of feedback are
derivatives of the same polynomial potential; no external source schedule.

In the formal flat-vacuum linearization the base operator on a triangle is
2I+T+T^-1+2 diag(cos(k dot n_g)). Its acoustic eigenvalue is
6-|k|^2/3+O(|k|^4), giving omega=|k|/3+O(|k|^3) under the divisor-six rule.
The other triangle eigenvalues at k=0 are 3, giving omega=pi/3.
These supply massless-like and gapped normal-mode preparations; they are
not Maxwell radiation or an identified massive particle. The expansion is
a linearization of the polynomial and unrounded recurrence, not a
small-amplitude continuum theorem for general integer states.

## Full Engine counterexamples and causal controls

The regression uses complete L=3 states, carries 5 and amplitude 3.
The acoustic preparation is a triangle-uniform localized odd field; the
gapped preparation is a homogeneous odd triangle contrast. Both initially
have C=I. The fixed law produces nonzero mixed metric entries and changing
shared lengths for both, and changing initial C at fixed odd field changes
its next odd field. Rewind is tested on all three banks.

The actual complete Engine reproduces these maximum a,b bit widths, with
an independent exact polynomial comparison at every tested step and a
complete three-step rewind:

| tick | localized acoustic preparation | homogeneous gapped preparation |
|---|---:|---:|
| 0 | 2 | 2 |
| 1 | 8 | 9 |
| 2 | 25 | 29 |
| 3 | 72 | 84 |

This is catastrophic growth, not a stable gravitational response. Positive
potential and exact force reciprocity do not imply that a fixed-step
explicit second-order reversible recurrence conserves that potential or
a positive discrete energy. The candidate is not promoted. The two modes
are test probes only; the nonlinear coupled regime has no proved wave
dispersion or invariant finite-energy domain. A kinetic-only odd history
(a!=0, b=0) also leaves the first geometric response flat: the interaction
does not directly source the time-derivative part of stress-energy. The
initial flat sources need not satisfy GR initial constraints. This failure
is not a universal no-go for constrained preparations or all b-only tensors.

## Einstein equations as independent acceptance targets

With signature (-,+,+,+), c=1, the required equations are

    G_mu_nu + Lambda*g_mu_nu = 8*pi*G_N*T_mu_nu,
    nabla_mu T^mu_nu = 0.

The Einstein tensor includes temporal as well as spatial geometry. A single
scalar density does not suffice: dust at rest with T00=rho and other
components zero has trace -rho, while null radiation with T00=rho and
T_mu_nu=rho*l_mu*l_nu has trace zero. At Lambda=0 their Ricci traces differ:
R=kappa*rho for dust and R=0 for radiation, though radiation has nonzero
Ricci tensor. The independent diagnostic uses this exact algebraic control.

In the weak-field limit h=g-eta, an exact continuum gauge change
h_mu_nu=partial_mu xi_nu+partial_nu xi_mu is pure gauge; it gives zero
linearized curvature. In harmonic gauge, box(bar h)_mu_nu=-2*kappa*T_mu_nu,
with the gauge constraint partial^mu bar h_mu_nu=0. Vacuum has two physical
TT gravitational polarizations. Matter conservation and the geometric
Bianchi identity are necessary compatibility constraints, not sufficient
evidence that an arbitrary source is an Einstein source.

system/einstein_audit.py supplies an independent **linearized** Einstein
tensor for periodic samples using commuting centered differences (integer
numerator 8*G_linear). Its tests check exact gauge cancellation, discrete
linear Bianchi identity, two reference TT waveforms, dust/radiation stress
distinction, and the spatial zero-mode obstruction: sum_x G00_linear=0
on the periodic flat background. A positive total density needs a different
background or boundary condition/constraint treatment, not an arbitrary
flat initial geometry. The reference TT solutions are not generated by
Universe24; the audit is a measurement tool, not a second Engine.

A genuine proof still requires a common spacetime metric including lapse
and shift, a calibrated conserved stress tensor from the same counted
state (including temporal/kinetic stress), constraint-preserving evolution,
positive stable domain, and convergence of the full Einstein residual and
matter/geodesic/Maxwell equations under refinement. One must not infer
these from a force reciprocity test, a changed Gram matrix or the flat
acoustic limit. No physical gate is relaxed.

Run the new exact regression:

    python -m unittest universe24.tests.test_intrinsic_metric -v

Then use the repository's full unittest discovery and system replay smoke.
The supported Boolean law remains unchanged. The research tensor is
explicitly rejected as a stable Einstein candidate by its growth control.

## Integer automata and finite simple groups

The next [exhaustive integer audit](AUTOMATA_FINITE_GROUPS.md) proves that
the finite-permutation embedding bounds all retained banks in its prepared
Boolean sector. It also classifies all 128 conservative cyclic four-slot
gates: their paired sources either hold or cross freely, and only 4 linear
complete tensors pass polynomial-gradient reciprocity. These facts delimit
that proposed repair without changing the instability above.

A separate exact A5 audit verifies the stronger angular moments of 12
icosahedral directions and their degree-6 failure, together with precise
obstructions to substituting A5 for the current port and channel actions.
It is a static benchmark, not a new Einstein solution or an Engine-derived
isotropic light field. The common metric, source, constraint and refinement
requirements in this document remain necessary.

References:
- David Tong, [The Einstein equations](https://www.damtp.cam.ac.uk/user/tong/gr/grhtml/S4.html), including the variational source and Bianchi compatibility.
- David Tong, [When Gravity is Weak](https://www.damtp.cam.ac.uk/user/tong/gr/grhtml/S5.html), linearized equation and polarizations.
- Sean Carroll, [Lecture Notes on General Relativity](https://preposterousuniverse.com/grnotes/), geometry and weak-field gravity.
