"""Reproducible full-Engine audit of the coherent-wave candidate.

All four controls are ordinary schema-3 bundles executed by run_bundle.  The
saved traces are read only after that executor has replayed and reversed every
complete state. Angular and radial readouts distinguish the positive conserved
reduced-wave density from the separate squared differential amplitude proxy.
Neither account has been identified with electromagnetic energy or intensity.
"""
from __future__ import annotations

import argparse
from fractions import Fraction
import gzip
import hashlib
import json
from pathlib import Path

import numpy as np

from universe24.algebra.coherent_wave import (
    C, PAIRS, acoustic_dispersion, bond, coherent_tensor, marker_displacement,
    prepare_alternating, wave_energy_numerator,
)
from universe24.core import State
from universe24.core import exact_json
from universe24.geometry import SCALE
from universe24.system.bundle import canonical_bytes, create_bundle, load_bundle
from universe24.system.decoder import default_protocol
from universe24.system.runtime import TRACE_FILE, run_bundle

SCHEMA = "universe24/coherent-wave-checks/1"
CASES = ("moving_signal", "moving_reference", "flat_signal", "flat_reference")


def _parameters(L, steps):
    if type(L) is not int or L < 4 or L % 2:
        raise ValueError("even L >= 4 required")
    if type(steps) is not int or steps < 1:
        raise ValueError("steps must be a positive integer")
    # At most one spatial hop per two updates for the alternating preparation.
    # The flat control can hop on every update, so its no-wrap cone is larger.
    if 2 * steps >= L:
        raise ValueError("L must exceed 2 * steps for both no-wrap controls")


def wave_bundle(L, steps, *, moving, signal):
    """Seal all counted channels and the finite-horizon preparation explicitly."""
    _parameters(L, steps)
    if type(moving) is not bool or type(signal) is not bool:
        raise ValueError("moving and signal must be bools")
    tensor = coherent_tensor()
    seed = prepare_alternating(L, steps, moving=moving, signal=signal)
    return create_bundle(
        tensor, seed,
        channels=[dict(index=i, name=g.name, label=g.label,
                       owner="coherent-wave-candidate",
                       purpose="counted pair-sum signal and pair-difference geometry")
                  for i, g in enumerate(tensor.gears)],
        protocol=default_protocol(),
        model=dict(id="coherent-wave-candidate", version="1", role="research",
                   domain="finite-horizon alternating-marker differential wave",
                   preparation=dict(size=L, horizon=steps, moving=moving,
                                    signal=signal, amplitude=3**steps,
                                    source=[L // 2] * 3),
                   physical_acceptance="unresolved"),
    )


def _snapshots(path):
    """Passive reader of a run that run_bundle has already fully verified."""
    yield load_bundle(path / "bundle").seed
    with gzip.open(path / TRACE_FILE, "rt", encoding="utf-8") as stream:
        for line in stream:
            yield State.from_dict(exact_json.loads(line)["after"])


def _ratio(value):
    return str(Fraction(value))


def _weighted_readout(state, weights):
    """Exact physical-coordinate moments of explicitly supplied passive weights.

    The source node is excluded only from angular moments, where a ray has no
    direction.  Its contribution remains in the radius and total weight.  The
    caller must establish the no-wrap window before interpreting these values.
    """
    source = (state.L // 2,) * 3
    source_node = state.lattice.index(*source)
    origin = marker_displacement(state, source_node)
    total = off_source = support = 0
    radius2 = Fraction()
    fourth = Fraction()
    second = [[Fraction() for _ in range(3)] for _ in range(3)]
    for node, raw_weight in enumerate(weights):
        weight = int(raw_weight)
        if weight < 0:
            raise ValueError("nonnegative moment weights required")
        if weight == 0:
            continue
        support += 1
        total += weight
        xyz = state.lattice.coords(node)
        p = marker_displacement(state, node)
        d = tuple(SCALE * (x - c) + q - o
                  for x, c, q, o in zip(xyz, source, p, origin))
        norm2 = sum(x*x for x in d)
        radius2 += weight * Fraction(norm2, SCALE**2)
        if norm2:
            off_source += weight
            fourth += weight * Fraction(sum(x**4 for x in d), norm2**2)
            for i in range(3):
                for j in range(3):
                    second[i][j] += weight * Fraction(d[i] * d[j], norm2)
    angular_defect = None
    a4 = None
    if off_source:
        a4 = _ratio(fourth / off_source - Fraction(3, 5))
        angular_defect = _ratio(sum(
            (second[i][j] / off_source - Fraction(int(i == j), 3))**2
            for i in range(3) for j in range(3)))
    return dict(
        support_nodes=support,
        total_weight=total,
        off_source_fraction=_ratio(Fraction(off_source, total)) if total else None,
        mean_squared_radius=_ratio(radius2 / total) if total else None,
        fourth_cubic_harmonic=a4,
        second_moment_defect_squared=angular_defect,
    )


def amplitude_readout(signal, reference):
    """Moment readout of the squared pair-amplitude proxy, outside evolution."""
    if signal.L != reference.L or signal.G != 48 or reference.G != 48:
        raise ValueError("matched complete 48-channel states required")
    delta = signal.b.astype(object) - reference.b.astype(object)
    if not np.array_equal(delta, delta[list(C)]):
        raise ValueError("differential signal must be central-even")
    weights = [sum(int(delta[g, n])**2 for g in PAIRS) for n in range(signal.N)]
    result = _weighted_readout(signal, weights)
    result["sum_squared_pair_amplitudes"] = result.pop("total_weight")
    return result


def _geometry_witness(state):
    """Two adjacent bonds record a length and an angle change exactly."""
    x, y = bond(state, 0, 0), bond(state, 0, 2)
    return dict(x_bond=list(x), y_bond=list(y),
                x_length_squared=sum(v*v for v in x),
                y_length_squared=sum(v*v for v in y),
                xy_dot=sum(a*b for a, b in zip(x, y)))


def _dispersion_readout():
    """Label floating spectral diagnostics separately from exact Engine data."""
    directions = ((1, 0, 0), (1, 1, 0), (1, 1, 1), (1, 2, 3))
    rows = []
    for wavelength in (8, 16, 32, 64, 128):
        modes = acoustic_dispersion(wavelength, directions)
        row = dict(wavelength=wavelength)
        for name in ("phase_speed", "group_speed", "radial_group_speed"):
            values = [mode[name] for mode in modes]
            spread = (max(values) - min(values)) / (sum(values) / len(values))
            row[name + "_relative_spread"] = repr(spread)
        row["directions"] = [
            dict(direction=list(direction),
                 **{name: repr(mode[name]) for name in
                    ("phase_speed", "group_speed", "radial_group_speed")},
                 group_velocity=[repr(v) for v in mode["group_velocity"]])
            for direction, mode in zip(directions, modes)]
        rows.append(row)
    return dict(method="passive eight-row Bloch eigenproblem; floating diagnostic values encoded as strings",
                units="logical links per Engine tick", rows=rows)


def check_wave(out, *, L=8, steps=3):
    """Run one fixed tensor through four sealed full-state controls and replay."""
    _parameters(L, steps)
    out = Path(out)
    if out.exists() and (not out.is_dir() or any(out.iterdir())):
        raise ValueError("wave-check output must be a new or empty directory")
    out.mkdir(parents=True, exist_ok=True)
    reports = {}
    for name in CASES:
        moving = name.startswith("moving")
        signal = name.endswith("signal")
        bundle = wave_bundle(L, steps, moving=moving, signal=signal)
        # This existing path includes exact step inverse, full rewind, reloading
        # the sealed input, trace replay, and canonical click verification.
        reports[name] = run_bundle(bundle, out / name, steps)
    tensor_hashes = {report["tensor_hash"] for report in reports.values()}
    if len(tensor_hashes) != 1:
        raise AssertionError("the controls must share one fixed tensor")
    rows = {"moving": [], "flat": []}
    carries_match = True
    geometry_independent_of_signal = True
    geometry_by_tick = []
    different_signal = []
    previous_odd = None
    previous_odd_tick = -1
    energy_rows = []
    peak_ab = {name: 0 for name in CASES}
    streams = [_snapshots(out / name) for name in CASES]
    for tick, states in enumerate(zip(*streams, strict=True)):
        moved, moved_ref, flat, flat_ref = states
        if tick == 0:
            # The complete seed retains b at tick -1 in a.  This supplies the
            # first energy pair without adding an uncounted previous state.
            previous_odd = moved.a.astype(object) - moved_ref.a.astype(object)
        for name, state in zip(CASES, states):
            peak_ab[name] = max(peak_ab[name], state.max_abs())
        for name, signal, reference in (("moving", moved, moved_ref),
                                        ("flat", flat, flat_ref)):
            rows[name].append(dict(tick=tick, **amplitude_readout(signal, reference)))
            carries_match &= bool(np.array_equal(signal.r, reference.r))
            geometry_independent_of_signal &= all(
                marker_displacement(signal, n) == marker_displacement(reference, n)
                for n in range(signal.N))
        different_signal.append(not np.array_equal(moved.b - moved_ref.b,
                                                  flat.b - flat_ref.b))
        geometry_by_tick.append(dict(tick=tick, **_geometry_witness(moved)))
        if tick % 2:
            current_odd = moved.b.astype(object) - moved_ref.b.astype(object)
            density = wave_energy_numerator(current_odd, previous_odd, L)
            energy_rows.append(dict(tick=tick, sampled_ticks=[previous_odd_tick, tick],
                                    **_weighted_readout(moved, density)))
            previous_odd = current_odd
            previous_odd_tick = tick
    if not carries_match:
        raise AssertionError("finite-horizon matched carries disagree")
    if not different_signal[1]:
        raise AssertionError("geometry did not change the first signal update")
    if len({row["total_weight"] for row in energy_rows}) > 1:
        raise AssertionError("reduced differential wave energy was not conserved")
    tensor = coherent_tensor()
    package = Path(__file__).resolve().parents[1]
    source_paths = ("algebra/coherent_wave.py", "geometry.py", "system/wave_checks.py")
    evidence = dict(
        schema=SCHEMA, tensor_hash=next(iter(tensor_hashes)), size=L, steps=steps,
        diagnostic_source_hashes={name: hashlib.sha256((package / name).read_bytes()).hexdigest()
                                  for name in source_paths},
        channels_per_node=48, retained_integers_per_node=144,
        prepared_signal_amplitude=3**steps,
        prepared_signal_amplitude_bits=(3**steps).bit_length(),
        no_wrap=dict(status="passed", maximum_logical_hops=steps,
                     condition="L > 2 * steps, including the flat control"),
        arithmetic_per_node_per_tick=dict(
            monomials=len(tensor.monomials),
            factor_reads=sum(m.degree for m in tensor.monomials), rule3_divmods=48),
        proxy="sum of squares of matched-run pair amplitudes; no conserved energy identification",
        angular_convention="source weight excluded from angular moments only; physical displacement / 48",
        controls=dict(same_tensor="passed", matched_carries="passed",
                      geometry_changes_signal=different_signal,
                      signal_changes_geometry=not geometry_independent_of_signal,
                      general_length_only_control="unresolved"),
        geometry_by_tick=geometry_by_tick,
        readouts=rows,
        differential_wave_energy=dict(
            definition="positive local density totaling six times the reduced wave energy",
            domain="moving matched runs, consecutive odd samples within the exact carry horizon",
            conservation=("passed" if len(energy_rows) >= 2 else "needs at least two energy samples (H >= 3)"),
            physical_interpretation="conserved reduced-wave account; no common matter or gravity metric identification",
            rows=energy_rows),
        dispersion=_dispersion_readout(),
        runs={name: dict(bundle_id=r["bundle_id"], run_id=r["run_id"],
                         path=name, tensor_hash=r["tensor_hash"],
                         maximum_integer_bits_by_step=r["maximum_integer_bits_by_step"],
                         peak_absolute_ab=peak_ab[name], checks=r["checks"])
              for name, r in reports.items()},
        physical_acceptance="unresolved",
    )
    (out / "wave-checks.json").write_bytes(canonical_bytes(evidence))
    return evidence


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--size", type=int, default=8)
    parser.add_argument("--steps", type=int, default=3)
    args = parser.parse_args(argv)
    print(json.dumps(check_wave(args.out, L=args.size, steps=args.steps), indent=2))


if __name__ == "__main__":
    main()
