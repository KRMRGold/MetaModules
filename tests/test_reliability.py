import unittest

from metamod.reliability import CATEGORIES, score_cluster, score_record


class ReliabilityTests(unittest.TestCase):
    def test_weights_sum_to_100_and_logic_is_separate(self):
        self.assertEqual(sum(c["weight"] for c in CATEGORIES.values()), 100)
        self.assertIn("logic", CATEGORIES)
        self.assertGreater(CATEGORIES["logic"]["weight"],
                           CATEGORIES["mapping"]["weight"])

    def test_clean_confirmed_cluster_scores_zero_severity(self):
        result = score_cluster({"id": "a", "name": "A",
                                "module_loading": "confirmed", "failures": {}})
        self.assertEqual(result["severity"], 0)
        self.assertEqual(result["reliability"], 100)

    def test_unconfirmed_loading_is_scored_never_assumed(self):
        result = score_cluster({"id": "a", "name": "A",
                                "module_loading": "unconfirmed", "failures": {}})
        self.assertEqual(result["breakdown"]["compliance_evidence"]["failures"], 1)
        self.assertGreater(result["severity"], 0)

    def test_logic_failures_cap_at_category_weight(self):
        result = score_cluster({"id": "a", "name": "A",
                                "module_loading": "confirmed",
                                "failures": {"logic": 9}})
        self.assertEqual(result["breakdown"]["logic"]["penalty"],
                         CATEGORIES["logic"]["weight"])
        self.assertEqual(result["logic_hallucinations"], 9)

    def test_record_totals_and_loading_count(self):
        report = score_record({"clusters": [
            {"id": "a", "name": "A", "module_loading": "confirmed",
             "failures": {"logic": 1}},
            {"id": "b", "name": "B", "module_loading": "unconfirmed",
             "failures": {"naming": 1}},
        ]})
        self.assertEqual(report["logic_hallucinations_total"], 1)
        self.assertEqual(report["module_loading_confirmed"], 1)
        self.assertEqual(report["module_loading_total"], 2)

    def test_invalid_inputs_raise(self):
        with self.assertRaises(ValueError):
            score_cluster({"id": "a", "name": "A", "failures": {"bogus": 1}})
        with self.assertRaises(ValueError):
            score_cluster({"id": "a", "name": "A",
                           "module_loading": "probably", "failures": {}})
        with self.assertRaises(ValueError):
            score_record({"clusters": []})


if __name__ == "__main__":
    unittest.main()
