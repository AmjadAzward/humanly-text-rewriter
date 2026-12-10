import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.review import quality_metrics, review_text  # noqa: E402


class ReviewEdgeCaseTests(unittest.TestCase):
    def test_empty_and_whitespace_inputs_return_empty_results(self):
        self.assertEqual(review_text(""), [])
        self.assertEqual(review_text("   \n\t "), [])
        self.assertEqual(review_text(None), [])
        self.assertEqual(
            quality_metrics("   "),
            {
                "word_count": 0,
                "sentence_count": 0,
                "avg_sentence_length": 0,
                "readability_grade": 0,
                "burstiness": 0,
                "cliche_count": 0,
            },
        )

    def test_quality_metrics_reports_avg_sentence_length(self):
        metrics = quality_metrics("One two three four. Five six.")
        self.assertEqual(metrics["word_count"], 6)
        self.assertEqual(metrics["sentence_count"], 2)
        self.assertEqual(metrics["avg_sentence_length"], 3.0)

    def test_review_flags_repeated_openers_and_monotone_rhythm(self):
        text = " ".join(f"We ship item {i} every single week." for i in range(6))
        phrases = [item["phrase"] for item in review_text(text)]
        self.assertIn("We ship ...", phrases)
        self.assertIn("Sentence rhythm", phrases)


if __name__ == "__main__":
    unittest.main()
