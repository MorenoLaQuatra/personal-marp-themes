"""Run with python3 -m unittest discover -s tests -v.

Dependency-free CSS contract checks. Also render unikore-courses-demo.md
with MARP to inspect wrapping and Markdown emphasis in a real browser.
"""
from pathlib import Path
import re
import unittest


CSS = (Path(__file__).resolve().parents[1] / "unikore-courses.css").read_text()


def declarations(selector):
    for selectors, body in re.findall(r"([^{}]+)\{([^{}]*)\}", CSS):
        selectors = re.sub(r"/\*.*?\*/", "", selectors, flags=re.S)
        # Drop at-rules/statements that precede the first rule block.
        selectors = selectors.rsplit(";", 1)[-1]
        if selector in [item.strip() for item in selectors.split(",")]:
            return dict(re.findall(r"([\w-]+)\s*:\s*([^;]+);", body))
    return {}


class HighlightTests(unittest.TestCase):
    def test_default_highlight_is_inline_yellow_and_printable(self):
        rules = declarations(".highlight")
        self.assertEqual(rules.get("background-color"), "#FFED29")
        self.assertEqual(rules.get("color"), "#1e293b")
        self.assertEqual(rules.get("display"), "inline")
        self.assertEqual(rules.get("box-decoration-break"), "clone")
        self.assertEqual(rules.get("-webkit-box-decoration-break"), "clone")
        self.assertEqual(rules.get("print-color-adjust"), "exact")
        self.assertEqual(rules.get("-webkit-print-color-adjust"), "exact")

    def test_every_variant_only_overrides_the_background(self):
        for variant in ("yellow", "green", "blue", "pink", "orange", "gray"):
            rules = declarations(".highlight-%s" % variant)
            self.assertEqual(
                list(rules), ["background-color"], "variant %s" % variant
            )
            self.assertRegex(rules["background-color"], r"^#[0-9A-Fa-f]{6}$")

    def test_variants_are_distinct_colors(self):
        colors = [
            declarations(".highlight-%s" % variant)["background-color"].upper()
            for variant in ("yellow", "green", "blue", "pink", "orange", "gray")
        ]
        self.assertEqual(len(set(colors)), len(colors))

    def test_theme_registration_is_intact(self):
        self.assertTrue(CSS.startswith("/* @theme unikore-courses */"))
        self.assertIn('@import "default";', CSS)

    def test_existing_component_classes_are_untouched(self):
        self.assertEqual(declarations(".definition").get("background"), "#f0fdfa")
        self.assertEqual(declarations(".example").get("background"), "#f0fdf4")
        self.assertEqual(declarations(".important").get("background"), "#fef2f2")
        self.assertEqual(declarations(".note").get("background"), "#fdf4ff")
        self.assertEqual(declarations("section").get("font-size"), "24px")

    def test_demo_deck_exercises_every_variant(self):
        demo = (Path(__file__).resolve().parents[1] / "unikore-courses-demo.md").read_text()
        self.assertIn('class="highlight"', demo)
        for variant in ("green", "blue", "pink", "orange", "gray"):
            self.assertIn("highlight-%s" % variant, demo)


if __name__ == "__main__":
    unittest.main()
