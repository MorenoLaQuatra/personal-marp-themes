"""Contract for the standalone, accessible community-talks theme."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]


def luminance(value):
    values = [int(value[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    linear = [v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4 for v in values]
    return sum(v * k for v, k in zip(linear, (0.2126, 0.7152, 0.0722)))


class CommunityTalksTheme(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.css = (ROOT / 'community-talks.css').read_text()

    def test_standalone_registration(self):
        self.assertIn('/* @theme community-talks */', self.css)
        self.assertIn('@import "default";', self.css)
        self.assertNotRegex(self.css, r'@import\s+[\"\']https?://')

    def test_existing_components_retained(self):
        for component in ('section.lead', '.cols-2', 'div.definition', 'div.important', 'table', 'footer'):
            self.assertIn(component, self.css)

    def test_sources_are_readable_and_reserved(self):
        self.assertRegex(self.css, r'\.sources\s*\{[^}]*font-size:\s*16px;')
        self.assertRegex(self.css, r'\.sources\s*\{[^}]*bottom:\s*66px;')
        self.assertRegex(self.css, r'section\s*\{[^}]*padding:\s*62px 56px 122px;')
        self.assertIn('overflow-wrap: anywhere;', self.css)

    def test_no_badges_or_one_sided_decoration(self):
        self.assertNotRegex(self.css, r'\.(badge|chip)\b')
        # Booktabs-style table rules are inherited and intentionally retained.
        self.assertNotRegex(self.css, r'border-left\s*:|border-right\s*:')
        self.assertNotRegex(self.css, r'blockquote::before\s*\{[^}]*content:\s*"\\201C"')

    def test_visual_story_layouts(self):
        for selector in ('section.story', '.story-grid', '.image-slot', '.big-line', '.project-row', '.chat-line'):
            self.assertIn(selector, self.css)
        self.assertRegex(self.css, r'\.image-slot\s*\{[^}]*height:\s*360px;')

    def test_legible_contrast(self):
        tokens = dict(re.findall(r'--([\w-]+):\s*(#[0-9a-fA-F]{6})', self.css))
        for fg, bg in [('ink', 'paper'), ('muted', 'paper'), ('blue', 'paper'),
                       ('blue', 'blue-bg'), ('ink', 'amber-bg')]:
            lum = sorted((luminance(tokens[fg]), luminance(tokens[bg])))
            ratio = (lum[1] + 0.05) / (lum[0] + 0.05)
            self.assertGreaterEqual(ratio, 4.5, (fg, bg, ratio))


if __name__ == '__main__':
    unittest.main()
