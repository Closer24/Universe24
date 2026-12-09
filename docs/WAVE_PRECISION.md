# Finite-horizon precision of the coherent signal

The alternating-geometry candidate has a quantitative approximation theorem
for arbitrary integer signal amplitude. Its preparation does not need an
exponentially large amplitude merely to approximate its reduced wave on a
finite time interval. The special amplitude `3**H` still supplies the stronger
property of exact agreement through tick `H`.

This note concerns the fixed tensor in
[`coherent_wave.py`](../universe24/algebra/coherent_wave.py) and the domain in
[COHERENT_WAVE.md](COHERENT_WAVE.md). It does not extend the supported Boolean
occupation sector or prove a general physical metric. The derivation uses the
complete Engine recurrence, including its retained carries.

## Domain and time convention

Take an even periodic side length `L >= 4`, with `N = L**3` nodes. Both runs
have the same alternating one-hot marker preparation. Initial `a` differences
within each central pair vanish. Initial `b` has one unit central difference
at each even-parity node and zero central difference elsewhere. Every initial
carry is 5. The signal changes both members of a central pair equally, so it
does not change these markers. All initial arrays are complete.

Write `c(g)` for the central partner of channel `g`. In each run the fixed
polynomial satisfies `u_c(g) = u_g`, so equal paired carries stay equal and

\[
m_{g,t+1}=-m_{g,t-1},\qquad
m_{g,t}=b_{g,t}-b_{c(g),t}.
\]

The two runs therefore retain identical markers for every tick, regardless
of signal amplitude or agreement between the carries of different runs.
Their spatial gate is closed at even input ticks and open at odd input ticks.
The equality of markers follows from the Engine. No observer enforces it.

Define the exact integer signal difference

\[
X_t=b^{\rm signal}_t-b^{\rm reference}_t,\qquad
X_{-1}=a^{\rm signal}_0-a^{\rm reference}_0.
\]

Thus tick 0 denotes the supplied `b` array and tick -1 denotes the supplied
`a` array. The usual point preparation has `X_-1 = 0` and `X_0 = A` in all
48 channels at one node, with zero signal at other nodes. The positive integer
`A` can be supplied as the `amplitude` argument to `prepare_alternating`.
The theorem also applies to other complete central-even initial signal
differences with the same markers and carries.

All vectors below belong to the central-even subspace. The norm is

\[
\|v\|_{\rm RMS}
=\left(\frac1{48N}\sum_{g,i}|v_g(i)|^2\right)^{1/2}.
\]

The constant normalization does not change operator norms, orthogonality or
selfadjointness. All statements hold in this finite periodic vector space.

## Exact recurrence including carries

Let `T` and `T^-1` be the onsite permutations of the three-cycles on central
pairs, and let `F` be the reciprocal spatial edge permutation. On the
central-even subspace, `F* = F` and `F**2 = I`. Define

\[
P=\frac13(I+T+T^{-1}),\qquad Q=I-P,
\]

\[
B=\frac23(T+T^{-1}+F)
 =\frac23(3P-I+F).
\]

`P` is an orthogonal projection. The bounds on `T+T^-1` and `F` give

\[
-\frac43I\ \le B\le 2I,\qquad \|B\|\le2.
\]

For input tick `t`, set `A_t = 2P` when `t` is even and `A_t = B` when `t`
is odd. Subtracting the two exact Rule3 updates gives

\[
X_{t+1}=A_tX_t-X_{t-1}+\eta_t,
\qquad
\eta_t=\frac{\Delta r_t-\Delta r_{t+1}}6,
\]

where `Delta r` is the difference between the runs' retained carry arrays.
This identity follows from `6*ell = 2*u + r - r_next` without replacing a
division by a floating-point operation.

Since `2*u + r` is odd when `r` is odd, carries remain in `{1,3,5}`. Thus each
entry of `Delta r` lies in `{-4,-2,0,2,4}` and

\[
\|\eta_t\|_{\rm RMS}\le\epsilon,\qquad \epsilon=\frac43.
\]

Let `bar X_t` solve the unrounded recurrence with the same `X_-1` and `X_0`.
It is an analysis oracle and never feeds the Engine. The error
`e_t = X_t - bar X_t` satisfies

\[
e_{-1}=e_0=0,\qquad
e_{t+1}=A_te_t-e_{t-1}+\eta_t.
\]

The forcing bound requires no probabilistic assumption, cancellation of
rounding errors or divisibility of the signal amplitude.

## The bound

For `n >= 0`, the odd-tick error obeys

\[
\boxed{\|e_{2n+1}\|_{\rm RMS}
\le\frac43(3n^2+7n+4).}
\]

For `n >= 1`, the even-tick error obeys

\[
\boxed{\|e_{2n}\|_{\rm RMS}
\le\frac43(7n^2+10n+4).}
\]

At tick 0 the exact bound is zero. These conservative upper bounds are the
quantities returned by `quantization_rms_bound`. They are not predictions of
the measured error. The formulas can be evaluated exactly using rational
arithmetic.

```python
from fractions import Fraction

def bound_formula(tick):
    if type(tick) is not int or tick < 0:
        raise ValueError("tick must be a nonnegative Python integer")
    if tick == 0:
        return Fraction(0)
    n, odd = divmod(tick, 2)
    polynomial = 3*n*n + 7*n + 4 if odd else 7*n*n + 10*n + 4
    return Fraction(4*polynomial, 3)
```

To bound every tick through `H`, use the maximum of the displayed bounds over
`0..H`. The even and odd formulas should not be assumed to form a monotonic
interleaved sequence. A convenient, looser envelope for positive `H` is
`(4/3)*(7*m*m + 10*m + 4)` with `m = ceil(H/2)`.

### Odd samples and removal of the coupling between projections

Set

\[
y_n=e_{2n+1},\qquad z_n=e_{2n},\qquad
q_n=Qy_n,\qquad \alpha_n=Q\eta_{2n}.
\]

The even input step gives

\[
q_n=-q_{n-1}+\alpha_n,
\qquad q_{-1}=0,
\qquad \|q_n\|\le(n+1)\epsilon.
\]

On the range of `P`, define

\[
C=\frac23I_P+\frac43PFP,\qquad
K=\frac43PFQ.
\]

Substitution of the intervening odd input step gives

\[
Py_{n+1}=CPy_n-Py_{n-1}+Kq_n+f_n,
\]

\[
f_n=P\eta_{2n}+P\eta_{2n+2}+2P\eta_{2n+1},
\qquad \|f_n\|\le4\epsilon.
\]

`PFP` is selfadjoint with spectrum in `[-1,1]`. Therefore
`spectrum(C)` lies in `[-2/3,2]`, and `C+2I_P` is invertible with inverse norm
at most `3/4`. Introduce

\[
R=(C+2I_P)^{-1}K,\qquad \|R\|\le1,
\qquad w_n=Py_n+Rq_n.
\]

This is a change of variables in the proof, not a state projection or an
additional runtime array. Using
`q_(n+1) + q_(n-1) = -2*q_n + alpha_(n+1) + alpha_n` removes the term in
`q_n` and yields

\[
w_{n+1}=Cw_n-w_{n-1}+g_n,
\qquad
g_n=f_n+R(\alpha_{n+1}+\alpha_n).
\]

Here `w_-1 = 0`, `||w_0|| <= 2*epsilon` and `||g_n|| <= 6*epsilon`.
For the Chebyshev polynomials of the second kind,
`||U_j(C/2)|| <= j+1`, since the spectrum of `C/2` is contained in `[-1,1]`.
The exact forced recurrence therefore gives

\[
\|w_n\|
\le2(n+1)\epsilon+6\epsilon\sum_{j=0}^{n-1}(n-j)
=\epsilon(n+1)(3n+2).
\]

As a consequence,

\[
\|Py_n\|\le3\epsilon(n+1)^2,
\qquad
\|y_n\|\le\epsilon(3n^2+7n+4).
\]

The argument uses a triangle inequality between orthogonal components, so
the resulting constant is deliberately conservative.

### Even samples

Define operators from the range of `P` to the range of `Q`,

\[
S=QBP=\frac23QFP,\qquad
D=S(C+2I_P)^{-1}.
\]

Then `||S|| <= 2/3`, `||D|| <= 1/2`, and `||QBQ|| <= 4/3`. Set

\[
\widetilde v_n=Qz_n-D(w_n+w_{n-1}).
\]

The exact even-sample recurrence becomes

\[
\widetilde v_{n+1}
=-\widetilde v_n+(QBQ-SR)q_n
 +Q\eta_{2n+1}-Dg_n.
\]

Since `||QBQ-SR|| <= 2` and `||tilde v_0|| <= epsilon`, summing this first
order recurrence gives

\[
\|\widetilde v_n\|
\le\epsilon+\sum_{j=0}^{n-1}[2(j+1)+4]\epsilon
=\epsilon(n^2+5n+1).
\]

Restoring `Qz_n` and using the bounds for `w_n` and `w_(n-1)` gives

\[
\|Qz_n\|\le\epsilon(4n^2+7n+2).
\]

The other component is determined directly by the even input step,

\[
Pz_n=\frac12(Py_n+Py_{n-1}-P\eta_{2n}),
\]

so

\[
\|Pz_n\|\le\epsilon(3n^2+3n+2),
\qquad
\|z_n\|\le\epsilon(7n^2+10n+4).
\]

This proves the bound for the complete error, including components outside
the triangle-uniform acoustic subspace. No bounded-energy assertion for the
full integer state is needed.

## Corollary for the actual state magnitude

There is also an all-time polynomial magnitude bound for a single complete
run in this same invariant marker sector. It is conditional on that sector
and does not apply to arbitrary integer initial data for the cubic tensor.

Define the central-even part of the actual retained state by

\[
\sigma_t=\frac12(b_t+b_{c,t}),\qquad
\sigma_{-1}=\frac12(a_0+a_{c,0}).
\]

These readouts may be half-integers. They are not additional retained state.
Since paired carries within the run agree, the exact single-run equation is

\[
\sigma_{t+1}=A_t\sigma_t-\sigma_{t-1}+\zeta_t,
\qquad
\zeta_t=\frac{r_t-r_{t+1}}6,
\qquad \|\zeta_t\|_{\rm RMS}\le\frac23.
\]

The same error proof therefore applies with `epsilon = 2/3`. Its homogeneous
solution `h_t`, with `h_-1 = sigma_-1` and `h_0 = sigma_0`, has at most linear
growth for arbitrary such initial central-even values. To see this, put

\[
d_0=\|h_{-1}\|_{\rm RMS}+\|h_0\|_{\rm RMS}.
\]

The transformations above now give
`Q*h_(2n+1) = (-1)**(n+1)*Q*h_-1`, and

\[
w_{-1}=Ph_{-1}+RQh_{-1},\qquad
w_0=2Ph_0-w_{-1},\qquad
w_{n+1}=Cw_n-w_{n-1}.
\]

The Chebyshev bound implies

\[
\|w_n\|
\le2(n+1)\|h_0\|+(4n+2)\|h_{-1}\|
\le(4n+2)d_0.
\]

Restoring the two projections gives

\[
\|h_{2n+1}\|\le4(n+1)d_0.
\]

For the even samples, `||tilde v_0|| <= 2*d_0`, and their transformed first
order recurrence has forcing at most `2*d_0` per two-tick cycle. Consequently
`||tilde v_n|| <= 2*(n+1)*d_0`. Restoring `D*(w_n+w_(n-1))` gives
`||Q*h_(2n)|| <= (6*n+2)*d_0`. The identity for `P*z_n` gives
`||P*h_(2n)|| <= (4*n+1)*d_0`, and hence, for `n >= 1`,

\[
\|h_{2n}\|\le(10n+3)d_0.
\]

Combining these estimates with the forced-error bound proves

\[
\|\sigma_{2n+1}\|_{\rm RMS}
\le4(n+1)d_0+\frac23(3n^2+7n+4),
\]

\[
\|\sigma_{2n}\|_{\rm RMS}
\le(10n+3)d_0+\frac23(7n^2+10n+4),\qquad n\ge1.
\]

At tick 0 use the supplied norm. The marker satisfies `|m_g(i)| <= 1` for
all time, so the actual integers obey

\[
\max_{g,i}|b_g(i)|
\le\sqrt{48N}\,\|\sigma_t\|_{\rm RMS}+\frac12.
\]

For positive ticks, `a_t = b_(t-1)`, while every carry remains at most 5.
Thus the magnitude of every retained integer grows at most quadratically in
time on this sector. With fixed initial arrays and fixed finite `N`, its
maximum magnitude bit length is `O(log(1+t))`. The estimate includes the
reference background and the signal in a single actual run. It does not
infer state growth solely from the difference between two runs.

Polynomial growth permits secular drift and is not a claim of uniformly
bounded amplitudes or conserved physical energy. Measurements of peak bits
remain useful because the bound is conservative. Initial markers or carries
outside the stated invariant sector require a new analysis.

## Amplitude, bit cost and observable calibration

Let `C_H` be the maximum error bound through tick `H`. For a prescribed
amplitude-normalized tolerance `delta > 0`, the sufficient condition

\[
A\ge C_H/\delta
\]

gives `RMS(error)/A <= delta`. It requires `A = O(H**2/delta)` and an initial
amplitude bit budget `O(log H + log(1/delta))`. By comparison, the exact
divisibility preparation `A = 3**H` requires an initial bit budget linear in
`H`. These statements concern required precision of the supplied signal.
The actual maximum bit length of all `a`, `b` and `r` arrays must still be
measured and reported for each Engine run.

`RMS(error)/A` is not necessarily the error relative to the field's own RMS.
For the point source occupying one node in all 48 channels,

\[
\|X_0\|_{\rm RMS}=A/\sqrt N.
\]

An error bound relative to that initial source norm thus requires
`A >= sqrt(N)*C_H/delta`. For boxes with `L = O(H)`, this is sufficient with
`A = O(H**(7/2)/delta)`, which is still polynomial. For another source profile,
use its actual norm. A small absolute field error need not be a small relative
error near a node of the wave or in a low-intensity angular bin.

The reduced acoustic dispersion and this carry estimate address different
errors. The former has a finite-wavelength phase-speed correction, while the
latter bounds the difference between the integer Engine and the unrounded
recurrence on a finite horizon. A convergence study must control both. In
particular an accumulated phase error also depends on observation time and
wavelength. Neither estimate alone proves isotropic point-source intensity,
front speed, a physical energy interpretation or a continuum limit for every
possible source.

Different carries provide a bounded forcing in this proof. The conserved
quadratic quantity of an unforced reduced recurrence therefore cannot be
asserted as an exact conserved energy of these general rounded runs. The
Engine still reverses all retained integers exactly. Approximation accuracy,
exact inversion and physical energy conservation are separate claims.

## A 64-tick complete Engine precision comparison

Two finite periodic L=4 runs with H=64 exercise the nonzero carry forcing.
The table compares the actual matched-run difference against the exact
rational unrounded recurrence at all 65 snapshots. Both signal and reference
states rewind exactly through all 64 ticks. Carries between the matched runs
first differ at tick 2.

| Quantity | Low-amplitude control | Larger signal |
| --- | --- | --- |
| Amplitude A | 7 | 32768 = 8*H**2 |
| Initial maximum absolute a,b | 8 | 32769 |
| Peak maximum absolute a,b | 83 | 65537 |
| Peak bits | 7 | 17 |
| Maximum RMS error | 25.93926873 | 30.25951369 |
| Maximum RMS error / A | 370.560982% | 0.092344707% |
| Maximum error / initial source RMS | 2964.487855% | 0.738757658% |

The larger signal uses polynomial-sized preparation. These are measured
errors, substantially below the conservative theorem. The low-amplitude
result remains an unfavorable precision control. Neither result is an
unwrapped front measurement, since propagation crosses the periodic box.

The following reproducer uses only Engine to advance complete states. Its
integer numerator recurrence is an independent passive oracle. Generated
output belongs under ignored `runs/`.

```python
from fractions import Fraction
import numpy as np

from universe24.core import Engine
from universe24.algebra.coherent_wave import (
    TURN, BACK, EDGE, FRAMES, coherent_tensor, prepare_alternating,
    quantization_rms_bound,
)

engine = Engine(coherent_tensor())
L, H = 4, 64
for amplitude in (7, 32768):
    seed = prepare_alternating(L, H, amplitude=amplitude)
    reference_seed = prepare_alternating(L, H, signal=False, amplitude=amplitude)
    state, reference = seed, reference_seed
    previous = np.zeros(state.b.shape, dtype=object)
    numerator = state.b.astype(object) - reference.b.astype(object)
    denominator = 1
    peak, max_mse = state.max_abs(), Fraction()
    for t in range(H):
        edge = numerator if t % 2 == 0 else np.array([
            numerator[EDGE[g], state.lattice.shift_index(FRAMES[g])]
            for g in range(48)
        ], dtype=object)
        previous, numerator = numerator, (
            2 * (numerator[list(TURN)] + numerator[list(BACK)] + edge)
            - 9 * previous
        )
        denominator *= 3
        state, reference = engine.step(state), engine.step(reference)
        delta = state.b.astype(object) - reference.b.astype(object)
        error_numerator = denominator * delta - numerator
        mse = Fraction(
            sum(int(v)**2 for v in error_numerator.flat),
            error_numerator.size * denominator**2,
        )
        assert mse <= quantization_rms_bound(t + 1)**2
        max_mse = max(max_mse, mse)
        peak = max(peak, state.max_abs())
    assert engine.rewind(state, H).same_as(seed)
    assert engine.rewind(reference, H).same_as(reference_seed)
    rms = float(max_mse)**0.5  # Passive display only.
    print(amplitude, peak, peak.bit_length(), rms, rms/amplitude)
```

## Remaining geometric limitations

### Changing marker direction can leave the signal recurrence identical

In the separated one-hot checkerboard domain, change the central-pair label
of any marked node without changing the marker magnitude. Every marked-phase
edge still has `M_ij = 1`; every flat-phase edge still has `M_ij = 0`.
Nevertheless the decoded displacement

\[
p_i=\sum_{g\ {\rm in\ central\ pairs}}R_ge_x\,m_g(i)^2
\]

can change, and so can the physical bonds `48*e + p_j - p_i`. For the exact
divisibility preparation, the matched signal differential is identical in
these differently oriented geometries. For arbitrary amplitude, the ideal
recurrence is identical and the theorem bounds each run's quantization
deviation; it does not require their rounding histories to be identical.

The gate measures a scalar marker magnitude. A moving-versus-flat comparison
does not establish sensitivity to an arbitrary Gram tensor or a shared
physical metric. Small bounded endpoint displacement does not itself prove
angular-intensity isotropy.

### A reciprocal cubic term does not preserve the proved marker orbit

For one isolated marker the current spatial weight is `w(m) = 1-m*m`. It is
the unique quadratic polynomial with

\[
w(0)=1,\qquad w(1)=w(-1)=0.
\]

Its derivatives at the marked values are nonzero. An edge potential
proportional to `w(m)*(Delta s)**2` has a reciprocal marker force proportional
to `m*(Delta s)**2`, which is nonzero when a marked edge carries a signal
gradient. It therefore changes the period-four marker orbit and invalidates
the particular alternating-matrix proof used above.

More explicitly, differentiating the existing signal edge potential produces
the cubic completion

\[
u_g^{\rm completed}(i)=u_g^{\rm current}(i)+m_g(i)J_i,\qquad
u_{c(g)}^{\rm completed}(i)=u_g^{\rm current}(i)-m_g(i)J_i,
\]

\[
J_i=\sum_{\text{24 pair ports at }i}
       [s_{gE}(j)-s_g(i)]^2.
\]

These terms can satisfy integer coefficients, degree three, one-edge
monomial support and covariance. However, their force grows quadratically
with signal amplitude. The corresponding `1-M_ij` edge potential contains
a negative quartic term and is unbounded below outside the special marker
domain. Exact Rule3 inversion does not supply the missing stability or
invariant-domain proof. Adding this term would require a new analysis of
the complete law and preparation.

The alternative weight `(1-m*m)**2` has stationary zeros at both marked
values, but multiplying it by a signal difference produces a degree-five
force, outside the project's degree-three contract. Its stationary zeros
would also remove reciprocal forcing within that exact marked sector.

This is an obstruction for preserving this particular alternating gate and
marker orbit while adding the indicated reciprocal potential. It is not a
general impossibility theorem for all 48-channel constructions. A replacement
with backreaction requires its own stable domain, metric tests and complete
Engine proof.
