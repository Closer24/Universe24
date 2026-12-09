"""Full sealed execution and integer evidence for finite automata controls."""
import contextlib
import io
from pathlib import Path
import tempfile
import unittest

from universe24.runtime import main
from universe24.system.automata_checks import CASES, check_automata
from universe24.system.bundle import read_json


class AutomataChecksTests(unittest.TestCase):
    def test_complete_integer_controls_replay_and_keep_the_physics_gate(self):
        with tempfile.TemporaryDirectory() as tmp:
            output = Path(tmp) / "automata"
            report = check_automata(output, steps=2)
            self.assertEqual(report, read_json(output / "automata-checks.json"))
            self.assertEqual(report["channels_per_node"], 48)
            self.assertEqual(report["retained_integers_per_node"], 144)
            self.assertEqual(report["physical_acceptance"], "blocked")
            for name in CASES:
                run = report["runs"][name]
                self.assertEqual(run["steps"], 2)
                self.assertEqual(run["maximum_integer_bits_by_step"], [3, 3, 3])
                self.assertEqual(run["peak_absolute_by_bank"], dict(a=2, b=2, r=5))
                self.assertEqual(run["peak_absolute_all_banks"], 5)
                self.assertTrue(all(v == "passed" for v in run["checks"].values()))
                self.assertTrue(all(v == "passed" for v in run["counted_sector_checks"].values()))
                rows = report["readouts"][name]
                self.assertEqual(len({row["total_occupation"] for row in rows}), 1)
            crossing = report["readouts"]["paired_crossing"]
            held = report["readouts"]["paired_holding"]
            self.assertEqual([row["total_occupation"] for row in crossing], [48, 48, 48])
            self.assertEqual([row["support_nodes"] for row in crossing], [1, 6, 12])
            self.assertEqual([row["occupation_at_source"] for row in crossing], [48, 0, 0])
            self.assertEqual([row["free_ray_mismatches"] for row in crossing], [0, 0, 0])
            self.assertEqual([row["support_nodes"] for row in held], [1, 1, 1])
            self.assertEqual([row["occupation_at_source"] for row in held], [48, 48, 48])
            self.assertEqual([row["changed_b_entries"] for row in held], [0, 0, 0])
            self.assertGreater(held[1]["free_ray_mismatches"], 0)
            self.assertTrue(all(row["central_pair_mismatches"] == 0
                                for rows in (crossing, held) for row in rows))
            # This is a scientific claim gate, independent of replay success.
            with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
                with self.assertRaises(SystemExit) as error:
                    main(["verify", "--run", str(output / "dense_builtin"), "--require-physics"])
            self.assertEqual(error.exception.code, 1)
            with self.assertRaisesRegex(ValueError, "new or empty"):
                check_automata(output, steps=2)

    def test_rejects_invalid_horizons_before_writing(self):
        for steps in (0, -1, True, "2", None):
            with self.subTest(steps=steps), tempfile.TemporaryDirectory() as tmp:
                output = Path(tmp) / "invalid"
                with self.assertRaises(ValueError):
                    check_automata(output, steps=steps)
                self.assertFalse(output.exists())


if __name__ == "__main__":
    unittest.main()
