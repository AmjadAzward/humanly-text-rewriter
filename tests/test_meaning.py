import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.meaning import _present, _stem, _terms, check_meaning  # noqa: E402


class MeaningHelperTests(unittest.TestCase):
    def test_stem_strips_common_suffixes_only_on_longer_words(self):
        self.assertEqual(_stem("running"), "runn")
        self.assertEqual(_stem("tested"), "test")
        self.assertEqual(_stem("cats"), "cats")

    def test_terms_keeps_numbers_and_ignores_stop_words(self):
        terms = _terms("In 2025, the teams shipped 12.5 updates because they worked.")
        self.assertIn("2025", terms)
        self.assertIn("12.5", terms)
        self.assertNotIn("because", terms)
        self.assertNotIn("they", terms)

    def test_present_requires_exact_match_for_numbers(self):
        self.assertTrue(_present("2025", {"2025", "report"}))
        self.assertFalse(_present("2025", {"2024", "report"}))

    def test_check_meaning_ignores_short_sentences_and_tracks_missing_terms(self):
        original = "Short note. Budgets dropped 15% across regional clinics during winter."
        rewritten = "Clinics operated during summer."
        flagged = check_meaning(original, rewritten)
        self.assertEqual(len(flagged), 1)
        self.assertLess(flagged[0]["coverage"], 50)
        self.assertIn("15", flagged[0]["missing"])


if __name__ == "__main__":
    unittest.main()
