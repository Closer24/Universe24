"""Exact integer evidence for the benefits and limits of A5 symmetry."""
import json
import unittest

from universe24.algebra.finite_group_audit import finite_group_audit


class FiniteGroupAuditTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.report = finite_group_audit()

    def test_a5_is_simple_but_current_group_has_a_proper_centre(self):
        a5, current = self.report["a5"], self.report["current_ports"]
        self.assertEqual(a5["order"], 60)
        self.assertEqual(a5["conjugacy_class_sizes"], (1, 12, 12, 15, 20))
        self.assertEqual(a5["possible_normal_subgroup_orders"], (1, 60))
        self.assertTrue(a5["simple"])
        self.assertTrue(a5["nonabelian"])
        self.assertEqual(a5["element_order_counts"], {1: 1, 2: 15, 3: 20, 5: 24})
        self.assertEqual(current["current_group_order"], 48)
        self.assertEqual(current["current_rotation_order"], 24)
        self.assertEqual(current["current_centre_order"], 2)
        self.assertFalse(current["current_group_simple"])

    def test_six_abstract_labels_do_not_supply_six_opposite_paired_ports(self):
        a5, ports = self.report["a5"], self.report["current_ports"]
        self.assertEqual(a5["six_point_action_order"], 60)
        self.assertEqual(a5["opposite_pairings_checked"], 15)
        self.assertEqual(a5["invariant_opposite_pairings"], 0)
        self.assertEqual(ports["opposite_preserving_port_order"], 48)
        self.assertEqual(ports["port_element_order_counts"],
                         {1: 1, 2: 19, 3: 8, 4: 12, 6: 8})
        self.assertFalse(ports["contains_order_five_port_permutation"])
        self.assertFalse(ports["faithful_a5_port_action_possible"])

    def test_48_labels_can_carry_a5_without_being_the_required_regular_action(self):
        a5, current = self.report["a5"], self.report["current_ports"]
        self.assertEqual(a5["faithful_48_point_action_order"], 60)
        self.assertEqual(a5["48_point_action_orbit_sizes"], (12, 12, 12, 12))
        self.assertFalse(a5["transitive_48_point_action_possible"])
        self.assertEqual(a5["regular_action_slots"], 60)
        self.assertEqual(current["regular_action_centralizer_order"], 48)
        self.assertTrue(current["right_actions_commute"])
        self.assertEqual(current["centralizer_identity_images"], tuple(range(48)))
        self.assertFalse(current["faithful_commuting_a5_permutation_possible"])

    def test_complete_low_moments_and_retained_higher_anisotropy(self):
        angular = self.report["angular"]
        self.assertEqual(angular["icosahedron_directions"], 12)
        self.assertEqual(len(angular["icosahedron_moments_through_five"]), 56)
        self.assertTrue(all(row["residual"] == (0, 0)
                            for row in angular["icosahedron_moments_through_five"]))
        sixth = angular["icosahedron_degree_six_moments"]
        self.assertEqual(len(sixth), 28)
        self.assertTrue(any(row["residual"] != (0, 0) for row in sixth))
        self.assertEqual(angular["icosahedron_fourth_contrast"], (0, 0))
        self.assertEqual(angular["icosahedron_sixth_contrast"], (4, 12))
        self.assertEqual(angular["cube_directions"], 6)
        self.assertEqual(len(angular["cube_moments_through_three"]), 20)
        self.assertTrue(all(row["residual"] == (0, 0)
                            for row in angular["cube_moments_through_three"]))
        self.assertTrue(any(row["residual"] != (0, 0)
                            for row in angular["cube_degree_four_moments"]))
        self.assertEqual(angular["cube_fourth_contrast"], (2, 0))

    def test_evidence_contains_no_approximate_numbers(self):
        def check(value):
            if isinstance(value, dict):
                for key, item in value.items():
                    self.assertIn(type(key), (str, int))
                    check(item)
            elif isinstance(value, (list, tuple)):
                for item in value:
                    check(item)
            else:
                self.assertIn(type(value), (str, int, bool))
        check(self.report)
        json.dumps(self.report, sort_keys=True)


if __name__ == "__main__":
    unittest.main()
