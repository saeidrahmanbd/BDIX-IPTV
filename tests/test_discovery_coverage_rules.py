import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import discover_bd_in_new_queues as d
import validate_discovery_run as v


def primary(name, group="Bangladesh", **a):
    return ({"group-title": group, **a}, name, "https://example.org/p.m3u8")


class PrimaryCorroboration(unittest.TestCase):
    def setUp(self):
        self.idx = d.primary_identity_index([
            primary("NTV", **{"tvg-id": "NTV.bd"}),
            primary("Sananda", "Indian Bangla", **{"tvg-id": "Sananda.in"}),
        ])

    def country(self, feed, attrs, name):
        return d.channel_country(d.with_primary_corroboration(feed, attrs, name, self.idx))

    def test_exact_name_with_matching_feed_inherits(self):
        self.assertEqual(self.country("Bangladesh", {}, "NTV HD"), "BD")

    def test_feed_of_other_or_unknown_country_does_not_inherit(self):
        self.assertIsNone(self.country("India", {}, "NTV"))
        self.assertIsNone(self.country("South Asia", {}, "NTV"))

    def test_conflicting_claim_wins(self):
        self.assertEqual(self.country("Bangladesh", {"tvg-country": "IN"}, "NTV"), "IN")

    def test_similar_name_is_not_merged(self):
        self.assertIsNone(self.country("India", {}, "Sananda TV"))
        self.assertIsNone(self.country("Bangladesh", {}, "NTV Plus"))

    def test_name_in_two_countries_is_ambiguous(self):
        idx = d.primary_identity_index([
            primary("ATN", **{"tvg-id": "ATN.bd"}), primary("ATN", "International", **{"tvg-id": "ATN.in"})])
        self.assertEqual(idx, {})


class Rejections(unittest.TestCase):
    def test_account_paths(self):
        for url in ("http://h:80/live/user/pass/12.ts", "http://h/live/web/web/540.m3u8", "http://h/web/web/595"):
            self.assertTrue(d.has_account_credentials(url), url)
        for url in ("https://h/live/onetv/playlist.m3u8", "http://h:8080/live/1324.m3u8", "https://h/live/583/master.m3u8"):
            self.assertFalse(d.has_account_credentials(url), url)

    def test_signed_cdn_token_rejected(self):
        url = "https://h.example/a.m3u8?edge-cache-token=Expires=1~Signature=x"
        self.assertEqual(d.evaluate("Bangladesh", {"tvg-id": "X.bd"}, "X", url)[1], "tokenized URL")

    def test_news_address_rejected_for_india_only(self):
        url = "https://h.example/fta/apnnews/playlist.m3u8"
        a = {"tvg-id": "APN.in", "group-title": "Entertainment"}
        self.assertIsNone(d.evaluate("India", a, "APN", url)[0])
        self.assertIsNotNone(d.evaluate("Bangladesh", {"tvg-id": "X.bd"}, "X", url)[0])


class Names(unittest.TestCase):
    def test_styled_suffix_still_hits_hold_list(self):
        self.assertEqual(d.canonical_channel_name("Steelbird Music \u1d34\u1d30"), "steelbird music")

    def test_generic_name_rejected(self):
        self.assertIsNone(d.evaluate("Bangladesh", {"tvg-id": "X.bd"}, "Tv", "https://h/a.m3u8")[0])


class ReviewFile(unittest.TestCase):
    def test_alternate_takes_primary_epg_id(self):
        import tempfile
        _, entries, _ = v.parse_playlist(
            '#EXTM3U\n#EXTINF:-1 tvg-id="NTV.bd" group-title="Bangladesh",NTV\nhttps://h/a.m3u8\n'
            '#EXTINF:-1 tvg-country="BD" group-title="New Backups",NTV\nhttps://h/b.m3u8\n')
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "r.m3u"
            v.write_review_file(out, "#EXTM3U", entries, [(entries[1], "HTTP 403")])
            self.assertIn('tvg-id="NTV.bd"', out.read_text())


class MediaCheck(unittest.TestCase):
    def run_check(self, pages):
        def fetch(url):
            if url not in pages:
                raise OSError("missing")
            return url, pages[url]
        return v.check_hls_media("http://h/a.m3u8", fetch)[0]

    def test_variant_and_segment(self):
        self.assertEqual(self.run_check({
            "http://h/a.m3u8": b"#EXTM3U\n#EXT-X-STREAM-INF:BANDWIDTH=1\nb.m3u8\n",
            "http://h/b.m3u8": b"#EXTM3U\n#EXTINF:4,\ns.ts\n", "http://h/s.ts": b"G" * 400}), "verified")

    def test_missing_segment_and_vod_are_not_verified(self):
        self.assertEqual(self.run_check({"http://h/a.m3u8": b"#EXTM3U\n#EXTINF:4,\ns.ts\n"}), "unknown")
        self.assertEqual(self.run_check({"http://h/a.m3u8": b"#EXTM3U\n#EXTINF:4,\ns.ts\n#EXT-X-ENDLIST\n"}), "unknown")


class QueueNameTests(unittest.TestCase):
    def test_queue_rows_drop_raw_resolution_from_names(self):
        row = d.extinf({"tvg-name": "Abzy Dhakad (480p)"}, "Abzy Dhakad (480p)", "New Channels", "India")
        self.assertNotIn("480p", row)
        self.assertTrue(row.endswith(",Abzy Dhakad"))


if __name__ == "__main__":
    unittest.main()
