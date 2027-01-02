import subprocess, sys, tempfile, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import allowlist_audit as audit


class AllowlistAudit(unittest.TestCase):
    def test_patch_moves_prohibited_rows_and_leaves_the_input_alone(self):
        row = '#EXTINF:-1 tvg-id="{0}.in" tvg-country="IN" tvg-chno="{2}" group-title="{1}",{0}\nhttp://h/{0}\n'
        text = ("#EXTM3U\n" + row.format("Toons", "Kids", 1) + row.format("Hits", "Indian Music", 2)
                + '#EXTINF:-1 tvg-id="x.bd" group-title="Review",x\nhttp://h/x\n')
        with tempfile.TemporaryDirectory() as tmp:
            playlist = Path(tmp) / "p.m3u"
            playlist.write_text(text)
            rows = audit.main(tmp + "/out", str(playlist))
            self.assertEqual(playlist.read_text(), text)
            self.assertEqual([(r[0], r[5], r[8]) for r in rows],
                             [("Toons", "prohibited", "Review"), ("Hits", "allowed", "Indian Music")])
            patch = (Path(tmp) / "out" / "proposed-allowlist-cleanup.patch").read_text()
            self.assertIn('+#EXTINF:-1 tvg-id="Toons.in" tvg-country="IN" group-title="Review",Toons', patch)
            self.assertNotIn("+#EXTINF:-1 tvg-id=\"Hits", patch)
