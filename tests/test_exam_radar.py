import subprocess
import sys
import unittest
from pathlib import Path


SCRIPT = (Path(__file__).resolve().parents[1] / "skills" / "english-cognitive-syntax"
          / "scripts" / "extract_exam_sentences.py")


def scan(text, *options):
    return subprocess.check_output(
        [sys.executable, str(SCRIPT), "--text", text, *options], text=True
    )


class ExamRadarTests(unittest.TestCase):
    def test_short_structural_candidate_survives_top_limit(self):
        long_a = "After lunch the students took a walk through the village with a guide from the local history museum."
        long_b = "When we reached the village at the end of the day we found our friends waiting by the river."
        for short in ("The horse raced past the barn fell.", "Rarely did she complain.",
                      "The samples collected by the team were damaged."):
            with self.subTest(short=short):
                output = scan(" ".join((long_a, short, long_b)), "--top", "2")
                self.assertIn(short, output)
                self.assertEqual(int(long_a in output) + int(long_b in output), 1)

    def test_ing_nouns_match_neutral_controls(self):
        nouns = "The building and the ceiling both need repairs before winter."
        control = nouns.replace("building", "house").replace("ceiling", "roof")
        self.assertIn(nouns, scan(nouns))
        self.assertEqual(scan(nouns).replace(nouns, control), scan(control))

    def test_all_and_raw_preserve_source_order(self):
        sentences = ["I think she knows.", "The horse raced past the barn fell."]
        source = " ".join(sentences)
        output = scan(source, "--mode", "all", "--min-words", "1")
        self.assertLess(output.index(sentences[0]), output.index(sentences[1]))
        self.assertEqual(scan(source, "--mode", "raw").rstrip(), source)

    def test_leading_question_number_and_chinese_prompt_stripped(self):
        mixed = (
            "21. 根据短文内容选择最佳答案。 "
            "The officers themselves also dropped off cards to local residents containing similar information."
        )
        output = scan(mixed, "--top", "1")
        self.assertIn("The officers themselves also dropped off cards", output)
        self.assertNotIn("21.", output)
        self.assertNotIn("根据短文内容", output)


if __name__ == "__main__":
    unittest.main()
