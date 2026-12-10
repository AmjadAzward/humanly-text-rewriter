import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.prompt import STRENGTH_GUIDE, TONE_GUIDE, build_user_prompt  # noqa: E402


class PromptBuilderTests(unittest.TestCase):
    def test_all_tones_and_strengths_appear_in_prompt(self):
        for tone in TONE_GUIDE:
            prompt = build_user_prompt("Sample sentence.", tone, "Medium", "")
            self.assertIn(f"Tone: {tone}.", prompt)
        for strength in STRENGTH_GUIDE:
            prompt = build_user_prompt("Sample sentence.", "Natural", strength, "")
            self.assertIn(f"Rewrite strength: {strength}.", prompt)

    def test_previous_section_and_dialect_blocks_included_when_provided(self):
        prompt = build_user_prompt(
            "Next paragraph.",
            "Professional",
            "Light",
            "Previous ending.",
            dialect="UK English",
            stance="Neutral",
        )
        self.assertIn("<previous>\nPrevious ending.\n</previous>", prompt)
        self.assertIn("English variant: UK English.", prompt)
        self.assertIn("Authorial stance: Neutral.", prompt)

    def test_voice_and_author_notes_truncate_to_limits(self):
        voice = "v" * 3500
        notes = "n" * 6500
        prompt = build_user_prompt("Text.", "Natural", "Polish", "", voice_sample=voice, author_notes=notes)
        self.assertIn("v" * 3000, prompt)
        self.assertNotIn("v" * 3001, prompt)
        self.assertIn("n" * 6000, prompt)
        self.assertNotIn("n" * 6001, prompt)


if __name__ == "__main__":
    unittest.main()
