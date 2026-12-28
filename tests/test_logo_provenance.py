"""Regression tests for logo provenance classification (the The Movie Club +2 failure)."""
import sys as _sys, pathlib as _pathlib  # playlist safety guard
_sys.path.insert(0, str(_pathlib.Path(__file__).resolve().parent)); import playlist_guard  # noqa: E402,F401
import json
import os
import re
import sys
import tempfile
import unittest
from pathlib import Path
from PIL import Image
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(Path(__file__).resolve().parent))

import logo_provenance as prov  # noqa: E402
import repair_playlist_logos as repair  # noqa: E402
from generate_logo_authenticity_manifest import provenance_for  # noqa: E402
from logo_test_support import (  # noqa: E402
    FALLBACK_NOTE, IPTV, SAMSUNG_URL, extinf, fallback_record, playlist, verified_record, write_png,
)

MOVIE_CLUB = "The Movie Club +2"
MOVIE_CLUB_ID = "TheMovieClub.in@Plus2"
FB_SVG = "logos/generated-fallback-the-movie-club-plus-2-c82c401f.svg"
FB_PNG = "logos/generated-fallback-the-movie-club-plus-2-c82c401f.png"
CANDIDATE = {
    "url": SAMSUNG_URL, "format": "PNG", "page": SAMSUNG_URL,
    "license": "IPTV-org public logo dataset",
    "license_url": "https://github.com/iptv-org/database",
}


def key(logo, playlist_name=IPTV, tvg_id=MOVIE_CLUB_ID, name=MOVIE_CLUB):
    return f"{playlist_name}|{tvg_id}|{name}|{logo}"


class RunRepairInTempTree:
    """Run the real repair main() offline against a one-channel playlist."""

    def __init__(self, test, candidate_side_effect, download):
        self.test, self.candidate, self.download = test, candidate_side_effect, download

    def __enter__(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.old_cwd = os.getcwd()
        os.chdir(self.tmp.name)
        Path("logos").mkdir()
        Path("reports").mkdir()
        Path("reports/logo-source-registry.json").write_text("{}", encoding="utf-8")
        Path(IPTV).write_text(playlist(extinf(MOVIE_CLUB, MOVIE_CLUB_ID)), encoding="utf-8")
        return self

    def run(self):
        patches = [
            patch.object(repair.source, "load_iptv_org_indexes", return_value={}),
            patch.object(repair.source, "load_historical_logo_index", return_value={}),
            patch.object(repair, "candidate_for", return_value=self.candidate),
            patch.object(repair, "download_exact_asset", **self.download),
            patch.object(repair, "PLAYLISTS", [IPTV]),
            patch.object(sys, "argv", ["repair_playlist_logos.py"]),
        ]
        for item in patches:
            item.start()
        try:
            repair.main()
        finally:
            for item in reversed(patches):
                item.stop()
        return json.loads(Path("reports/logo-source-registry.json").read_text(encoding="utf-8"))

    def __exit__(self, *exc):
        os.chdir(self.old_cwd)
        self.tmp.cleanup()


class ExactMovieClubFailureTests(unittest.TestCase):
    def test_failed_candidate_download_does_not_make_fallback_third_party_verified(self):
        # IPTV-org supplies a Samsung URL, the download fails ("not a valid supported
        # image"), then a fallback is generated. Before the fix the stale candidate
        # won the if/elif and the fallback was recorded as third_party_verified.
        with RunRepairInTempTree(
            self, (dict(CANDIDATE), "IPTV-org public logo dataset"),
            {"side_effect": ValueError("source response is not a valid supported image")},
        ) as ctx:
            registry = ctx.run()
        # Production policy forbids fabricated artwork when an exact source fails.
        self.assertEqual(registry, {})
        self.assertNotIn("generated-fallback-", Path(IPTV).read_text(encoding="utf-8"))

    def test_provenance_survives_svg_to_png_conversion_and_classifies_as_fallback(self):
        registry = {key(FB_SVG): prov.canonical_fallback_record()}
        record, match = provenance_for(registry, IPTV, {"tvg-id": MOVIE_CLUB_ID}, MOVIE_CLUB, FB_PNG)
        self.assertEqual(match, "same-asset-stem-format-conversion")
        verdict = prov.classify_logo(record, match, FB_PNG)
        self.assertEqual(verdict["status"], "generated_fallback")
        self.assertTrue(verdict["fallback_is_disclosed"])
        self.assertEqual(verdict["problems"], [])

    def test_stale_third_party_record_cannot_override_fallback_asset(self):
        stale = {
            "status": "third_party_verified", "source_url": SAMSUNG_URL,
            "notes": "Generated fallback artwork (unofficial; no exact logo source found) "
                     "IPTV-org public logo dataset Source page: " + SAMSUNG_URL,
        }
        record, match = provenance_for({key(FB_SVG): stale}, IPTV, {"tvg-id": MOVIE_CLUB_ID}, MOVIE_CLUB, FB_PNG)
        self.assertEqual(match, "same-asset-stem-format-conversion")
        verdict = prov.classify_logo(record, match, FB_PNG)
        self.assertEqual(verdict["status"], "generated_fallback")
        self.assertEqual(verdict["source_url"], "")
        self.assertFalse(verdict["fallback_is_disclosed"])
        self.assertEqual(verdict["problems"], [prov.PROBLEM_STATUS_CONFLICT])
        self.assertEqual(verdict["reason"], prov.FALLBACK_DISCLOSURE_NOTE)

    def test_successful_candidate_download_is_still_third_party_verified(self):
        def fake_download(channel, candidate, canonical_name=False):
            write_png(Path("logos") / "the-movie-club-plus-2-abc123.png")
            return "the-movie-club-plus-2-abc123.png"

        with RunRepairInTempTree(
            self, (dict(CANDIDATE), "IPTV-org public logo dataset"), {"side_effect": fake_download},
        ) as ctx:
            registry = ctx.run()
        record = registry[key("logos/the-movie-club-plus-2-abc123.png")]
        self.assertEqual(record["status"], "third_party_verified")
        self.assertEqual(record["source_url"], SAMSUNG_URL)
        self.assertIn("IPTV-org public logo dataset", record["notes"])


class BuildRegistryRecordTests(unittest.TestCase):
    def test_fallback_takes_precedence_over_candidate(self):
        record = prov.build_registry_record(
            generated_fallback=True, candidate=dict(CANDIDATE), source_name="IPTV-org exact ID")
        self.assertEqual(record, prov.canonical_fallback_record())

    def test_candidate_without_fallback_is_third_party_verified(self):
        record = prov.build_registry_record(
            generated_fallback=False, candidate=dict(CANDIDATE), source_name="IPTV-org exact ID")
        self.assertEqual(record["status"], "third_party_verified")
        self.assertEqual(record["source_url"], SAMSUNG_URL)

    def test_nothing_known_produces_no_record(self):
        self.assertIsNone(prov.build_registry_record(generated_fallback=False))

    def test_canonical_note_contains_required_disclosure_phrases(self):
        notes = prov.canonical_fallback_record()["notes"].casefold()
        self.assertIn("unofficial fallback", notes)
        self.assertIn("not an official broadcaster logo", notes)


class ResolveProvenanceTests(unittest.TestCase):
    def resolve(self, registry, logo):
        return prov.resolve_provenance(registry, IPTV, "id.1", "Chan", logo)

    def test_exact_key_wins_over_stem_candidates(self):
        registry = {
            f"{IPTV}|id.1|Chan|logos/chan.png": verified_record("https://a.example/x.png"),
            f"{IPTV}|id.1|Chan|logos/chan.svg": verified_record("https://b.example/y.svg"),
        }
        record, match = self.resolve(registry, "logos/chan.png")
        self.assertEqual((match, record["source_url"]), ("exact-key", "https://a.example/x.png"))

    def test_converted_digest_suffix_matches_original_stem(self):
        registry = {f"{IPTV}|id.1|Chan|logos/chan.svg": verified_record()}
        record, match = self.resolve(registry, "logos/chan-converted-0123456789.png")
        self.assertEqual(match, "same-asset-stem-format-conversion")
        self.assertEqual(record["status"], "third_party_verified")

    def test_name_only_match_is_forbidden(self):
        registry = {f"{IPTV}|id.1|Chan|logos/old-image.png": verified_record()}
        self.assertEqual(self.resolve(registry, "logos/different-image.png"), ({}, "none"))

    def test_other_playlist_or_identity_never_matches(self):
        registry = {f"International-Playlist.m3u|id.1|Chan|logos/chan.svg": verified_record()}
        self.assertEqual(self.resolve(registry, "logos/chan.png"), ({}, "none"))
        registry = {f"{IPTV}|id.2|Chan|logos/chan.svg": verified_record()}
        self.assertEqual(self.resolve(registry, "logos/chan.png"), ({}, "none"))

    def test_distinct_conflicting_records_are_ambiguous(self):
        registry = {
            f"{IPTV}|id.1|Chan|logos/chan.svg": verified_record("https://a.example/1.svg"),
            f"{IPTV}|id.1|Chan|logos/chan.jpg": verified_record("https://b.example/2.jpg"),
        }
        self.assertEqual(self.resolve(registry, "logos/chan.png"), ({}, "ambiguous"))

    def test_identical_duplicate_records_are_not_ambiguous(self):
        registry = {
            f"{IPTV}|id.1|Chan|logos/chan.svg": fallback_record(),
            f"{IPTV}|id.1|Chan|logos/chan.jpg": fallback_record(),
        }
        record, match = self.resolve(registry, "logos/chan.png")
        self.assertEqual((match, record["status"]), ("same-asset-stem-format-conversion", "generated_fallback"))

    def test_needs_review_records_never_supply_provenance(self):
        registry = {f"{IPTV}|id.1|Chan|logos/chan.svg": {"status": "needs_review", "notes": "x"}}
        self.assertEqual(self.resolve(registry, "logos/chan.png"), ({}, "none"))

    def test_resolution_is_independent_of_registry_insertion_order(self):
        items = [
            (f"{IPTV}|id.1|Chan|logos/chan.svg", verified_record("https://a.example/1.svg")),
            (f"{IPTV}|id.1|Chan|logos/chan.jpg", verified_record("https://b.example/2.jpg")),
        ]
        self.assertEqual(
            self.resolve(dict(items), "logos/chan.png"),
            self.resolve(dict(reversed(items)), "logos/chan.png"),
        )


class ClassifyLogoTests(unittest.TestCase):
    def classify(self, record, match, logo):
        return prov.classify_logo(record, match, logo)

    def test_genuine_third_party_logo_stays_verified(self):
        verdict = self.classify(verified_record(), "exact-key", "logos/chan.png")
        self.assertEqual((verdict["status"], verdict["problems"]), ("third_party_verified", []))

    def test_conversion_note_is_added_for_stem_matches(self):
        verdict = self.classify(verified_record(), "same-asset-stem-format-conversion", "logos/chan.png")
        self.assertIn("after file-format conversion", verdict["reason"])

    def test_verified_record_without_source_url_needs_review(self):
        verdict = self.classify({"status": "third_party_verified", "notes": "n"}, "exact-key", "logos/chan.png")
        self.assertEqual(verdict["status"], "needs_review")

    def test_missing_logo_needs_review(self):
        self.assertEqual(self.classify({}, "none", "")["status"], "needs_review")

    def test_disclosed_fallback_is_valid(self):
        verdict = self.classify(fallback_record(), "exact-key", "logos/generated-fallback-chan-1.png")
        self.assertEqual((verdict["status"], verdict["fallback_is_disclosed"], verdict["problems"]),
                         ("generated_fallback", True, []))

    def test_fallback_without_record_is_rejected(self):
        for match in ("none", "ambiguous"):
            verdict = self.classify({}, match, "logos/generated-fallback-chan-1.png")
            self.assertEqual(verdict["problems"], [prov.PROBLEM_UNMATCHED])

    def test_fallback_missing_either_disclosure_phrase_is_rejected(self):
        for notes in ("Unofficial fallback artwork.", "Not an official broadcaster logo.", ""):
            verdict = self.classify(fallback_record(notes), "exact-key", "logos/generated-fallback-chan-1.png")
            self.assertEqual(verdict["problems"], [prov.PROBLEM_UNMATCHED], notes)

    def test_fallback_record_carrying_a_source_url_is_rejected(self):
        verdict = self.classify(fallback_record(source_url=SAMSUNG_URL), "exact-key",
                                "logos/generated-fallback-chan-1.png")
        self.assertEqual(verdict["problems"], [prov.PROBLEM_SOURCE_URL])
        self.assertEqual(verdict["source_url"], "")

    def test_official_verified_status_cannot_promote_a_fallback_asset(self):
        record = {"status": "official_verified", "source_url": "https://x.example/l.png", "notes": FALLBACK_NOTE}
        verdict = self.classify(record, "exact-key", "logos/generated-fallback-chan-1.png")
        self.assertEqual(verdict["status"], "generated_fallback")
        self.assertEqual(verdict["problems"], [prov.PROBLEM_STATUS_CONFLICT])

    def test_legacy_fallback_status_without_prefix_is_still_a_fallback(self):
        verdict = self.classify(fallback_record(), "exact-key", "logos/classic-movies-27994c39.png")
        self.assertEqual(verdict["status"], "generated_fallback")


class NormalizeRegistryTests(unittest.TestCase):
    def test_heals_conflicting_fallback_record(self):
        registry = {key(FB_SVG): {"status": "third_party_verified", "source_url": SAMSUNG_URL,
                                  "notes": "Generated fallback artwork (unofficial; no exact logo source found)"}}
        healed_registry, healed = prov.normalize_registry(registry)
        self.assertEqual(healed, [key(FB_SVG)])
        record = healed_registry[key(FB_SVG)]
        self.assertEqual((record["status"], record["source_url"]), ("generated_fallback", ""))
        self.assertTrue(prov.notes_disclose_fallback(record["notes"]))
        self.assertIn("Generated fallback artwork", record["notes"])  # history preserved

    def test_adds_missing_phrase_to_legacy_record_and_is_idempotent(self):
        legacy = "Channel-labelled local fallback artwork; explicitly marked UNOFFICIAL FALLBACK ART."
        registry = {key("logos/generated-fallback-x.svg"): fallback_record(legacy)}
        first, healed = prov.normalize_registry(registry)
        self.assertEqual(len(healed), 1)
        self.assertTrue(first[key("logos/generated-fallback-x.svg")]["notes"].startswith(legacy))
        _, healed_again = prov.normalize_registry(first)
        self.assertEqual(healed_again, [])

    def test_leaves_genuine_verified_records_untouched(self):
        registry = {key("logos/chan.png"): verified_record()}
        before = json.dumps(registry, sort_keys=True)
        prov.normalize_registry(registry)
        self.assertEqual(json.dumps(registry, sort_keys=True), before)




class OwnerApprovedSkyCinemaFallbackTests(unittest.TestCase):
    SPECS = (
        ("Sky Cinema Comedy", "SkyCinemaComedy.it@SD", "generated-fallback-sky-cinema-comedy.png",
         "https://commons.wikimedia.org/wiki/File:Sky_Cinema_Comedy_-_Logo_2021.png"),
        ("Sky Cinema Drama", "SkyCinemaDrama.it@SD", "generated-fallback-sky-cinema-drama.png",
         "https://commons.wikimedia.org/wiki/File:Sky_Cinema_Drama_-_Logo_2021.png"),
    )

    def test_fallback_payload_validator_rejects_signature_only_corrupt_png(self):
        with tempfile.TemporaryDirectory() as directory:
            corrupt = Path(directory) / "corrupt.png"
            corrupt.write_bytes(b"\x89PNG\r\n\x1a\n" + b"x" * 512)
            self.assertFalse(repair.is_fully_decodable_png(corrupt))

    def test_both_owner_approved_sky_cinema_fallbacks_decode_completely(self):
        for _channel, _channel_id, filename, _commons_url in self.SPECS:
            with self.subTest(filename=filename):
                self.assertTrue(repair.is_fully_decodable_png(ROOT / "logos" / filename))

    def test_current_sky_cinema_rows_have_local_pngs_and_disclosed_fallback_provenance(self):
        playlist_text = (ROOT / "International-Playlist.m3u").read_text(encoding="utf-8")
        registry = json.loads((ROOT / "reports/logo-source-registry.json").read_text(encoding="utf-8"))
        for channel, channel_id, filename, commons_url in self.SPECS:
            with self.subTest(channel=channel):
                logo_url = repair.raw_url(filename)
                matching = []
                for line in playlist_text.splitlines():
                    if not line.startswith("#EXTINF:") or f'tvg-name="{channel}"' not in line:
                        continue
                    meta = dict(re.findall(r'([\w-]+)="([^"]*)"', line))
                    matching.append(meta)
                self.assertEqual(len(matching), 2)
                # The committed playlist keeps the repair workflow's output: a relative
                # logos/ path is normalised to the canonical raw URL on every run.
                # Compare the normalised form, which is what logo validation sees.
                normalised = [
                    repair.absolute_logo_reference(meta["tvg-logo"])
                    if meta.get("tvg-logo", "").startswith("logos/") else meta.get("tvg-logo")
                    for meta in matching
                ]
                self.assertTrue(all(logo == logo_url for logo in normalised), normalised)
                self.assertTrue(repair.is_fully_decodable_png(ROOT / "logos" / filename))
                key = f"International-Playlist.m3u|{channel_id}|{channel}|{logo_url}"
                self.assertIn(key, registry)
                record, match = prov.resolve_provenance(
                    registry, "International-Playlist.m3u", channel_id, channel, logo_url
                )
                verdict = prov.classify_logo(record, match, logo_url)
                self.assertEqual(verdict["status"], "generated_fallback")
                self.assertTrue(verdict["fallback_is_disclosed"])
                self.assertEqual(verdict["problems"], [])
                self.assertIn("unofficial fallback", record["notes"].casefold())
                self.assertIn("not an official broadcaster logo", record["notes"].casefold())
                self.assertIn(commons_url, record["notes"])

    def test_repair_script_retains_only_exact_disclosed_owner_approved_fallbacks(self):
        registry = json.loads((ROOT / "reports/logo-source-registry.json").read_text(encoding="utf-8"))
        for channel, channel_id, filename, _commons_url in self.SPECS:
            with self.subTest(channel=channel):
                logo_url = repair.raw_url(filename)
                meta = {"tvg-id": channel_id, "channel-id": channel_id}
                self.assertTrue(repair.is_owner_approved_generated_fallback(
                    "International-Playlist.m3u", meta, channel, logo_url, registry
                ))
                self.assertFalse(repair.is_owner_approved_generated_fallback(
                    "International-Playlist.m3u", meta, channel + " HD", logo_url, registry
                ))
                self.assertFalse(repair.is_owner_approved_generated_fallback(
                    "International-Playlist.m3u", meta, channel, logo_url, {}
                ))



# Exact rows from the failed run's playlist (International-Playlist.m3u at 8e9de6a):
# the owner-approved Sky Cinema fallbacks, in International and in Backup.
FAILED_RUN_APPROVED_FALLBACK_ROWS = [
    '#EXTINF:-1 tvg-id="SkyCinemaComedy.it@SD" channel-id="SkyCinemaComedy.it@SD" tvg-language="und" tvg-logo="logos/generated-fallback-sky-cinema-comedy.png" tvg-country="IT" tvg-content="Movies" group-title="Italy" tvg-name="Sky Cinema Comedy",Sky Cinema Comedy',
    "http://edge01.cdn.omxx.net/live/it/it/unit/sky-cinema-comedy/index.m3u8",
    '#EXTINF:-1 tvg-id="SkyCinemaDrama.it@SD" channel-id="SkyCinemaDrama.it@SD" tvg-language="und" tvg-logo="logos/generated-fallback-sky-cinema-drama.png" tvg-country="IT" tvg-content="Movies" group-title="Italy" tvg-name="Sky Cinema Drama",Sky Cinema Drama',
    "http://edge01.cdn.omxx.net/live/it/it/unit/sky-cinema-drama/index.m3u8",
    '#EXTINF:-1 tvg-id="SkyCinemaComedy.it@SD" channel-id="SkyCinemaComedy.it@SD" tvg-logo="logos/generated-fallback-sky-cinema-comedy.png" tvg-country="IT" group-title="Backup" tvg-name="Sky Cinema Comedy",Sky Cinema Comedy',
    "http://edge02.cdn.omxx.net/live/it/it/unit/sky-cinema-comedy/index.m3u8",
    '#EXTINF:-1 tvg-id="SkyCinemaDrama.it@SD" channel-id="SkyCinemaDrama.it@SD" tvg-logo="logos/generated-fallback-sky-cinema-drama.png" tvg-country="IT" group-title="Backup" tvg-name="Sky Cinema Drama",Sky Cinema Drama',
    "http://edge02.cdn.omxx.net/live/it/it/unit/sky-cinema-drama/index.m3u8",
]


class ApprovedFallbackReferenceTests(unittest.TestCase):
    """Regression for the 2026-12-27 logo localization failure (run 52046088399).

    The four approved Sky Cinema fallback rows were returned byte-for-byte, so they
    kept repository-relative logos/ references, which logo validation rejects.
    """

    def _text(self, lines):
        return "#EXTM3U\n" + "\n".join(lines) + "\n"

    def _repaired(self):
        out = []
        for i in range(0, len(FAILED_RUN_APPROVED_FALLBACK_ROWS), 2):
            line, url = FAILED_RUN_APPROVED_FALLBACK_ROWS[i], FAILED_RUN_APPROVED_FALLBACK_ROWS[i + 1]
            current = re.search(r'tvg-logo="([^"]*)"', line).group(1)
            out.append(repair.retain_approved_fallback_line(line, current))
            out.append(url)
        return out

    def test_failed_rows_reproduce_the_relative_reference_failure(self):
        import validate_logo_references as validator  # noqa: E402
        result = validator.validate_playlist(
            "International-Playlist.m3u", self._text(FAILED_RUN_APPROVED_FALLBACK_ROWS), {}, root=ROOT
        )
        self.assertEqual(result["summary"]["relative_logo_refs"], 4)

    def test_helper_upgrades_each_failed_row_to_its_canonical_raw_url(self):
        repaired = self._repaired()
        for i in range(0, len(repaired), 2):
            with self.subTest(row=repaired[i].split(",")[-1]):
                logo = re.search(r'tvg-logo="([^"]*)"', repaired[i]).group(1)
                self.assertEqual(logo, repair.raw_url(logo.rsplit("/", 1)[-1]))
                self.assertTrue(logo.startswith(repair.RAW_BASE))

    def test_helper_keeps_group_identity_name_and_stream_url_of_each_row(self):
        before = FAILED_RUN_APPROVED_FALLBACK_ROWS
        after = self._repaired()
        for i in range(0, len(before), 2):
            with self.subTest(row=before[i].split(",")[-1]):
                self.assertEqual(re.search(r'group-title="([^"]*)"', after[i]).group(1),
                                 re.search(r'group-title="([^"]*)"', before[i]).group(1))
                self.assertEqual(re.search(r'tvg-id="([^"]*)"', after[i]).group(1),
                                 re.search(r'tvg-id="([^"]*)"', before[i]).group(1))
                self.assertEqual(after[i].split(",")[-1], before[i].split(",")[-1])
                self.assertEqual(after[i + 1], before[i + 1])  # stream URL untouched

    def test_repaired_failed_rows_pass_logo_reference_validation(self):
        import validate_logo_references as validator  # noqa: E402
        registry = json.loads((ROOT / "reports/logo-source-registry.json").read_text(encoding="utf-8"))
        result = validator.validate_playlist(
            "International-Playlist.m3u", self._text(self._repaired()), registry, root=ROOT
        )
        self.assertEqual(result["summary"]["relative_logo_refs"], 0)
        self.assertEqual(result["summary"]["invalid_or_blocked_refs"], 0, result["invalid"])
        self.assertEqual(result["summary"]["non_png_refs"], 0)

    def test_helper_leaves_rows_without_a_relative_reference_byte_identical(self):
        raw = ('#EXTINF:-1 tvg-id="SkyCinemaComedy.it@SD" tvg-logo="'
               + repair.raw_url("generated-fallback-sky-cinema-comedy.png")
               + '" group-title="Backup" tvg-name="Sky Cinema Comedy",Sky Cinema Comedy')
        self.assertEqual(repair.retain_approved_fallback_line(raw, repair.raw_url("generated-fallback-sky-cinema-comedy.png")), raw)
        no_logo = '#EXTINF:-1 tvg-id="SkyCinemaComedy.it@SD" group-title="Backup",Sky Cinema Comedy'
        self.assertEqual(repair.retain_approved_fallback_line(no_logo, ""), no_logo)


if __name__ == "__main__":
    unittest.main()


class CanonicalLogoReferenceTests(unittest.TestCase):
    """Absolute raw URLs and relative logos/ paths name the same asset."""

    ABS = "https://raw.githubusercontent.com/saeidrahmanbd/BDIX-IPTV/main/logos/real-channel.png"
    REL = "logos/real-channel.png"

    def test_canonical_logo_maps_absolute_and_relative_to_one_form(self):
        self.assertEqual(prov.canonical_logo(self.ABS), self.REL)
        self.assertEqual(prov.canonical_logo(self.REL), self.REL)
        self.assertEqual(prov.canonical_logo("https://example.com/x.png"), "https://example.com/x.png")

    def test_absolute_playlist_reference_finds_record_stored_under_relative_key(self):
        record = verified_record()
        registry = {f"{IPTV}|real.in|Real Channel|{self.REL}": record}
        found, match = prov.resolve_provenance(registry, IPTV, "real.in", "Real Channel", self.ABS)
        self.assertEqual(found, record)
        self.assertEqual(match, prov.MATCH_EXACT)

    def test_repair_writes_absolute_urls_and_canonical_registry_keys(self):
        self.assertEqual(repair.raw_url("real channel.png"),
                         "https://raw.githubusercontent.com/saeidrahmanbd/BDIX-IPTV/main/logos/real%20channel.png")
        key = prov.canonical_key(f"{IPTV}|real.in|Real Channel|{repair.raw_url('real-channel.png')}")
        self.assertEqual(key, f"{IPTV}|real.in|Real Channel|{self.REL}")
