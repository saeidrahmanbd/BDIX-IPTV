"""Regression tests for owner-curated IPTV display-name normalization."""
import ast
import re
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


def load_clean():
    source = (ROOT / "scripts" / "normalize_metadata.py").read_text(encoding="utf-8")
    tree = ast.parse(source)
    selected = []
    for node in tree.body:
        if isinstance(node, ast.Assign) and any(
            isinstance(target, ast.Name) and target.id == "PRESERVE_HD_SUFFIX_NAMES"
            for target in node.targets
        ):
            selected.append(node)
        elif isinstance(node, ast.FunctionDef) and node.name == "clean":
            selected.append(node)
    module = ast.Module(body=selected, type_ignores=[])
    namespace = {"re": re}
    exec(compile(module, "normalize_metadata.py", "exec"), namespace)
    return namespace["clean"]


class NormalizeMetadataSuffixTests(unittest.TestCase):
    def test_sony_max_sd_and_hd_remain_distinct(self):
        clean = load_clean()
        self.assertEqual(clean("Sony Max SD"), "Sony Max SD")
        self.assertEqual(clean("Sony Max HD"), "Sony Max HD")
        self.assertEqual(clean("Zee Bangla HD"), "Zee Bangla HD")
        self.assertEqual(clean("BTV HD"), "BTV HD")
        self.assertEqual(clean("Star Gold HD"), "Star Gold HD")

    def test_generic_resolution_suffixes_are_still_removed(self):
        clean = load_clean()
        self.assertEqual(clean("Example Channel 720p"), "Example Channel")
        self.assertEqual(clean("Example Channel SD"), "Example Channel")


if __name__ == "__main__":
    unittest.main()
