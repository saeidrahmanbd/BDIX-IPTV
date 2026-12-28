import sys as _sys, pathlib as _pathlib  # playlist safety guard
_sys.path.insert(0, str(_pathlib.Path(__file__).resolve().parent)); import playlist_guard  # noqa: E402,F401
# Production workflow retry marker: repaired playlist and discovery policy are ready for controlled verification.
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import country_verification as cv
import discover_bd_in_new_queues as disc


def ref(*rows):
    return cv.build_reference(rows)


class CountryVerificationTests(unittest.TestCase):
    def test_valid_id_is_verified(self):
        v = cv.verify_country({"tvg-id": "Somoy.bd@SD"}, "Somoy TV", None, "BD")
        self.assertEqual((v.country, v.basis), ("BD", "id"))
        self.assertEqual(cv.verify_country({"tvg-id": "Zee.in"}, "Zee", None, "IN").country, "IN")

    def test_pakistani_country_ids_are_verified(self):
        verdict = cv.verify_country({"tvg-id": "ARYMusic.pk"}, "ARY Music", feed_country="PK")
        self.assertEqual((verdict.country, verdict.basis), ("PK", "id"))
        self.assertFalse(cv.verify_country({"tvg-id": "ARYMusic.pk"}, "ARY Music", feed_country="IN").ok)

    def test_legacy_bangladesh_id_is_not_accepted_as_indian_amar_bangla(self):
        attrs = {
            "tvg-id": "amarbangla.bd",
            "channel-id": "amarbangla.bd",
            "tvg-country": "IN",
        }
        self.assertFalse(cv.verify_country(attrs, "Amar Bangla", feed_country="IN").ok)

    def test_current_amar_bangla_channels_are_verified_as_indian(self):
        for channel_id, name in (
            ("AamarBangla.in", "Amar Bangla"),
            ("AmarBanglaDigital.in", "Amar Bangla Digital"),
        ):
            attrs = {
                "tvg-id": channel_id,
                "channel-id": channel_id,
                "tvg-country": "IN",
                "tvg-language": "ben",
            }
            verdict = cv.verify_country(attrs, name, feed_country="IN")
            self.assertEqual(verdict.country, "IN", name)

    def test_prime_tv_custom_id_is_verified_as_indian(self):
        a = {
            "tvg-id": "custom.tentvprime",
            "channel-id": "custom.tentvprime",
            "tvg-country": "IN",
            "tvg-language": "ben",
        }
        verdict = cv.verify_country(a, "Prime TV")
        self.assertEqual((verdict.country, verdict.basis), ("IN", "curated-exact-id-override"))
        self.assertFalse(cv.verify_country({**a, "tvg-country": "BD"}, "Prime TV").ok)
        self.assertFalse(cv.verify_country(a, "Prime TV", feed_country="BD").ok)
        self.assertFalse(cv.verify_country({**a, "tvg-id": "custom.other", "channel-id": "custom.other"}, "Prime TV").ok)

    def test_indian_bangla_primary_playlist_classification(self):
        root = Path(__file__).resolve().parent.parent
        expected = {
            "JTV Bangla": ("JTVBangla.in@SD", "IN", "Indian Bangla"),
            # Owner-confirmed Indian Bengali channel; retain in its permanent primary group.
            "Prime TV": ("custom.tentvprime", "IN", "Indian Bangla"),
            "Amar Bangla": ("AamarBangla.in", "IN", "Indian Bangla"),
            "Amar Bangla Digital": ("AmarBanglaDigital.in", "IN", "Indian Bangla"),
            "Jalsha Bangla BD": ("JalshaBanglaBD.bd", "BD", "Bangladesh"),  # Current maintained BD primary feed.
        }
        playlist_text = (root / "IPTV-Playlist.m3u").read_text(encoding="utf-8")
        self.assertNotIn('tvg-name="Amar Bangla Ind"', playlist_text)
        for channel, (channel_id, country, group) in expected.items():
            matches = []
            for line in (root / "IPTV-Playlist.m3u").read_text(encoding="utf-8").splitlines():
                if line.startswith("#EXTINF:") and f'tvg-name="{channel}"' in line:
                    attrs = cv.attrs(line)
                    if attrs.get("group-title") not in cv.NON_PRIMARY_GROUPS:
                        matches.append(line)
            self.assertEqual(len(matches), 1, channel)
            self.assertIn(f'tvg-id="{channel_id}"', matches[0])
            self.assertIn(f'channel-id="{channel_id}"', matches[0])
            self.assertIn(f'tvg-country="{country}"', matches[0])
            self.assertIn(f'group-title="{group}"', matches[0])

    def test_primary_country_and_indian_bangla_group_consistency(self):
        root = Path(__file__).resolve().parent.parent
        # Explicitly regionalized UK feed; the broadcaster has a UK edition.
        feed_country_exceptions = {
            "GTCPunjabi.in@UK": "GB",
            "YRFMusic.in@Nepal": "NP",
        }
        for playlist in ("IPTV-Playlist.m3u", "International-Playlist.m3u"):
            for line in (root / playlist).read_text(encoding="utf-8").splitlines():
                if not line.startswith("#EXTINF:"):
                    continue
                a = cv.attrs(line)
                group = a.get("group-title", "")
                if group in cv.NON_PRIMARY_GROUPS:
                    continue
                channel_id = a.get("tvg-id", "")
                country = a.get("tvg-country", "").upper()
                suffix_country = cv.id_country(channel_id)
                # Owner-approved exception: Jhankar TV is intentionally retained
                # with Canadian country metadata despite its current Indian Bangla group.
                if group == "Indian Bangla" and channel_id != "JhankarTV.ca":
                    self.assertEqual(country, "IN", line)
                if group == "Bangladesh":
                    self.assertNotEqual(suffix_country, "IN", line)
                if suffix_country in {"BD", "IN"} and country != suffix_country:
                    self.assertEqual(feed_country_exceptions.get(channel_id), country, line)

    def test_corrected_country_metadata_for_other_groups(self):
        root = Path(__file__).resolve().parent.parent
        main = (root / "IPTV-Playlist.m3u").read_text(encoding="utf-8").splitlines()
        international = (root / "International-Playlist.m3u").read_text(encoding="utf-8").splitlines()
        q_tv_rows = [line for line in main if line.startswith("#EXTINF:") and 'tvg-id="QTV.in"' in line]
        sindh = [line for line in main if line.startswith("#EXTINF:") and 'tvg-name="Sindh TV"' in line and 'group-title="Review"' in line]
        yrf = [line for line in international if line.startswith("#EXTINF:") and 'tvg-id="YRFMusic.in@Nepal"' in line]
        self.assertGreaterEqual(len(q_tv_rows), 1, "Existing Indian Q TV rows must be preserved; discovery exclusions must not delete existing records")
        self.assertTrue(all('tvg-country="IN"' in line for line in q_tv_rows))
        self.assertTrue(all('group-title="Backup"' in line or 'group-title="Indian Entertainment"' in line for line in q_tv_rows))
        self.assertEqual(len(sindh), 1)
        self.assertIn('tvg-id="SindhTV.pk@SD"', sindh[0])
        self.assertIn('channel-id="SindhTV.pk@SD"', sindh[0])
        self.assertIn('tvg-country="PK"', sindh[0])
        self.assertEqual(len(yrf), 1)
        self.assertIn('tvg-country="NP"', yrf[0])

    def test_id_conflicts_are_held(self):
        self.assertFalse(cv.verify_country({"tvg-id": "X.in"}, "X", None, "BD").ok)          # feed mismatch
        self.assertFalse(cv.verify_country({"tvg-id": "X.us"}, "X", None, "IN").ok)          # foreign id
        self.assertFalse(cv.verify_country({"tvg-id": "X.in", "channel-id": "X.bd"}, "X").ok)
        self.assertFalse(cv.verify_country({"tvg-id": "X.in", "tvg-country": "BD"}, "X").ok)
        self.assertFalse(cv.verify_country({"tvg-id": "X.in", "tvg-country": "US"}, "X").ok)

    def test_missing_id_needs_repository_evidence(self):
        self.assertFalse(cv.verify_country({}, "Mystery TV", None, "IN").ok)  # feed alone is not enough
        r = ref(({"tvg-id": "Star Jalsha.in@SD", "group-title": "Indian Bangla"}, "Star Jalsha"))
        v = cv.verify_country({"tvg-id": "bad id!"}, "Star Jalsha HD", r, "IN")
        self.assertEqual((v.country, v.tvg_id, v.basis), ("IN", "Star Jalsha.in@SD", "repository-mapping"))
        self.assertFalse(cv.verify_country({}, "Star Jalsha", r, "BD").ok)  # feed conflict

    def test_international_look_alike_is_never_accepted(self):
        r = ref(({"tvg-id": "Star Jalsha.in@SD", "group-title": "Indian Bangla"}, "Star Jalsha"),
                ({"tvg-id": "Star Jalsha.us", "group-title": "International"}, "Star Jalsha"))
        self.assertFalse(cv.verify_country({}, "Star Jalsha", r, "IN").ok)
        r2 = ref(({"tvg-id": "Foo.us@SD", "group-title": "International"}, "Foo TV"))
        self.assertFalse(cv.verify_country({}, "Foo TV", r2, "IN").ok)

    def test_ambiguous_bd_in_mapping_is_held(self):
        r = ref(({"tvg-id": "A.bd"}, "Alpha"), ({"tvg-id": "A.in"}, "Alpha"))
        self.assertFalse(cv.verify_country({}, "Alpha", r).ok)

    def test_queue_rows_are_not_evidence(self):
        r = ref(({"tvg-id": "Q.in", "group-title": "New Channels"}, "Queue TV"))
        self.assertFalse(cv.verify_country({}, "Queue TV", r).ok)

    def test_country_metadata_warnings_do_not_block_manual_review_queues(self):
        good = ({"tvg-id": "A.in", "tvg-country": "IN", "group-title": "New Channels"}, "A", "https://x/a.m3u8")
        unnormalized = ({"tvg-id": "B.bd", "group-title": "New Backup"}, "B", "https://x/b.m3u8")
        foreign = ({"tvg-id": "C.us", "tvg-country": "US", "group-title": "New Channels"}, "C", "https://x/c.m3u8")
        errs = cv.queue_errors([good, unnormalized, foreign], ref())
        warnings = cv.queue_metadata_warnings([good, unnormalized, foreign], ref())
        self.assertEqual(errs, [])
        self.assertEqual(len(warnings), 2)


class DiscoveryTests(unittest.TestCase):
    def test_whole_word_bad_words(self):
        self.assertIsNone(disc.BAD_RE.search("latest news"))
        self.assertIsNone(disc.BAD_RE.search("contest tv"))
        self.assertIsNone(disc.BAD_RE.search("protest.in"))
        self.assertIsNotNone(disc.BAD_RE.search("test channel"))
        self.assertIsNotNone(disc.BAD_RE.search("news (vod)"))
        self.assertIsNotNone(disc.BAD_RE.search("demo_feed"))

    def test_norm_preserves_combining_marks(self):
        self.assertNotEqual(disc.norm("কি"), disc.norm("কু"))
        self.assertNotEqual(disc.norm("कि"), disc.norm("कु"))
        self.assertTrue(disc.norm("সংবাদ"))
        self.assertEqual(disc.norm("Somoy TV HD"), disc.norm("somoy_tv (SD)"))

    def test_country_metadata_conflicts_are_rejected(self):
        url = "https://cdn.example.com/live/index.m3u8"
        cases = [
            ({"tvg-id": "StarUtsav.us", "channel-id": "StarUtsav.us",
              "tvg-country": "US"}, "Star Utsav"),
            ({"tvg-id": "ColorsCineplex.uk", "channel-id": "ColorsCineplex.uk",
              "tvg-country": "GB"}, "Colors Cineplex [UK]"),
        ]
        for attrs, name in cases:
            with self.subTest(name=name):
                candidate, reason = disc.evaluate("India", attrs, name, url)
                self.assertIsNone(candidate)
                self.assertTrue(reason)

    def test_evaluate_requires_positive_allowed_genre_for_india_and_pakistan(self):
        url = "https://cdn.example.com/live/index.m3u8"
        original = {"tvg-id": "StarUtsav.in@SD", "group-title": "Entertainment"}
        candidate, why = disc.evaluate("India", original, "Star Utsav", url)
        self.assertEqual(why, "")
        self.assertEqual(candidate, original)
        self.assertNotIn("tvg-country", candidate)
        line = disc.extinf(candidate, "Star Utsav", "New Channels", "India")
        self.assertIn('tvg-country="IN"', line)

        foreign, why = disc.evaluate("India", {"tvg-id": "Star Utsav.us", "group-title": "Entertainment"}, "Star Utsav", url)
        self.assertIsNone(foreign)
        self.assertTrue(why)
        no_genre, why = disc.evaluate("India", {"tvg-id": "Unmapped.in"}, "Unmapped Channel", url)
        self.assertIsNone(no_genre)
        self.assertTrue(why)
        mismatch, why = disc.evaluate("Bangladesh", {"tvg-id": "X.in", "group-title": "Entertainment"}, "X", url)
        self.assertIsNotNone(mismatch, why)
        self.assertEqual(mismatch["tvg-id"], "X.in")
        pakistan, why = disc.evaluate("Pakistan", {"tvg-id": "PakMusic.pk", "group-title": "Music"}, "Pak Music", url)
        self.assertIsNotNone(pakistan, why)
    def test_extinf_accepts_missing_identity_fields(self):
        line = disc.extinf({}, "Unidentified Candidate", "New Channels", "India")
        self.assertIn('tvg-name="Unidentified Candidate"', line)
        self.assertIn('group-title="New Channels"', line)


if __name__ == "__main__":
    unittest.main()
