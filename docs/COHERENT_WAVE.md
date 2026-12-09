# Coherent signal with counted alternating geometry

The replacement signal has a proved isotropic long-wavelength acoustic limit,
a positive conserved quadratic account on its exact differential sector, and
a polynomial precision bound for arbitrary integer amplitude in its
alternating-marker sector. All retained variables advance through the existing
Engine and its fixed divisor-six Rule3. A complete bundle audit reproduces the
wave, geometry changes, inverse, integer costs and unfavorable angular results.

The supported `prepare-model` law remains `capacity-scatter48`. This explicit
candidate uses a different sealed tensor and a signed wave interpretation.
Its results apply to that tensor and its stated preparation domain. The old
Boolean positivity and occupation conservation do not transfer to it.
Backreaction, arbitrary metric coupling and isotropy of a sharp point pulse
remain unresolved. The physical acceptance gate records those limits.

## State and fixed polynomial

Use the central pair c(g)=g*(-1) of the existing regular 2O orbit. Define
s_g=b_g+b_c(g) and m_g=b_g-b_c(g). These are readouts of the counted state.
The same definitions apply to a. Initial carries agree within each pair.
Every polynomial monomial reads b from the complete old snapshot.

Let T be the 120-degree cyclic body-axis rotation and E the half-turn about
the body z-axis, with R_E e_x=-e_x. For target g, h=gE and j=i+R_g e_x.
The edge map is reciprocal on central pairs. T groups the 24 pairs into
eight onsite triangles. The fixed polynomial is

```text
M_ij = sum over central pairs k of (m_k(i)^2 + m_k(j)^2)
u_g(i) = s_gT(i) + s_gT^-1(i) + s_h(j)
         - M_ij [s_h(j)-s_g(i)]
```

The compiler validates all 48 group actions and one-edge monomial support.
It has 27,744 merged monomials, 82,656 factor reads and 48 divmods per node
per update. Actual integer widths are reported separately from those fixed
symbolic counts. All 48 rows are live, with exactly 144 retained integers
per node. There is no added geometry array, clock, runtime source or stage.

## Geometry and the invariant marker sector

The candidate displacement numerator is

\[
p_i=\sum_{g\ {\rm in\ central\ pairs}} R_ge_x\,m_g(i)^2,
\qquad D_{ij}=48e+p_j-p_i.
\]

Both endpoints obtain opposite vectors for the same lifted periodic edge.
Squared lengths and pairwise dot products supply the exact Gram data.
This candidate uses an explicit decoder distinct from the Boolean decoder
in [GEOMETRY.md](GEOMETRY.md).

The polynomial obeys u_c(g)=u_g. Equal paired carries remain equal, so
m_next=-m_old_a exactly. Prepare an even periodic side L>=4, all a differences
zero, and one unit b difference at each even-parity node. Other differences
are zero. The marker signs have period four. Their squares have period two.
Even input ticks are marked and odd input ticks are flat.

At most one endpoint is marked. Therefore, in this domain,

\[
M_{ij}=|p_j-p_i|^2=|D_{ij}-48e|^2\in\{0,1\}.
\]

The spatial weight 1-M closes edges on marked ticks and opens them on flat
ticks. The marker evolves through the same Engine as the signal. Both bond
lengths and angles change. For example, at node zero the +x,+y bond
numerators alternate between (47,0,0),(-1,48,0) and (48,0,0),(0,48,0).
Their squared lengths change from 2209,2305 to 2304,2304, and their dot
product changes from -47 to zero.

This is a special oscillating microgeometry. The signal does not backreact
on m. The scalar M gate is not a full inverse Gram operator.

## Exact differential wave

Compare two complete runs with the same markers and carries, differing by
central-even signal amplitude A=3**H. Through tick H the differential b
field is divisible by 3**(H-t), and the matched runs have equal carries.
This follows by induction because u is linear in s at fixed m.

Let x_g=delta b_g=delta b_c(g). Then

\[
x_{t+1}=\frac23(x_{gT}+x_{gT^{-1}}+x_{\rm edge\ or\ self})-x_{t-1}.
\]

On marked input ticks the last term is self. On flat input ticks it is the
reciprocal spatial edge permutation F. On the central-even subspace,
F*=F and F**2=I. Write P=(I+T+T^-1)/3 for the orthogonal average on onsite
triangles. The two update matrices are

\[
A_{\rm marked}=2P,\qquad
B=\frac23(3P-I+F).
\]

Odd samples y_n=x_(2n+1) are triangle-uniform for the prepared point source
and satisfy

\[
y_{n+1}=\left(\frac23I+\frac43PFP\right)y_n-y_{n-1}.
\]

Substitute the intervening B step and use
2P*x_(2n)=y_n+y_(n-1) to obtain this identity. PFP is selfadjoint with
spectrum in [-1,1], so the recurrence coefficient lies in [-2/3,2].
Nonzero acoustic frequencies are oscillatory. Zero-frequency constant
modes admit ordinary linear drift.

The Engine regression compares this equation with actual complete states
and carries. It also evaluates the compiled polynomial against an independent
edge formula on general integer states, and checks exact inverse with
nonzero carries. No reduced recurrence feeds the runtime.

## Positive conserved wave account

Set A=(2/3)I+(4/3)PFP. For two consecutive odd samples y,z in the range of P,
define

\[
\mathcal E(y,z)=\|y\|^2+\|z\|^2-\langle y,Az\rangle.
\]

The recurrence y_next=Ay-z and selfadjointness give
E(y_next,y)=E(y,z) by direct expansion. With v=y-z and w=y+z,

\[
6\mathcal E=2\|v\|^2+\|v+Fv\|^2+\|w-Fw\|^2\ge0.
\]

The local density sums these three squares over the 48 channels at a node.
Reciprocal edge terms are shared equally between their endpoints.
`wave_energy_numerator` evaluates this density with Python integers from
saved samples. It retains no new dynamical state. Uniform static fields have
zero energy, as expected for this massless quadratic account. It has not
been identified with electromagnetic or gravitational energy.

The point preparation has y_-1=0 and y_0=2*A_source at one node in all rows.
Consequently 6E=1152*A_source**2. The full Engine regression checks
612,220,032 at every odd pair through H=6, with A_source=729. The L=8,H=3
sealed audit checks 839,808 at both [-1,1] and [1,3].

These exact conservation claims use matched carries on the declared horizon.
Arbitrary-amplitude rounded runs have a forcing term and need not conserve
this particular differential account.

## Acoustic isotropy and its finite-wavelength error

For a Bloch vector k the eight rows of PFP contain reciprocal phases
exp(i*k dot e)/3. Each connected component is tetrahedral. Its
three-dimensional rotation action is irreducible, giving an isotropic
quadratic acoustic coefficient.

One block of 3PFP has characteristic polynomial

\[
F(\lambda,k)=\lambda^4-6\lambda^2
-8\lambda\cos k_x\cos k_y\cos k_z
+3-2\sum_i\cos(2k_i).
\]

Use the largest acoustic root lambda=3*mu. At zero wavevector the four-row
PFP block has off-diagonal entries 1/3, constant eigenvalue 1 and the other
three eigenvalues -1/3. The expansion is
mu(k)=1-|k|**2/12+O(|k|**4). Since
cos(2*omega)=(1+2*mu)/3, omega=|k|/6+O(|k|**3).

More precisely, q=|k| and n=k/q give

\[
\omega(k)=\frac q6
-\frac{23-18\sum_i n_i^4}{5184}q^3+O(q^5).
\]

Radial group speed is
1/6-(23-18*sum(n_i**4))*q**2/1728+O(q**4). The transverse group component
is q**2*(n**3-sum(n_i**4)*n)/72+O(q**4). Both speed anisotropy and angular
steering vanish quadratically at long wavelength.

The passive diagnostic evaluates phase and group speed in directions
(1,0,0), (1,1,0), (1,1,1), (1,2,3). Each spread is
(maximum-minimum)/mean over those four directions.

| Wavelength in logical links | Phase-speed spread | Radial group-speed spread |
| --- | --- | --- |
| 8 | 0.872835% | 2.686229% |
| 16 | 0.215190% | 0.649560% |
| 32 | 0.053609% | 0.161073% |
| 64 | 0.013390% | 0.040187% |
| 128 | 0.003347% | 0.010042% |

The group derivative is checked independently against the characteristic
polynomial and a finite difference of omega. The diagnostic rejects band
crossings where the largest branch has no unique group velocity. The
directional sample is numerical evidence, while the analytic coefficient
establishes the leading result for every direction.

With logical spacing h and physical tick h, omega(h*q)/h approaches |q|/6
at fixed physical wavevector q. Prepared bounded-band acoustic data therefore
have the continuum equation

\[
\partial_t^2\psi=\frac1{36}\nabla^2\psi.
\]

The spectral phase error is O(h**2) on bounded time and wavevector intervals.
A raw point impulse excites the whole Brillouin zone. Uniform-internal smooth
data can also excite other bands, so second-order full-field convergence is
not asserted for arbitrary seeds. The physical displacement h*p/48 tends to
zero under refinement. The result describes a flat homogenized wave in an
oscillating microgeometry, rather than a general macroscopic evolving metric.

## Arbitrary amplitude and integer growth

`prepare_alternating(L,H,amplitude=A)` accepts any positive Python integer A.
All preparation precedes execution. The default A=3**H supplies exact
differential identities through H. Approximation does not require that
exponential amplitude.

For error e_t between the actual matched-run signal and the unrounded
recurrence with the same initial fields, [WAVE_PRECISION.md](WAVE_PRECISION.md)
proves

\[
\|e_{2n+1}\|_{\rm RMS}\le\frac43(3n^2+7n+4),
\qquad
\|e_{2n}\|_{\rm RMS}\le\frac43(7n^2+10n+4).
\]

The even formula applies for n>=1, and e_0=0. RMS is over all 48*L**3 entries.
An amplitude-normalized tolerance delta is possible with A=O(H**2/delta).
Error relative to a localized source's own RMS requires an additional
sqrt(L**3) factor. Angular observables require their own error analysis.

For a single actual run in the same invariant marker sector, the complete
state magnitude is at most quadratic in time. At fixed finite L and fixed
initial arrays, maximum retained bit length is O(log(1+t)). The bound includes
the reference background, a, b and carries, and permits secular drift.

For fixed physical time with H=O(1/h), amplitude A=O(h**-4) suffices to make
the amplitude-normalized carry error O(h**2). Combined with smooth
acoustic-band preparation, this provides a constructive precision choice for
the acoustic limit with initial bit cost O(log(1/h)). It is not a theorem
about every point emitter or about arbitrary initial markers.

## Reproduce through the complete runtime

```bash
python -m unittest universe24.tests.test_coherent_wave -v
python -m universe24.system.wave_checks --out runs/wave-checks --size 8 --steps 3
python -m universe24 verify --run runs/wave-checks/moving_signal
```

Use a new output directory. `wave_checks` seals four schema-3 bundles with
the identical tensor, complete seed, ownership, protocol and domain metadata.
They are moving signal/reference and flat signal/reference. Each follows the
existing `run_bundle` path, including exact step inverse, full rewind,
forward replay and canonical click verification. Saved states are then
read passively.

The JSON report records tensor and readout source hashes, integer growth,
and reports physical bond lengths, angles, second and fourth angular moments,
and mean squared radius. It distinguishes the conserved reduced-wave density
from the squared-amplitude proxy. The no-wrap condition L>2*H covers the
flat control, which can hop on every tick.

`verify --run` independently checks the saved Engine execution. Re-running
`wave_checks` reproduces the derived angular, energy and dispersion report.
Its provenance hashes do not make that composite JSON report part of the
ordinary runtime verifier's acceptance claim.

The compact L=8,H=3 audit gives these reproducible values.

| Quantity | Result |
| --- | --- |
| Channels and retained integers per node | 48 and 144 |
| Source amplitude | 27 |
| Moving run maximum bits at ticks 0..3 | 5, 6, 6, 6 |
| Moving run maximum absolute a,b | 55 |
| Flat run maximum absolute a,b | 36 |
| Reduced-wave energy numerator | 839,808 at both odd pairs |
| Energy support at ticks 1,3 | 7, 19 nodes |
| Energy mean squared radius at ticks 1,3 | 1/3, 205/243 |
| Energy fourth angular moment at ticks 1,3 | 2/5, 266/865 |
| Geometry changes actual signal | Yes |
| Signal changes marker geometry | No |

The fourth moment is sum(weight*sum(n_i**4))/sum(weight)-3/5 on nonzero rays.
A uniform sphere has value zero. These nonzero values remain counterexamples
to sharp-source isotropy. Second-moment symmetry would miss that failure.
A few short-time radii do not establish an asymptotic ballistic front.

## Geometric limitations and reciprocal coupling

The scalar gate measures marker magnitude. Within the one-hot domain,
changing marker directions can change lengths and angles while keeping M,
and therefore the exact differential signal, identical. Outside that domain,
a uniform displacement leaves every bond identical to a flat lattice while
changing M from zero to two. A full Engine regression gives different
signals for those identical bonds. The gate therefore cannot represent a
general function of the physical Gram tensor.

The markers are autonomous. A signal has no backreaction on them. The
obvious reciprocal cubic force changes their exact orbit and has no proved
stable domain. [WAVE_PRECISION.md](WAVE_PRECISION.md) derives the obstruction
and explains why adding that force would invalidate the current theorem.

These results establish a counted scalar wave with a controlled isotropic
long-wavelength limit on the stated evolving geometry. Arbitrary metric
coupling, a fully isotropic sharp emitter, a common matter metric and Maxwell
polarization remain open. The Boolean sector and this tensor have separate
evidence and conservation claims.

## Files and responsibilities

| File | Responsibility |
| --- | --- |
| `core/engine.py` | Shared exact Rule3 update and inverse |
| `algebra/coherent_wave.py` | Polynomial, complete preparation, bonds, energy, dispersion and precision bound |
| `system/wave_checks.py` | Four immutable full-state controls through the normal runtime and passive measurements |
| `tests/test_coherent_wave.py` | Engine recurrence, energy, general-input formula, carries, precision and geometric counterexamples |
| `tests/test_wave_checks.py` | Bundle/run/replay integration and measurement-window validation |
| `WAVE_PRECISION.md` | Carry error, full-state growth, normalization and reciprocal-coupling obstruction |
| `GEOMETRY.md` | Logical topology, embedding and original Boolean obstruction |
| `PHYSICS.md` | Physical claims and unresolved acceptance criteria |

## Primary comparison literature

- [Thampi et al., Isotropic discrete Laplacian operators from lattice hydrodynamics](https://arxiv.org/abs/1202.3299)
  distinguish leading isotropy from anisotropic lattice error and construct
  larger spatial stencils. Their additional neighbors are not inserted here.
- [Seibold, Minimal positive stencils in meshfree finite difference methods for the Poisson equation](https://arxiv.org/abs/0802.2674)
  derives scalar stencil moment constraints. In three dimensions, first and
  second moments supply nine scalar conditions. Six generic scalar edge
  weights cannot generally satisfy them. Internal channels and multiple
  ordinary updates require their own analysis.
- [O'Reilly and Petersson, Energy conservative SBP discretizations of the acoustic wave equation in covariant form on staggered curvilinear grids](https://arxiv.org/abs/1907.01105)
  treat off-diagonal metric terms and positivity on nonorthogonal grids. This
  candidate's scalar gate does not implement that full metric.

The recurrence, conserved account and carry bounds are derivations for this
repository. These papers supply comparison methods and do not certify its
physical interpretation.
