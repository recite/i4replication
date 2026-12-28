import io
import unittest
from contextlib import redirect_stdout
from pathlib import Path

from compare_scores import has_abstract, main


class ScoreTests(unittest.TestCase):
    def test_missing_text(self):
        for text in (
            None,
            float("nan"),
            " ",
            "No abstract is available for this item.",
            "Abstract not found",
        ):
            self.assertFalse(has_abstract(text))

    def test_published_pairs(self):
        output = io.StringIO()
        with redirect_stdout(output):
            main()
        rows = output.getvalue().splitlines()[1:]
        self.assertEqual(
            rows,
            [
                "Reproduction 128 95.70 88.59 13.52",
                "Robustness 127 68.35 75.63 30.35",
                "Materials 130 94.23 95.42 7.65",
            ],
        )
        for row in rows:
            self.assertIn(
                "| " + " | ".join(row.split()) + " |",
                Path("README.md").read_text(),
            )
