"""Contract for a remotely usable theme without deck-specific assets."""
from pathlib import Path
import base64
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]


class LinuxDayEnnaTheme(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.css = (ROOT / 'linuxday-enna.css').read_text()

    def test_registration(self):
        self.assertTrue(self.css.startswith('/* @theme linuxday-enna */'))
        self.assertIn('@import "default";', self.css)

    def test_six_embedded_webfonts(self):
        fonts = re.findall(r'url\("data:font/woff2;base64,([A-Za-z0-9+/=]+)"\)', self.css)
        self.assertEqual(len(fonts), 6)
        for encoded in fonts:
            data = base64.b64decode(encoded, validate=True)
            self.assertTrue(data.startswith(b'wOF2'))
        self.assertIn('font-family: "Fira Sans";', self.css)
        self.assertIn('font-family: "Fira Mono";', self.css)

    def test_embedded_plexus_background(self):
        images = re.findall(r'url\("data:image/png;base64,([A-Za-z0-9+/=]+)"\)', self.css)
        self.assertEqual(len(images), 1, 'Plexus background must be embedded in the theme')
        png = base64.b64decode(images[0], validate=True)
        self.assertEqual(png[:8], b'\x89PNG\r\n\x1a\n')
        self.assertEqual(int.from_bytes(png[16:20], 'big'), 2560)
        self.assertEqual(int.from_bytes(png[20:24], 'big'), 1440)
        sections = re.findall(r'(?m)^section\s*\{([^}]+)\}', self.css)
        self.assertIn('background-image: var(--plexus-background);', sections[-1])
        self.assertIn('section.white { background-image: none; }', self.css)

    def test_no_external_runtime_assets(self):
        urls = re.findall(r'url\("([^"\)]+)"\)', self.css)
        self.assertTrue(urls)
        self.assertTrue(all(u.startswith(('data:font/woff2;base64,', 'data:image/png;base64,')) for u in urls))
        self.assertNotIn('background.png', self.css)
        self.assertNotIn('linuxenna-logo.png', self.css)
        self.assertNotIn('/Users/', self.css)
        self.assertNotRegex(self.css, r'@import\s+[\"\']https?://')

    def test_font_licenses(self):
        for name in ('OFL-FiraSans.txt', 'OFL-FiraMono.txt'):
            text = (ROOT / 'licenses/fira' / name).read_text()
            self.assertIn('SIL Open Font License, Version 1.1', text)
            holder = 'Mozilla Foundation' if name == 'OFL-FiraSans.txt' else 'Mozilla Corporation'
            self.assertIn(holder, text)

    def test_visible_header_above_body(self):
        rules = re.findall(r'(?m)^header\s*\{([^}]+)\}', self.css)
        self.assertTrue(rules)
        self.assertIn('display: block;', rules[-1])
        self.assertIn('position: absolute;', rules[-1])
        self.assertIn('top: 20px;', rules[-1])
        self.assertIn('font-size: 15px;', rules[-1])

    def test_vertical_content_centering(self):
        sections = re.findall(r'(?m)^section\s*\{([^}]+)\}', self.css)
        self.assertIn('justify-content: center;', sections[-1])
        for selector in ('.split', '.columns'):
            rules = re.findall(r'(?m)^' + re.escape(selector) + r'\s*\{([^}]+)\}', self.css)
            self.assertIn('flex: 0 1 auto;', rules[-1])

    def test_layout_contract(self):
        for item in ('.split', '.sources', '.asset-frame', '.image-slot', 'section.cover', 'section.harnesses', 'footer img'):
            self.assertIn(item, self.css)
        self.assertNotRegex(self.css, r'border-left\s*:|border-right\s*:')
        self.assertIn('background-image: none;', self.css)


if __name__ == '__main__':
    unittest.main()
