import unittest

from ai_comparator.engine import ComparisonInputError, compare_responses


class ComparatorTests(unittest.TestCase):
    def test_detects_opposing_stances_on_same_topic(self):
        result = compare_responses([
            {"model": "A", "claims": [{"topic": "Python", "stance": "supports", "evidence": "Docs"}]},
            {"model": "B", "claims": [{"topic": "python", "stance": "opposes", "evidence": "Test"}]},
        ])
        self.assertEqual(result["summary"]["direct_disagreements"], 1)
        self.assertEqual(result["comparisons"][0]["status"], "direct_disagreement")

    def test_marks_same_stance_as_aligned(self):
        result = compare_responses([
            {"model": "A", "claims": [{"topic": "Offline mode", "stance": "supports"}]},
            {"model": "B", "claims": [{"topic": "Offline mode", "stance": "supports"}]},
        ])
        self.assertEqual(result["comparisons"][0]["status"], "aligned")
        self.assertFalse(result["comparisons"][0]["evidence_complete"])

    def test_uncertainty_is_not_called_direct_disagreement(self):
        result = compare_responses([
            {"model": "A", "claims": [{"topic": "Claim", "stance": "supports"}]},
            {"model": "B", "claims": [{"topic": "Claim", "stance": "uncertain"}]},
        ])
        self.assertEqual(result["comparisons"][0]["status"], "stance_difference")
        self.assertEqual(result["summary"]["direct_disagreements"], 0)

    def test_rejects_duplicate_model_names(self):
        with self.assertRaises(ComparisonInputError):
            compare_responses([
                {"model": "A", "claims": []},
                {"model": "A", "claims": []},
            ])

    def test_requires_two_responses(self):
        with self.assertRaises(ComparisonInputError):
            compare_responses([{"model": "A", "claims": []}])

    def test_rejects_unknown_stance(self):
        with self.assertRaises(ComparisonInputError):
            compare_responses([
                {"model": "A", "claims": [{"topic": "x", "stance": "maybe"}]},
                {"model": "B", "claims": []},
            ])


if __name__ == "__main__":
    unittest.main()
