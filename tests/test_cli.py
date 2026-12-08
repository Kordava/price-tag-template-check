"""Verify price-tag-template-check through the installed command."""
import json
import subprocess
import tempfile
import unittest
from pathlib import Path


class CommandTests(unittest.TestCase):
    """Compare command results with independently specified cases."""

    def test_examples(self):
        """Check valid outputs and diagnostic failures through JSON and process status."""
        cases = [('label',
          {'template': '${item} · ${price} / ${unit}',
           'fields': {'item': 'Tea', 'price': '4.50', 'unit': 'box'}},
          {'text': 'Tea · 4.50 / box'},
          None),
         ('missing',
          {'template': '${item} · ${price} / ${unit}', 'fields': {'item': 'Tea'}},
          None,
          'missing fields: price, unit'),
         ('syntax', {'template': '${item', 'fields': {}}, None, 'invalid placeholder')]
        with tempfile.TemporaryDirectory() as work:
            scenario = Path(work) / "scenario.json"
            for name, payload, expected, diagnostic in cases:
                with self.subTest(case=name):
                    scenario.write_text(json.dumps(payload), encoding="utf-8")
                    result = subprocess.run(["price-tag-template-check", scenario], capture_output=True,
                                            text=True, timeout=8)
                    if diagnostic is None:
                        self.assertEqual(result.returncode, 0, result.stderr)
                        self.assertEqual(json.loads(result.stdout), expected)
                    else:
                        self.assertEqual(result.returncode, 2)
                        self.assertEqual(result.stdout, "")
                        self.assertIn(diagnostic, result.stderr)
