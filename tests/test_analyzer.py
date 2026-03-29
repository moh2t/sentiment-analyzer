import unittest
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from analyzer import analyze_text, analyze_batch, get_summary


class TestAnalyzer(unittest.TestCase):
    def test_positive_text(self):
        result = analyze_text("I love this! It's amazing and wonderful.")
        self.assertEqual(result["sentiment"], "positive")
        self.assertGreater(result["polarity"], 0)

    def test_negative_text(self):
        result = analyze_text("This is terrible and awful. I hate it.")
        self.assertEqual(result["sentiment"], "negative")
        self.assertLess(result["polarity"], 0)

    def test_neutral_text(self):
        result = analyze_text("The meeting is at 3pm today.")
        self.assertEqual(result["sentiment"], "neutral")

    def test_result_keys(self):
        result = analyze_text("Hello world")
        self.assertIn("text", result)
        self.assertIn("polarity", result)
        self.assertIn("subjectivity", result)
        self.assertIn("sentiment", result)

    def test_batch_analysis(self):
        texts = ["I love it", "I hate it", "It's okay"]
        results = analyze_batch(texts)
        self.assertEqual(len(results), 3)

    def test_summary(self):
        results = analyze_batch(["Great product!", "Terrible service", "It's fine"])
        summary = get_summary(results)
        self.assertEqual(summary["total"], 3)
        self.assertIn("avg_polarity", summary)
        self.assertIn("counts", summary)


if __name__ == "__main__":
    unittest.main()
