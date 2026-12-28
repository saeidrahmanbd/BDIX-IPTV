"""Protected Adult logo references must resolve to valid local images.

Adult rows are owner-protected byte-for-byte and are excluded from the
relative-to-raw logo normalisation, so their references keep the relative form.
This test never edits them; it proves each relative reference still names an
existing PNG, so protection cannot hide a broken logo.
"""
import sys as _sys, pathlib as _pathlib  # playlist safety guard
_sys.path.insert(0, str(_pathlib.Path(__file__).resolve().parent)); import playlist_guard  # noqa: E402,F401
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def adult_relative_logos(text):
    for line in text.splitlines():
        if line.startswith("#EXTINF") and 'group-title="Adult"' in line:
            match = re.search(r'tvg-logo="(logos/[^"]*)"', line)
            if match:
                yield match.group(1)


class AdultLogoIntegrityTests(unittest.TestCase):
    def test_every_adult_relative_logo_resolves_to_a_local_png(self):
        text = (ROOT / "International-Playlist.m3u").read_text(encoding="utf-8-sig")
        missing, not_png = [], []
        for reference in sorted(set(adult_relative_logos(text))):
            path = ROOT / reference
            if not path.is_file():
                missing.append(reference)
            elif path.read_bytes()[:8] != PNG_SIGNATURE:
                not_png.append(reference)
        self.assertEqual(missing, [], "Adult logo references point at missing files")
        self.assertEqual(not_png, [], "Adult logo references are not PNG images")

    def test_adult_relative_references_are_still_present_for_the_owner_protection(self):
        # If these references disappear, the protected rows changed; the owner
        # must approve that, so the test fails rather than passing silently.
        text = (ROOT / "International-Playlist.m3u").read_text(encoding="utf-8-sig")
        self.assertGreater(sum(1 for _ in adult_relative_logos(text)), 0)

if __name__ == "__main__":
    unittest.main()
