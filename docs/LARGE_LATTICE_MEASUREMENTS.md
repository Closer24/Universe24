# Large-lattice measurements of the capacity gate

These measurements use the vectorized Boolean-sector step
`universe24.model.occupation_step`, which the test suite checks against the
Engine. The control is the suite's `unconditional_transport`: the same hops
and onsite turns with the capacity hold removed. Both start from the same
occupation. Generated outputs stay outside the repository; the preparations
below are complete enough to regenerate every number.

The spreading measure is S2 = sum_x Q(x)^2. At equal total occupation and
node count it orders runs exactly as normalized concentration does. "Gate
lower" means the capacity gate ended with lower concentration than the
control. Intervals are 95% Wilson intervals for the fraction "gate lower".

## 1. The two published 16-case comparisons with larger samples

Both comparisons in [MODEL.md](MODEL.md) reproduce exactly with the
vectorized step. Continuing the same procedures over 1,000 cases gives:

| Comparison | Cases | Gate lower | Gate higher | Ties | Fraction lower |
| --- | --- | --- | --- | --- | --- |
| Dense, original seeds 9200..9215 | 16 | 5 | 11 | 0 | 0.31 [0.14, 0.56] |
| Dense, same setup, seeds 10000..10999 | 1000 | 506 | 494 | 0 | 0.506 [0.475, 0.537] |
| Sparse, original 16 fields | 16 | 13 | 3 | 0 | 0.81 [0.57, 0.93] |
| Sparse, next 1000 fields of the same generator, 7-cube | 1000 | 462 | 501 | 37 | 0.462 [0.431, 0.493] |
| Same sparse patches centred in a 33-cube | 1000 | 426 | 467 | 107 | 0.426 [0.396, 0.457] |

Dense: 48 rows of `default_rng(seed).integers(0, 2, (48, 8))` on the eight
nodes with components 1 or 2 of a 5-cube; S2 difference summed over updates
1..30. Sparse: `default_rng(73613)`, four discarded `integers(0, 2, (48, 125))`
draws, then successive `random((48, 343)) < 0.25` fields restricted to
`[2:5, 2:5, 2:5]` of a 7-cube (or copied to `[15:18]^3` of a 33-cube); S2
difference at update 8.

Without ties the sparse fractions are 0.480 [0.448, 0.511] and
0.477 [0.444, 0.510]. Neither the improvement (13 of 16) nor the worsening
(11 of 16) survives a larger sample. Both are consistent with sampling noise
around one half. On these preparations the capacity gate has no measurable
systematic effect on concentration.

## 2. Box size and density

Dense side-2 Bernoulli-1/2 patch centred in a periodic L-cube, S2 difference
summed over updates 1..30, seeds 10000..10399:

| L | 5 | 7 | 9 | 17 | 33 |
| --- | --- | --- | --- | --- | --- |
| Fraction lower | 0.458 [0.409, 0.506] | 0.453 [0.404, 0.501] | 0.497 [0.449, 0.546] | 0.500 [0.451, 0.549] | 0.455 [0.407, 0.504] |

Cubes of side s with Bernoulli-p occupation of all 48 channels
(`default_rng(seed).random((48, s**3)) < p`) centred in a 33-cube, updates
1..30, seeds 20000..20099:

| Side | p = 1/4 | p = 1/2 | p = 3/4 |
| --- | --- | --- | --- |
| 2 | 0.48 [0.39, 0.58] | 0.50 [0.40, 0.60] | 0.52 [0.42, 0.61] |
| 4 | 0.52 [0.42, 0.61] | 0.43 [0.34, 0.53] | 0.47 [0.38, 0.57] |
| 8 | 0.49 [0.39, 0.59] | 0.50 [0.40, 0.60] | 0.44 [0.35, 0.54] |

Every interval contains one half. No tested box size, patch size or density
shows a fraction clearly different from it.

## 3. Expansion of a dense cloud in a 64-cube

A side-8 cube with Bernoulli-1/2 occupation (`default_rng(31008)`, total
occupation 12,264) evolves for 48 updates in a 64-cube. Moments use the node
load Q(x) and the displacement d from the cube centre; no occupation reaches
the box faces, so there is no wraparound. "Held" is the fraction of occupied
slots in quartets with exactly three occupied slots.

| Update | Held | MSD gate | MSD control | Shape gate | Shape control | S2 gate / control |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 0.327 | 15.73 | 15.73 | 0.468 | 0.468 | 1.000 |
| 4 | 0.112 | 21.77 | 21.75 | 0.533 | 0.533 | 1.000 |
| 8 | 0.031 | 37.87 | 37.78 | 0.521 | 0.521 | 0.994 |
| 12 | 0 | 63.91 | 63.78 | 0.472 | 0.472 | 1.001 |
| 24 | 0 | 208.11 | 207.83 | 0.391 | 0.391 | 1.001 |
| 48 | 0 | 784.52 | 783.93 | 0.350 | 0.350 | 1.001 |

MSD is the load-weighted mean of |d|^2. Shape is
sum_x Q(x) sum_i d_i^4 / sum_x Q(x) |d|^4. It equals 3/5 for any isotropic
distribution, 1 for motion along the coordinate axes and 1/3 for motion along
the eight body diagonals. A Bernoulli-3/4 side-8 cube and a Bernoulli-3/4
side-4 cube give the same picture (held fraction 0 from update 12 and update 4
respectively; shape 0.351 and 0.338 at update 48).

Observations:

- The gate acts only while the cloud is dense. The held fraction falls from
  about one third to zero within 12 updates, because the cloud dilutes below
  three occupied slots per quartet. From then on the law is free transport.
- Transport is ballistic, not diffusive. The excess MSD grows as t^2/3:
  15.73 + 48^2/3 = 783.7 at update 48. This is the isolated-carrier speed
  1/sqrt(3) from [MODEL.md](MODEL.md). No diffusive regime appears.
- The cloud does not become isotropic. The shape approaches 1/3: the load
  travels along the eight body diagonals R_g(1,1,1), not into a sphere.
- Gate and control differ by less than 0.3% in MSD and 0.6% in S2.

## What this establishes and what it does not

On these preparations the capacity gate is a short-lived, early-time
perturbation of free transport. It produces neither systematic spreading
nor diffusion, and the large-scale motion keeps the cube's body-diagonal
anisotropy. An isotropic or Lorentz-like coarse-grained limit would need
scattering that persists at low density. In lattice-gas automata this comes
from two-particle collisions. The present gate requires three of four slots
occupied. This is a requirement suggested by the data, not a tested
modification.

Not tested here: long-time behaviour in small closed boxes, where the finite
reversible sector recurs; the prepared halo burst; other observables such as
two-point correlations; and other gate thresholds.
