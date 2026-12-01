import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import MagicMock, patch
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from automation.engines.iptv.discovery import build_discovery_batch, fetch_source_feed

BASE='#EXTM3U\n#EXTINF:-1 tvg-id="existing.in" tvg-name="Existing" group-title="Movies",Existing\nhttps://existing.example/live.m3u8\n'
BD_FEED='#EXTM3U\n#EXTINF:-1 tvg-id="newbd.bd" tvg-name="New BD" tvg-country="IN" group-title="Sports",New BD\nhttps://newbd.example/live.m3u8\n'
IN_FEED='#EXTM3U\n#EXTINF:-1 tvg-id="music.in" tvg-name="India Music" group-title="Music",India Music\nhttps://music.example/live.m3u8\n#EXTINF:-1 tvg-id="movie.in" tvg-name="India Movie" group-title="Movies",India Movie\nhttps://movie.example/live.m3u8\n#EXTINF:-1 tvg-id="entertainment.in" tvg-name="India Entertainment" group-title="Entertainment",India Entertainment\nhttps://entertainment.example/live.m3u8\n#EXTINF:-1 tvg-id="cricket.in" tvg-name="Cricket Sports" group-title="Sports",Cricket Sports\nhttps://cricket.example/live.m3u8\n#EXTINF:-1 tvg-id="news.in" tvg-name="India News" group-title="News",India News\nhttps://news.example/live.m3u8\n'

class IptvDiscoveryAdapterTests(unittest.TestCase):
    def test_unknown_or_conflicting_country_and_missing_logo_do_not_block_discovery(self):
        with tempfile.TemporaryDirectory() as temp:
            result=build_discovery_batch(BASE,{"Bangladesh":BD_FEED},temp)
        self.assertEqual(len(result.candidates),1)
        self.assertIn('group-title="New Channels"',result.candidates[0].extinf)
        self.assertNotIn("tvg-logo=",result.candidates[0].extinf)
        self.assertTrue(any("country conflicts" in warning for warning in result.warnings))
        self.assertTrue(any("no authentic local logo" in warning for warning in result.warnings))

    def test_indian_movie_music_and_entertainment_are_allowed_but_sports_and_news_are_rejected(self):
        with tempfile.TemporaryDirectory() as temp:
            result=build_discovery_batch(BASE,{"India":IN_FEED},temp)
        names = [candidate.extinf.split(",",1)[-1] for candidate in result.candidates]
        self.assertEqual(set(names), {"India Music", "India Movie", "India Entertainment"})
        reasons = dict(result.rejected_reasons)
        self.assertGreater(sum(count for reason,count in reasons.items() if "sports" in reason or "genre" in reason), 0)
        self.assertGreater(sum(count for reason,count in reasons.items() if "news" in reason), 0)

    def test_pakistan_feed_accepts_only_movie_music_and_entertainment(self):
        feed='#EXTM3U\\n#EXTINF:-1 tvg-id="music.pk" tvg-name="Pakistan Music" group-title="Music",Pakistan Music\\nhttps://music.pk.example/live.m3u8\\n#EXTINF:-1 tvg-id="movie.pk" tvg-name="Pakistan Movie" group-title="Movies",Pakistan Movie\\nhttps://movie.pk.example/live.m3u8\\n#EXTINF:-1 tvg-id="entertainment.pk" tvg-name="Pakistan Entertainment" group-title="Entertainment",Pakistan Entertainment\\nhttps://ent.pk.example/live.m3u8\\n#EXTINF:-1 tvg-id="news.pk" tvg-name="Pakistan News" group-title="News",Pakistan News\\nhttps://news.pk.example/live.m3u8\\n'
        with tempfile.TemporaryDirectory() as temp:
            result=build_discovery_batch(BASE,{"Pakistan":feed},temp)
        names={candidate.extinf.split(",",1)[-1] for candidate in result.candidates}
        self.assertEqual(names,{"Pakistan Music","Pakistan Movie","Pakistan Entertainment"})
        self.assertTrue(any("news" in reason or "genre" in reason for reason,count in result.rejected_reasons))

    def test_duplicate_channel_identity_becomes_new_backup(self):
        feed='#EXTM3U\n#EXTINF:-1 tvg-id="existing.in" tvg-name="Existing" group-title="Movies",Existing\nhttps://backup.example/live.m3u8\n'
        with tempfile.TemporaryDirectory() as temp:
            result=build_discovery_batch(BASE,{"India":feed},temp)
        self.assertEqual(len(result.candidates),1)
        self.assertTrue(result.candidates[0].backup)
        self.assertIn('group-title="New Backups"',result.candidates[0].extinf)

    def test_logo_path_must_be_a_real_asset_inside_logos_directory(self):
        with tempfile.TemporaryDirectory() as temp:
            root=Path(temp)
            (root/"logos").mkdir()
            (root/"elsewhere").mkdir()
            (root/"elsewhere"/"inside-repo.png").write_bytes(b"not a logo")
            (root/"logos"/"valid.png").write_bytes(b"valid")
            (root/"logos"/"linked.png").symlink_to(root/"elsewhere"/"inside-repo.png")
            feed='#EXTM3U\n'
            feed += '#EXTINF:-1 tvg-id="valid.in" tvg-name="Valid" group-title="Movies" tvg-logo="logos/valid.png",Valid\nhttps://valid.example/live.m3u8\n'
            feed += '#EXTINF:-1 tvg-id="linked.in" tvg-name="Linked" group-title="Movies" tvg-logo="logos/linked.png",Linked\nhttps://linked.example/live.m3u8\n'
            feed += '#EXTINF:-1 tvg-id="traversal.in" tvg-name="Traversal" group-title="Movies" tvg-logo="logos/../elsewhere/inside-repo.png",Traversal\nhttps://traversal.example/live.m3u8\n'
            result=build_discovery_batch(BASE,{"India":feed},root)
        rows={item.extinf.split(",",1)[-1]:item.extinf for item in result.candidates}
        self.assertIn("Valid",rows)
        self.assertIn("Linked",rows)
        self.assertIn("Traversal",rows)
        self.assertIn('tvg-logo="logos/valid.png"',rows["Valid"])
        self.assertNotIn("tvg-logo=",rows["Linked"])
        self.assertNotIn("tvg-logo=",rows["Traversal"])

    def test_external_logo_is_never_retained(self):
        feed='#EXTM3U\n#EXTINF:-1 tvg-id="new.in" tvg-name="New" group-title="Movies" tvg-logo="https://cdn.example/logo.png",New\nhttps://new.example/live.m3u8\n'
        with tempfile.TemporaryDirectory() as temp:
            result=build_discovery_batch(BASE,{"India":feed},temp)
        self.assertEqual(len(result.candidates),1)
        self.assertNotIn("https://cdn.example/logo.png",result.candidates[0].extinf)

    def test_private_or_credential_stream_urls_are_rejected(self):
        feed='#EXTM3U\n#EXTINF:-1 tvg-id="private.in" tvg-name="Private",Private\nhttp://192.168.1.2/live.m3u8\n#EXTINF:-1 tvg-id="auth.in" tvg-name="Auth",Auth\nhttps://user:pass@example.com/live.m3u8\n'
        with tempfile.TemporaryDirectory() as temp:
            result=build_discovery_batch(BASE,{"India":feed},temp)
        self.assertEqual(result.candidates,())
        self.assertTrue(any(reason=="unsafe stream URL" for reason,count in result.rejected_reasons))

    def test_unsupported_source_country_is_warning_not_a_candidate(self):
        with tempfile.TemporaryDirectory() as temp:
            result=build_discovery_batch(BASE,{"Nepal":IN_FEED},temp)
        self.assertEqual(result.candidates,())
        self.assertTrue(any("Unrecognized source country" in warning for warning in result.warnings))

    @patch("automation.engines.iptv.discovery.urlopen")
    def test_fetch_source_uses_approved_source_registry(self,mock):
        response=MagicMock()
        response.__enter__.return_value.read.return_value=b"#EXTM3U\n"
        mock.return_value=response
        from automation.engines.iptv.discovery import _legacy_policy
        source=_legacy_policy().SOURCES[0][1]
        self.assertEqual(fetch_source_feed(source),"#EXTM3U\n")
        with self.assertRaisesRegex(ValueError,"approved source registry"):
            fetch_source_feed("https://example.com/evil.m3u")

if __name__=="__main__":
    unittest.main()
