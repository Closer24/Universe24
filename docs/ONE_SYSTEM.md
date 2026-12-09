# One execution and state contract

There is one supported CLI (`python -m universe24`), one built-in coupling
(`universe24/capacity-scatter48` in `model.py`), and one Engine. Preparation
seals a complete immutable bundle; execution saves transitions and passive
canonical clicks; verification checks reexecution, inverse and every record.
Trace files and load measurements never feed the dynamics.

1. Every channel uses exactly `ell,r_next=divmod(2*u+r,6); a_next=b; b_next=ell-a`.
2. Exactly 48 explicit channels retain `(a,b,r)` at each node: 144 integers,
   including any proposed memories, clocks or geometry. No padding, hidden link
   queue, edge history, discarded carry or extra dynamically evolving workspace.
3. Updates are synchronous from one complete old snapshot. The tensor has
   integer coefficients and degree at most three. Each monomial has target plus
   at most one face edge support. No diagonal reads or runtime callback.
4. Every supported schema-3 bundle obeys `2O-left-regular-cube/1`. Old-a
   dependency acyclicity and transitivity exclude old-a reads for this action.
   See [the exact algebra](COUPLING_ALGEBRA.md).
5. Tensor, seed, exhaustive ownership, protocol and model metadata are bound
   by hashes. Execution rejects corruption and recomputes the law certificate.
   A model name, role or user-supplied physics label grants no acceptance.
6. Raw engine arithmetic supports arbitrary signed integers. The selected
   built-in preparation proves a narrower positive Boolean occupation domain
   under forward and inverse evolution. These are different assertions.
7. Fixed operation count does not bound integer bit growth or wall-clock cost.
   Run reports expose integer costs. Global update index orders computation;
   it is not a privileged physical proper time inferred from observations.

The six node ports group eight regular channels each by direction. An edge
reference identifies the same periodic adjacency from either endpoint; it
adds no dynamical state or shared metric length. All 48 current rows encode
live occupation through `b=1+z`, with Boolean z. There are no static marker rows
or separate clock counters. Edge quartets contain two slots inside each
endpoint. Exactly three occupied slots hold the quartet during the edge
stage; other words rotate across the edge. A fixed onsite permutation then
turns channels between faces. The 672-term cubic tensor performs both stages
within the unchanged Engine. See [MODEL.md](MODEL.md) for the exact map.

The same rule applies regardless of observer labels. Node occupation Q is
between 0 and 48, its global total is conserved, and its local change equals
signed edge currents. This supplies real occupation-dependent feedback, but
not a guarantee that every distribution becomes more uniform. Retain both
the symmetric free-transport preparation and unfavorable concentration
comparisons. Local holding is not a stored geometric edge length, and the
scalar Q is not a stress-energy tensor.

The default burst has a fully occupied core and an explicitly prepared
asymmetric boundary halo. It activates capacity feedback without adding a
runtime source. Pulse and vacuum preparations use the same tensor. Preparation
choices are sealed initial data, not species definitions or evidence of a
cosmological Big Bang.

The board reconstructs recorded histories from canonical clicks and the sealed
initial state, explicitly disclosed as public calibration and checked against
the proved positive forward sector. It does not open the full transition trace
or advance a second Engine. Its checksum and provenance checks do not replace
independent replay for completeness. Constant
carries give only C0 clicks in this sector. Neither addresses nor host update
indices are inferred metric coordinates or proper time. See
[the observer contract](OBSERVATION.md).

One physical interpretation must ultimately use the same tensor, seed domain,
source accounts and metric for every retained subsystem. Separate tensors'
successes cannot be pooled. The current physical criteria in [PHYSICS.md](PHYSICS.md)
remain blocked where stated; `verify --require-physics` fails accordingly.

Generated local runs belong under ignored `runs/`. Historical experiments and
tracked outputs are absent from the current tree; the README pins their Git
history. Engine tests and the independent scalar oracle remain active. Run
full unittest discovery and `python -m universe24.system.checks` after
structural changes, and review the final diff before publishing.

## Logical topology and physical geometry

The six ports are logical reciprocal adjacencies, not calibrated physical
angles or lengths. The candidate embedding in [GEOMETRY.md](GEOMETRY.md)
derives bond vectors and Gram data from counted state with no new bank.
Only a fixed admitted integer tensor may couple geometry back into the
same Engine. The candidate correction leaves the entire Boolean map
unchanged. The full Engine angular-moment counterexample in that document
is mandatory evidence against an isotropy claim for this sector; exact 2O
covariance and replay alone do not pass the physical gate. A new optical
claim must establish directional propagation and refinement in the same
law, not import a result from a separate wave solver.

## Coherent-wave evidence through the same execution path

The explicit replacement tensor in [COHERENT_WAVE.md](COHERENT_WAVE.md)
uses signed pair sums and counted pair differences. It is submitted through
ordinary generic schema-3 bundles. Every row has exhaustive ownership and
purpose metadata, and every bundle receives the same 48-channel, locality,
integer and exact 2O checks. `system.wave_checks` exercises four such inputs
with one tensor through `run_bundle`, then reads their verified saved states.
It does not register another built-in model or advance a reduced solver.

The reduced-wave energy uses two saved odd samples, including the initial
a bank when needed. Those samples are observer inputs and never influence
execution. Its exact conservation claim specifies the matched-carry horizon.
General integer amplitudes retain their carries and satisfy a quantitative
approximation bound instead. [WAVE_PRECISION.md](WAVE_PRECISION.md) also
bounds the complete state magnitude in the declared invariant marker sector.
It includes the reference background and all three retained banks.

The audit retains sharp-source anisotropy and absent signal backreaction.
Its tensor and diagnostic-source hashes record the definitions used for
each report. Ordinary `verify --run` checks the saved Engine execution;
re-running `wave_checks` reproduces the composite diagnostics. The physical
acceptance gate remains unresolved for this
candidate. The built-in Boolean Q, its positivity proof and negative controls
continue to apply to their original fixed tensor.

## Finite automata and group certificates

The [finite automata audit](AUTOMATA_FINITE_GROUPS.md) compiles and checks
the complete class of conservative cyclic four-slot gates before execution.
It introduces no run-time gate interpreter, clock, state projection or
additional model selector. Its built-in specification compiles to exactly
the existing tensor. `system.automata_checks` uses ordinary sealed bundles
and the same executor for three explicitly separate mechanical controls.
Their tensor hashes prevent pooling those controls into one claimed law.

The bounded-domain induction requires both prepared value banks; it does
not apply to arbitrary integer seeds. All retained values, including the
carry bank, are measured. Static A5 permutations and exact angular coordinate
pairs belong to the proof audit and never become node state. Any future
use as retained coordinates must count both members of each pair. The
mandatory regular 2O action, six ports and physical acceptance gate remain
unchanged.
