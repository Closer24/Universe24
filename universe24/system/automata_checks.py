"""Integer-only, full-Engine evidence for bounded finite-state preparations.

Three separately sealed controls use the ordinary schema-3 execution path.
Two use the built-in law; a holding control uses a different explicit tensor.
They are not presented as simultaneous laws of one universe.  Readouts run
only after the ordinary executor has replayed and reversed complete states.
Boundedness and the retained transport obstructions do not establish gravity.
"""
from __future__ import annotations

import argparse
import gzip
import hashlib
import json
from pathlib import Path

import numpy as np

from universe24.algebra.finite_gate import BUILTIN_SPEC, compile_gate, truth_table
from universe24.core import State, exact_json
from universe24.model import (
    FRAMES, G, ONSITE, TURN, coupling_tensor, edge_quartets, prepare_occupation,
)
from universe24.system.bundle import canonical_bytes, create_bundle, load_bundle
from universe24.system.decoder import default_protocol
from universe24.system.runtime import TRACE_FILE, run_bundle

SCHEMA = "universe24/automata-checks/1"
CASES = ("dense_builtin", "paired_crossing", "paired_holding")
HOLDING_SPEC = (3, 2, 1, 0)
CENTRAL = tuple(G.multiplication[g][G.central] for g in range(48))
PAIRS = tuple(g for g in range(48) if g < CENTRAL[g])


def _inverse_preparation(bits, L, spec):
    """Compute the complete previous value bank before the run is sealed.

    The finite lookup is used once for preparation.  The saved tensor is the
    only law used to advance or rewind the resulting state.
    """
    channels = [G.multiplication[g][G.inverses[ONSITE]] for g in range(48)]
    source = bits[channels]
    previous = np.empty_like(source)
    table = truth_table(spec, inverse=True)
    for quartet in edge_quartets(L):
        word = sum(int(source[g, node]) << slot
                   for slot, (g, node) in enumerate(quartet))
        for (g, node), bit in zip(quartet, table[word]):
            previous[g, node] = bit
    return previous


def _bundle(name):
    """Supply all 48 channels and all three banks, without runtime injection."""
    if name == "dense_builtin":
        L = 3
        bits = np.array([[int((67 * g + 29 * n + 11 * g * n) % 17 < 8)
                          for n in range(L**3)] for g in range(48)], dtype=int)
        carry = np.array([[1 + (3 * g + n) % 5 for n in range(L**3)]
                          for g in range(48)], dtype=int)
        seed = prepare_occupation(L=L, occupation=bits, carry=carry)
        spec = BUILTIN_SPEC
        tensor = coupling_tensor()
        preparation = "deterministic spatial Boolean occupation; mixed positive carries"
    else:
        L = 7
        bits = np.zeros((48, L**3), dtype=int)
        bits[:, (L**3) // 2] = 1
        carry = np.full(bits.shape, 5, dtype=int)
        if name == "paired_crossing":
            spec = BUILTIN_SPEC
            tensor = coupling_tensor()
            seed = prepare_occupation(L=L, occupation=bits, carry=carry)
        elif name == "paired_holding":
            spec = HOLDING_SPEC
            tensor = compile_gate(spec)
            seed = State(L, _inverse_preparation(bits, L, spec) + 1, bits + 1, carry)
        else:
            raise ValueError("unknown finite automata control")
        preparation = "48 occupied channels at the central node; all other occupations zero"
    return create_bundle(
        tensor, seed,
        channels=[dict(index=i, name=g.name, label=g.label,
                       owner="finite-automata-control",
                       purpose="one counted Boolean directional occupation slot")
                  for i, g in enumerate(tensor.gears)],
        protocol=default_protocol(),
        model=dict(id="finite-automata-control/" + name, version="1", role="research",
                   domain="prepared inverse-history Boolean sector; not arbitrary integer states",
                   preparation=dict(description=preparation, gate_specification=list(spec),
                                    inverse_history="computed before sealing with this tensor's finite inverse"),
                   physics_acceptance="blocked"),
    )


def _snapshots(path):
    """Passive reader of records already verified by the ordinary executor."""
    yield load_bundle(path / "bundle").seed
    with gzip.open(path / TRACE_FILE, "rt", encoding="utf-8") as stream:
        for line in stream:
            yield State.from_dict(exact_json.loads(line)["after"])


def _free_point_values(L, tick):
    """Exact independent ray control, never supplied to Engine evolution."""
    values = np.ones((48, L**3), dtype=int)
    for root in range(48):
        xyz = [L // 2] * 3
        label = root
        for _ in range(tick):
            xyz = [(x + d) % L for x, d in zip(xyz, FRAMES[label])]
            label = G.multiplication[label][TURN]
        node = (xyz[0] * L + xyz[1]) * L + xyz[2]
        values[label, node] += 1
    return values


def _readout(state, *, point_source):
    """Count raw state and occupation; every numerical result is an integer."""
    raw = {bank: [int(v) for v in getattr(state, bank).flat]
           for bank in ("a", "b", "r")}
    if any(v not in (1, 2) for bank in ("a", "b") for v in raw[bank]):
        raise ArithmeticError("the prepared Boolean sector was not preserved")
    if any(not 1 <= v <= 5 for v in raw["r"]):
        raise ArithmeticError("positive preparation carries escaped their domain")
    counts = [sum(int(state.b[g, node]) - 1 for g in range(48))
              for node in range(state.N)]
    peak = {bank: max(abs(v) for v in values) for bank, values in raw.items()}
    result = dict(
        total_occupation=sum(counts),
        support_nodes=sum(int(count > 0) for count in counts),
        central_pair_mismatches=sum(int(state.b[g, n] != state.b[CENTRAL[g], n])
                                    for g in PAIRS for n in range(state.N)),
        peak_absolute_by_bank=peak,
        peak_absolute_all_banks=max(peak.values()),
        magnitude_bits_by_bank={bank: value.bit_length() for bank, value in peak.items()},
    )
    if point_source:
        source = (state.L // 2,) * 3
        histogram = {}
        radius2_total = 0
        max_radius2 = 0
        for node, count in enumerate(counts):
            if not count:
                continue
            xyz = state.lattice.coords(node)
            radius2 = sum((x - origin)**2 for x, origin in zip(xyz, source))
            histogram[radius2] = histogram.get(radius2, 0) + count
            radius2_total += count * radius2
            max_radius2 = max(max_radius2, radius2)
        result.update(
            occupation_at_source=counts[(state.L**3) // 2],
            occupied_radius_squared_maximum=max_radius2,
            occupation_weighted_radius_squared_total=radius2_total,
            radius_squared_histogram=[dict(radius_squared=r, occupation=histogram[r])
                                      for r in sorted(histogram)],
        )
    return result


def check_automata(out, *, steps=32):
    """Run the dense control for steps ticks and point controls for up to three.

    The finite proof applies for all ticks in the prepared sector.  These
    finite runs separately check that the complete implementation realizes
    that sector and preserve the unfavorable held and freely crossing fronts.
    """
    if type(steps) is not int or steps < 1:
        raise ValueError("steps must be a positive exact integer")
    out = Path(out)
    if out.exists() and (not out.is_dir() or any(out.iterdir())):
        raise ValueError("automata-check output must be a new or empty directory")
    out.mkdir(parents=True, exist_ok=True)
    runs = {}
    measurements = {}
    for name in CASES:
        horizon = steps if name == "dense_builtin" else min(steps, 3)
        bundle = _bundle(name)
        # All snapshots below come from this sole state-changing execution
        # path, including sealed reload, forward replay, inverse and rewind.
        report = run_bundle(bundle, out / name, horizon)
        rows = []
        seed = bundle.seed
        previous = seed
        initial_occupation = None
        peaks = dict(a=0, b=0, r=0)
        for tick, state in enumerate(_snapshots(out / name)):
            row = _readout(state, point_source=name != "dense_builtin")
            row["tick"] = tick
            row["changed_b_entries"] = int(np.count_nonzero(state.b != previous.b))
            if initial_occupation is None:
                initial_occupation = row["total_occupation"]
            if row["total_occupation"] != initial_occupation:
                raise ArithmeticError("complete occupation account changed")
            if not np.array_equal(state.r, seed.r):
                raise ArithmeticError("prepared carry history changed")
            if name != "dense_builtin":
                if row["central_pair_mismatches"]:
                    raise ArithmeticError("central-paired preparation left its invariant sector")
                row["free_ray_mismatches"] = int(np.count_nonzero(
                    state.b != _free_point_values(state.L, tick)))
                if name == "paired_crossing" and row["free_ray_mismatches"]:
                    raise ArithmeticError("crossing control no longer matches its free rays")
                if name == "paired_holding" and not np.array_equal(state.b, seed.b):
                    raise ArithmeticError("holding point source unexpectedly spreads")
            for bank in peaks:
                peaks[bank] = max(peaks[bank], row["peak_absolute_by_bank"][bank])
            rows.append(row)
            previous = state
        measurements[name] = rows
        runs[name] = dict(
            path=name, size=seed.L, steps=horizon,
            bundle_id=report["bundle_id"], run_id=report["run_id"],
            tensor_hash=report["tensor_hash"],
            maximum_integer_bits_by_step=report["maximum_integer_bits_by_step"],
            peak_absolute_by_bank=peaks,
            peak_absolute_all_banks=max(peaks.values()),
            checks=report["checks"],
            counted_sector_checks=dict(prepared_boolean_domain="passed",
                                       total_occupation="passed", complete_carries="passed"),
        )
    if runs["dense_builtin"]["tensor_hash"] != runs["paired_crossing"]["tensor_hash"]:
        raise ArithmeticError("the two built-in controls must share their tensor")
    if runs["paired_holding"]["tensor_hash"] == runs["paired_crossing"]["tensor_hash"]:
        raise ArithmeticError("the held comparison must be a separately declared law")
    package = Path(__file__).resolve().parents[1]
    source_paths = ("algebra/finite_gate.py", "model.py", "system/automata_checks.py")
    evidence = dict(
        schema=SCHEMA,
        channels_per_node=48, retained_integers_per_node=144,
        diagnostic_source_hashes={name: hashlib.sha256((package / name).read_bytes()).hexdigest()
                                  for name in source_paths},
        numerical_readouts="exact integers only; no fractional or floating readout",
        comparison="three sealed controls, two distinct fixed tensors; not a combined universe",
        proof_domain="inverse-history preparation with Boolean occupations and carries in 1..5",
        point_source_window=dict(size=7, steps=min(steps, 3), maximum_hops=min(steps, 3),
                                 no_wrap="passed"),
        runs=runs, readouts=measurements,
        physical_acceptance="blocked",
        limitations=["bounded finite-state dynamics does not establish Einstein geometry",
                     "the crossing paired signal follows the retained free lattice rays",
                     "the held paired signal remains at its source and is not an isotropic wave"],
    )
    (out / "automata-checks.json").write_bytes(canonical_bytes(evidence))
    return evidence


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--steps", type=int, default=32)
    args = parser.parse_args(argv)
    print(json.dumps(check_automata(args.out, steps=args.steps), indent=2))


if __name__ == "__main__":
    main()
