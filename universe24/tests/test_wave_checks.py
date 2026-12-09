"""Complete bundle/runtime integration for the coherent-wave audit."""
from pathlib import Path
import tempfile
import unittest

from universe24.system.bundle import read_json
from universe24.system.wave_checks import CASES, check_wave, wave_bundle


class WaveChecksTests(unittest.TestCase):
    def test_sealed_controls_replay_the_complete_engine(self):
        with tempfile.TemporaryDirectory() as tmp:
            output = Path(tmp) / "wave"
            report = check_wave(output, L=4, steps=1)
            self.assertEqual(report, read_json(output / "wave-checks.json"))
            self.assertEqual(report["channels_per_node"], 48)
            self.assertEqual(report["retained_integers_per_node"], 144)
            self.assertEqual(report["prepared_signal_amplitude"], 3)
            self.assertEqual(report["controls"]["geometry_changes_signal"], [False, True])
            self.assertFalse(report["controls"]["signal_changes_geometry"])
            self.assertEqual(report["readouts"]["moving"][1]["support_nodes"], 1)
            self.assertEqual(report["readouts"]["flat"][1]["support_nodes"], 7)
            self.assertEqual(report["readouts"]["flat"][1]["fourth_cubic_harmonic"], "2/5")
            energy = report["differential_wave_energy"]
            self.assertNotEqual(energy["conservation"], "passed")
            self.assertEqual(energy["rows"][0]["sampled_ticks"], [-1, 1])
            self.assertEqual(energy["rows"][0]["total_weight"], 1152 * 3**2)
            self.assertEqual(report["physical_acceptance"], "unresolved")
            for name in CASES:
                run = report["runs"][name]
                self.assertEqual(run["tensor_hash"], report["tensor_hash"])
                self.assertTrue(all(v == "passed" for v in run["checks"].values()))
                self.assertEqual(len(run["maximum_integer_bits_by_step"]), 2)
            with self.assertRaisesRegex(ValueError, "new or empty"):
                check_wave(output, L=4, steps=1)

    def test_rejects_wrapping_and_inexact_preparation_before_writing(self):
        for L, steps in ((4, 2), (6, 3), (5, 1), (4, True), (4, 0), (4.0, 1)):
            with self.subTest(L=L, steps=steps):
                with tempfile.TemporaryDirectory() as tmp:
                    output = Path(tmp) / "invalid"
                    with self.assertRaises(ValueError):
                        check_wave(output, L=L, steps=steps)
                    self.assertFalse(output.exists())
        with self.assertRaises(ValueError):
            wave_bundle(4, 1, moving=1, signal=True)


if __name__ == "__main__":
    unittest.main()
