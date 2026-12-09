# Universe24

One reversible integer engine, one finite-capacity coupling, and a passive
click-replay board. Each node has six face ports and 48 counted channels,
eight per face. The directional state lives inside the nodes; adjacent nodes
share an edge identity without a separate link memory or controller.

The current law makes transfer depend on occupation at both ends of an edge,
then turns channels toward other faces. It conserves total occupation and
rewinds exactly. **This implements local capacity feedback, not an established
Einstein universe or a universal load-balancing algorithm.** Some tested
preparations disperse better than free transport; others disperse worse.
Matter, dark matter, a shared spacetime metric and gravitational waves have
not been identified under this law.

## Run from a concentrated preparation

```bash
python -m pip install .
python -m universe24 prepare-model --size 7 --radius 1 --out runs/input
python -m universe24 run --bundle runs/input --steps 24 --out runs/output
python -m universe24 verify --run runs/output
python -m universe24 board --run runs/output --out runs/board.html
```

Open `runs/board.html`. Use new output paths. The self-contained board shows
recorded node occupation, blocked capacity, all six faces, concentration,
integer magnitude bits and the fixed arithmetic work count. Its playback
controls select recorded frames; they do not run another physics engine.

`--pattern burst` is the default. The radius-1 seed fills all 48 slots at seven
central nodes and declares an asymmetric 30-slot boundary halo: total
occupation 366. The halo activates the capacity gate. It is prepared initial
data, not an emergent species. The default radius 0 has total occupation 54.
`--center x y z` translates the preparation; `--root 0..47` selects its frame.
`--pattern pulse` prepares one occupied slot; `--pattern vacuum` prepares none.
The Python `prepare_occupation` API accepts complete arbitrary Boolean fields
for all 48 channels. Every preparation uses the same tensor.

A necessary control is the symmetric burst:

```bash
python -m universe24 prepare-model --size 7 --radius 1 --no-halo --out runs/control-input
python -m universe24 run --bundle runs/control-input --steps 24 --out runs/control-output
python -m universe24 board --run runs/control-output --out runs/control-board.html
```

This central-pair-symmetric preparation never activates the three-slot gate;
its outward motion is exactly free transport. A spreading picture alone is
therefore insufficient evidence of adaptive distribution. Neither preparation
is a demonstrated cosmological Big Bang.

## Gears, capacity and exact conservation

Every channel retains `(a,b,r)` and follows the same update:

```python
ell, r_next = divmod(2*u + r, 6)
a_next = b
b_next = ell - a
```

The fixed integer polynomial `u` has degree at most three. All outputs read
one old snapshot, and each monomial touches the target and at most one face
edge. Exactly 48 channels means 144 retained integers per node. There is no
runtime queue, injection, clipping, discarded history or extra clock bank.

In the proved sector, `b=1+occupation`, with Boolean occupation. Four slots
form an edge quartet: two inside each endpoint. If three are occupied, the
edge stage holds them; otherwise it cyclically exchanges values across the
edge. A fixed onsite permutation then turns the channels. The gate is a
reversible conservative permutation, expanded into one **672-monomial tensor**
with exact joint binary-octahedral channel/cube covariance. All future and
past prepared values remain positive: `a,b` in `{1,2}`, carries in `1..5`.

The conserved account is

\[
Q(x)=\sum_{g=0}^{47}(b_g(x)-1),\qquad 0\leq Q(x)\leq48.
\]

Each node's change in Q equals its signed edge currents. Both neighbors
influence those currents. A four-run causal control confirms that downstream
occupation changes aggregate transported load, beyond unconditional turning.
There are no light/matter/dark-matter branches in the update rule.

The fixed work schedule is 672 monomial evaluations, 1,440 factor reads and
multiplications, and 48 Rule3 divmods per node per update. This sector does not
make integers grow with traffic. Occupied transport capacity, integer bit
length and CPU cost are different quantities; Q is not yet physical energy.
The finite reversible sector recurs, so concentration and structural complexity
cannot be strictly monotonic forever.

## What the runs establish

A 24-update, size-7 radius-1 run conserves all 366 occupied slots. At updates
0, 5 and 12, occupied-node support is 25, 137 and 32 respectively; concentration
falls and then rises. This is redistribution with reconcentration.

Two prescribed comparisons against unconditional edge flow with the same
onsite turning expose the limits:

| Preparation and window | Lower concentration | Higher concentration |
| --- | --- | --- |
| 16 sparse side-3 cubes, size 7, update 8 | 13 | 3 |
| 16 denser side-2 cubes, size 5, integrated updates 1..30 | 5 | 11 |

The detailed domains and equations are in [MODEL.md](docs/MODEL.md).
[LOAD_DISTRIBUTION.md](docs/LOAD_DISTRIBUTION.md) compares the construction with
backpressure, conservative computation, Regge calculus and Jacobson's work.
Those papers do not identify computational congestion with Einstein gravity.
Scalar Q conservation does not establish momentum or stress-energy
conservation; a natural free-carrier momentum proxy fails at a blocked
collision. An isolated carrier takes one edge per update but follows a
three-axis microscopic turning path. It is not yet a Maxwell photon.

## The observer sees clicks

```bash
python -m universe24 observe-clicks --clicks runs/output/clicks.jsonl.gz
```

The standalone observer inspects only canonical arithmetic records. With
explicit initial `a,b` calibration it can reconstruct a channel. The board
uses all 48 calibrated channels from the sealed initial bundle plus the saved
clicks and validation provenance; it never reads `full_trace` or advances an
Engine. Public initial calibration is disclosed, not inferred from silence. The board
checks the exact tensor and the initial forward-sector relation before
reconstructing the recorded history.

The update index orders saved events; it is not a measured proper clock.
The current tensor emits only C0. C2 is an arithmetic class, not a third
handshake or a quantum mechanism. These clicks are not calibrated photon
counts. See [OBSERVATION.md](docs/OBSERVATION.md).

## Verification and repository scope

```bash
python -m unittest discover -s universe24/tests -t . -v
python -m universe24.system.checks --out runs/system-smoke
python -m universe24 verify --run runs/system-smoke/run
python -m universe24 status
```

Tests cover the independent scalar Engine oracle, inverse, arbitrary large
integers, all 48 symmetries, all 16 edge words, positive prepared histories,
node continuity, causal feedback, symmetric null control, immutable bundles,
and calibrated click-only board reconstruction. The generic smoke is an
Engine/I/O check, not a second physical model.

`verify --require-physics` deliberately fails while the criteria in
[PHYSICS.md](docs/PHYSICS.md) remain unresolved. Green software checks do not
change that result. The [execution contract](docs/ONE_SYSTEM.md) describes the
shared state budget and immutable replay.

There is one installed CLI, one Engine in `core/`, and one built-in model in
`model.py`. Generic `prepare` seals complete explicit tensors/seeds for Engine
validation; it does not grant physical acceptance. Generated runs remain
ignored. Historical experiments and tracked outputs were removed from the
current tree; their sources remain in [Git history at
2d0ca44](https://github.com/Closer24/Universe24/tree/2d0ca44f9dbda7da2e97da439c9a11a92134fa14).
The previous independent-face clock law remains in [revision
2659ad8](https://github.com/Closer24/Universe24/tree/2659ad887f874eb67e15c57e5ebf8dead8c12f95).
Its E/B and residence-time results do not transfer to this replacement law.

## Topology versus candidate dynamical geometry

The six-port cube is a logical address graph, not a measured spatial metric.
[GEOMETRY.md](docs/GEOMETRY.md) describes a state-derived embedding with dynamic
shared bond lengths and angles and an explicit cubic geometry-sensitive research
coupling. It preserves the original Boolean sector and does not establish optical
isotropy. The default law, 48-channel budget and exact Engine remain unchanged.

The full Engine counterexample is reproducible with
`python -m unittest universe24.tests.test_isotropy_engine -v`.
A symmetric point source retains six axial rays at step one and eight
diagonal rays at steps three and six, even in the candidate dynamic embedding.
See the exact fourth-order angular diagnostic in [GEOMETRY.md](docs/GEOMETRY.md).
The original optical acceptance gate remains blocked.

## Coherent signal and a reproducible full Engine audit

The explicit [coherent-wave candidate](docs/COHERENT_WAVE.md) uses the same
48 counted channels and Engine, with central-pair sums carrying a signed
wave and differences encoding an autonomous alternating geometry. Its fixed
cubic tensor has an isotropic long-wavelength acoustic limit, speed 1/6,
and a nonnegative conserved quadratic account on the exact differential
sector. [WAVE_PRECISION.md](docs/WAVE_PRECISION.md) proves quadratic carry
error and complete-state magnitude bounds in its invariant marker sector.
Polynomial preparation amplitude suffices for approximate accuracy.

```bash
python -m universe24.system.wave_checks --out runs/wave-checks --size 8 --steps 3
python -m universe24 verify --run runs/wave-checks/moving_signal
```

This audit seals four complete schema-3 inputs with one identical tensor
and runs them through the ordinary executor, inverse, rewind and replay.
It reports bond lengths and angles, energy, angular moments beyond second
order, radius, phase/group dispersion and every run's integer widths.
The L=8,H=3 moving run reaches 6 bits and conserves the reduced energy
numerator 839,808. Its fourth angular moment is 266/865 at tick 3, so the
sharp source still fails isotropy. Geometry affects the signal, while
signal backreaction and a general metric coupling remain unresolved.

The default `prepare-model` continues to use the proved Boolean capacity
law. Each tensor's evidence and conservation domain are recorded separately.
No additional installed model selector or evolution engine is introduced.
The [file responsibility table](docs/COHERENT_WAVE.md#files-and-responsibilities)
maps the compiler, preparation, audit, tests and explanatory documents.

## Einstein compatibility and reciprocal intrinsic-metric control

[Einstein compatibility](docs/EINSTEIN_COMPATIBILITY.md) derives the
obstructions to a displacement-only metric and autonomous-marker
backreaction. It records an explicitly reciprocal cubic intrinsic spatial
metric candidate, full Engine source/feedback and growth tests, and an
independent linearized Einstein/Bianchi diagnostic. Its catastrophic
bit growth and missing kinetic stress reject physical acceptance. The
supported Boolean law and its results are unchanged.

## Integer automata and finite simple groups

[AUTOMATA_FINITE_GROUPS.md](docs/AUTOMATA_FINITE_GROUPS.md) gives a proof in
words and exact integer certificates for the next design question. The
current conservative cyclic four-slot architecture admits exactly 128
reversible gates. On the entire central-paired sector, 64 hold and 64 give
the same free crossing as before. Only 4 complete tensors pass the full
positive-sign polynomial-gradient reciprocity test; all 4 are linear.
Changing only that gate therefore cannot supply the requested nonlinear
reciprocal repair and an isotropic paired point source.

The finite-simple-group audit checks A5 and a 12-direction icosahedral angular
reference with integer arithmetic. All 56 moment tests through degree 5
pass; degree 6 retains anisotropy. A5 can act on 48 abstract labels, but
cannot replace the required transitive 48-row action or act faithfully on
the six cube ports while preserving their opposite pairs. This is an exact
angular benchmark and a representation check, not an added physical metric.

```bash
python -m universe24.system.automata_checks --out runs/automata-checks --steps 32
python -m unittest universe24.tests.test_finite_gate universe24.tests.test_finite_group_audit -v
```

The full Engine audit seals and replays three mechanical controls. In their
proved preparation domain, value banks stay in 1 and 2, carries stay in
1 through 5, and all 144 retained integers need at most 3 magnitude bits.
The invariant-domain proof covers arbitrary run length; the finite runs
check the implementation and retain the freely crossing and nonspreading
negative controls. The unstable intrinsic-metric candidate remains rejected,
and no Einstein or optical acceptance criterion is relaxed.
