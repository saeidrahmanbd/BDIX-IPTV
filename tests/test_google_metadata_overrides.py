import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import iptv_metadata_backfill as metadata


class GoogleMetadataOverrideTests(unittest.TestCase):
    def test_verified_language_overrides_are_exact_id_scoped(self):
        expected = {
            "1mus": ("rus",),
            "firstmusicchannel.by@sd": ("rus",),
            "avaseries": ("fas",),
            "custom.biz-music-uz-music": ("uzb",),
            "custom.ds9music": ("tel",),
            "sristitv.in@sd": ("ben",),
            "acetv.us": ("eng",),
            "amgtv.us": ("eng",),
            "artflixmovieclassics.us": ("eng",),
            "axnmovies.pt": ("por",),
            "019de785-3bec-7c6d-aa44-9cee1291ec86": ("eng",),
            "bplustv.rw@sd": ("eng", "kin"),
            "discopolomusic.pl@sd": ("pol",),
            "goldenpremier2.mx": ("spa",),
            "mnplus.mn": ("mon",),
            "ocko.cz": ("ces",),
            "nostvbonaire2.bq": ("pap", "nld"),
            "persianakore.us": ("fas",),
            "amozhgarytv.iq": ("kur",),
            "eslahtv.af": ("pus",),
            "fastfunbox.nl@sd": ("eng",),
            "fightbox.nl@hd": ("eng",),
            "tjiltv.na@sd": ("eng", "afr"),
            "custom.keytvflorida": ("eng",),
            "cinemaxeast": ("eng", "spa"),
            "cinevault80s.us": ("eng",),
            "comedytv.us@sd": ("eng",),
            "drybarcomedyplus.us@sd": ("eng",),
            "greatentertainmenttelevision.us": ("eng",),
            "019de785-3bd7-7f2e-bd91-7b0fca28970f": ("eng",),
            "positivtv.intl": ("eng",),
            "claromusicatv.co@sd": ("spa",),
            "antenaplayevents.ro@sd": ("ron", "eng"),
            "as3sporttv.ve@sd": ("spa",),
            "m-sports": ("spa",),
            "beinsports7": ("ara",),
            "beksportswest.us": ("eng",),
            "bicolorpluspremium.pe@sd": ("spa",),
            "cdndeportes.do@sd": ("spa",),
            "clarosports.mx@sd": ("spa",),
            "fox.501.uk": ("eng",),
            "arenasport1.sk@sd": ("slk",),
            "arenasport2.sk@sd": ("slk",),
            "lacrossetv.us@sd": ("eng",),
            "onsports.vn@hd": ("vie",),
            "onsportsplus.vn@sd": ("vie",),
            "rightnowtv.us@sd": ("eng",),
            "custom.setantasports1": ("eng", "rus"),
            "custom.setantasports2": ("eng", "rus", "kaz"),
            "custom.setantasportqazaqstan": ("kaz", "rus"),
            "skyracing2.racing": ("eng",),
            "skysports1.nz": ("eng",),
            "sportextra.ro@hd": ("ron",),
            "tna wrestling channel": ("eng",),
            "almahditv.us": ("fas",),
            "weatherspy.in@sd": ("hin",),
            "metaleitortv.us@sd": ("spa",),
            "bestactiontv.intl": ("eng",),
            "redapple21.us@sd": ("eng",),
            "custom.ranacablemusic": ("ben",),
            "baraza music tv": ("ell",),
            "custom.ranacables": ("hin",),
            "019de785-3c04-7852-b09a-dbcacbe4740e": ("eng",),
            "custom.acetv.sports": ("eng",),
            "hoop tv": ("eng",),
            "madeinbotv.it@sd": ("ita",),
            "poker night in america": ("eng",),
            "channel16.il": ("heb",),
            "groovytv.gr@sd": ("ell",),
            "sharjahradioquran.ae": ("ara",),
        }
        for channel_id, languages in expected.items():
            with self.subTest(channel_id=channel_id):
                self.assertEqual(metadata.FORCED_LANGUAGE_OVERRIDES[channel_id], languages)

    def test_exact_country_corrections_are_id_scoped(self):
        expected = {
            "ocko.cz": "CZ",
            "nostvbonaire2.bq": "BQ",
            "custom.keytvflorida": "US",
            "mnplus.mn": "MN",
            "almahditv.us": "US",
            "weatherspy.in@sd": "IN",
            "metaleitortv.us@sd": "US",
            "channel16.il": "IL",
            "groovytv.gr@sd": "GR",
            "tennis tv classics": "GB",
            "sharjahradioquran.ae": "AE",
            "custom.highwaythruhell": "CA",
            "bangbangtv": "US",
            "bestactiontv.intl": "IN",
            "custom.acetv.sports": "GB",
            "hoop tv": "US",
        }
        for channel_id, country in expected.items():
            with self.subTest(channel_id=channel_id):
                self.assertEqual(metadata.FORCED_COUNTRY_OVERRIDES[channel_id], country)

    def test_unresolved_multilingual_or_unknown_feeds_are_not_guessed(self):
        for channel_id in ("custom.musicreload", "custom.musictime",
                           "pickletv", "cinevaultmurder.us",
                           "custom.quranradiotvsmc"):
            with self.subTest(channel_id=channel_id):
                self.assertNotIn(channel_id, metadata.FORCED_LANGUAGE_OVERRIDES)
                self.assertNotIn(channel_id, metadata.FORCED_COUNTRY_OVERRIDES)



    def test_gemini_review_accepts_only_verified_exact_feed_metadata(self):
        expected_languages = {
            "us2000012kx": ("eng",),
            "us200001137": ("eng",),
            "espns2.sports": ("spa",),
            "nbaantenaplay.intl": ("ron",),
            "mma tv": ("eng",),
            "pickle tv": ("eng",),
            "672a67138e0fe64b11195701": ("eng",),
            "stingrayeurohits.us": ("eng",),
            "madeinbotv.it@sd": ("ita",),
            "custom.setantasportmoldova": ("und",),
            "custom.setantasportpremiumua": ("und",),
            "custom.setantasports": ("und",),
            "custom.skysportsgt": ("und",),
            "custom.eliminatoriasconcacaf": ("und",),
            "tennis tv classics": ("und",),
        }
        for channel_id, languages in expected_languages.items():
            with self.subTest(channel_id=channel_id):
                self.assertEqual(metadata.FORCED_LANGUAGE_OVERRIDES[channel_id], languages)
        self.assertEqual(metadata.FORCED_COUNTRY_OVERRIDES["unchainedtv.intl"], "US")
        self.assertEqual(metadata.FORCED_COUNTRY_OVERRIDES["stingrayeurohits.us"], "CA")

    def test_exact_feed_metadata_preserves_original_urls(self):
        playlist = (
            "#EXTM3U\n"
            '#EXTINF:-1 tvg-id="WeatherSpy.in@SD" tvg-name="WeatherSpy (India)" tvg-language="und" group-title="Documentary & Wildlife",WeatherSpy (India)\n'
            "https://example.invalid/weather.m3u8\n"
            '#EXTINF:-1 tvg-id="Channel16.il" tvg-name="Channel 16" tvg-country="BD" tvg-language="ben" group-title="International",Channel 16\n'
            "https://ch16israel-cdn.encoders.immergo.tv/2/streamPlaylist.m3u8\n"
            '#EXTINF:-1 tvg-id="GroovyTV.gr@SD" tvg-name="Groovy TV" tvg-language="und" group-title="International",Groovy TV\n'
            "http://web.onair-radio.eu:1935/groovytv/groovytv/playlist.m3u8\n"
            '#EXTINF:-1 tvg-id="Tennis TV Classics" tvg-name="Tennis TV Classics" tvg-language="und" group-title="Sports",Tennis TV Classics\n'
            "https://amg01470-amg01470c1-freelivesports-emea-9021.playouts.now.amagi.tv/ts-eu-w1-n2/playlist/amg01470-atpmediaoperationsltdfast-tennistvclassics-freelivesportsemea/playlist.m3u8\n"
            '#EXTINF:-1 tvg-id="SharjahRadioQuran.ae" tvg-name="Sharjah Radio Quran" tvg-country="SA" tvg-language="und" group-title="Religious",Sharjah Radio Quran\n'
            "https://live.kwikmotion.com/smcquranlive/quranradiolive/playlist.m3u8\n"
            '#EXTINF:-1 tvg-id="custom.highwaythruhell" tvg-name="Highway Thru Hell" tvg-language="eng" group-title="Documentary & Wildlife",Highway Thru Hell\n'
            "https://amg00627-amg00627c15-rakuten-uk-4803.playouts.now.amagi.tv/playlist.m3u8\n"
            '#EXTINF:-1 tvg-id="MetaleitorTV.us@SD" tvg-name="Metaleitor TV" tvg-language="und" group-title="International",Metaleitor TV\n'
            "https://example.invalid/metaleitor.m3u8\n"
            '#EXTINF:-1 tvg-id="BestActionTV.intl" tvg-name="Best Action TV" tvg-language="und" group-title="International",Best Action TV\n'
            "https://example.invalid/bestaction.m3u8\n"
            '#EXTINF:-1 tvg-id="RedApple21.us@SD" tvg-name="Red Apple 21" tvg-country="US" tvg-language="und" group-title="Kids",Red Apple 21\n'
            "https://example.invalid/redapple.m3u8\n"
            '#EXTINF:-1 tvg-id="custom.ranacablemusic" tvg-name="Rana Cable Music" tvg-country="IN" tvg-language="und" group-title="Indian Music",Rana Cable Music\n'
            "https://ranacable.duckdns.org/RanaCableMusic/index.m3u8\n"
            '#EXTINF:-1 tvg-id="Poker Night In America" tvg-name="Poker Night In America" tvg-country="US" tvg-language="und" group-title="Sports",Poker Night In America\n'
            "https://e8d2c508ef1e469db82ceacd3c2685bc.mediatailor.us-west-2.amazonaws.com/v1/master/ba62fe743df0fe93366eba3a257d792884136c7f/LINEAR-1068-Poker-Night-in-America-FREELIVESPORTS/mt/freelivesports/1068/hls/master/playlist.m3u8\n"
            '#EXTINF:-1 tvg-id="Vevo Pop" tvg-name="Vevo Pop Germany" tvg-country="US" tvg-language="und" group-title="International",Vevo Pop Germany\n'
            "https://amg00056-amg00056c7-rakuten-de-3245.playouts.now.amagi.tv/playlist.m3u8\n"
            '#EXTINF:-1 tvg-id="Vevo Pop" tvg-name="Vevo Pop Germany" tvg-country="US" tvg-language="und" group-title="International",Vevo Pop Germany\n'
            "https://example.invalid/other-vevo.m3u8\n"
        )
        updated, metrics = metadata.update_playlist(playlist, {})
        self.assertIn('tvg-id="WeatherSpy.in@SD" tvg-name="WeatherSpy (India)" tvg-country="IN" tvg-language="hin"', updated)
        self.assertIn('tvg-id="Channel16.il" tvg-name="Channel 16" tvg-country="IL" tvg-language="heb"', updated)
        self.assertIn('tvg-id="GroovyTV.gr@SD" tvg-name="Groovy TV" tvg-country="GR" tvg-language="ell"', updated)
        self.assertIn('tvg-id="Tennis TV Classics" tvg-name="Tennis TV Classics" tvg-country="GB" tvg-language="und"', updated)
        self.assertIn('tvg-id="SharjahRadioQuran.ae" tvg-name="Sharjah Radio Quran" tvg-country="AE" tvg-language="ara"', updated)
        self.assertIn('tvg-id="custom.highwaythruhell" tvg-name="Highway Thru Hell" tvg-country="CA" tvg-language="eng"', updated)
        self.assertIn('tvg-id="MetaleitorTV.us@SD" tvg-name="Metaleitor TV" tvg-country="US" tvg-language="spa"', updated)
        self.assertIn('tvg-id="BestActionTV.intl" tvg-name="Best Action TV" tvg-country="IN" tvg-language="eng"', updated)
        self.assertIn('tvg-id="RedApple21.us@SD" tvg-name="Red Apple 21" tvg-country="US" tvg-language="eng"', updated)
        self.assertIn('tvg-id="custom.ranacablemusic" tvg-name="Rana Cable Music" tvg-country="IN" tvg-language="ben"', updated)
        self.assertIn('tvg-id="Poker Night In America" tvg-name="Poker Night In America" tvg-country="US" tvg-language="eng"', updated)
        self.assertIn('tvg-id="Vevo Pop" tvg-name="Vevo Pop Germany" tvg-country="DE" tvg-language="deu"', updated)
        self.assertIn('tvg-id="Vevo Pop" tvg-name="Vevo Pop Germany" tvg-country="US" tvg-language="und"', updated)
        self.assertEqual(
            [line for line in playlist.splitlines() if line.startswith(("http://", "https://"))],
            [line for line in updated.splitlines() if line.startswith(("http://", "https://"))],
        )
        self.assertEqual(metrics["country_fields_filled"], 6)
        self.assertEqual(metrics["language_fields_corrected"], 10)
        self.assertEqual(metrics["country_fields_corrected"], 3)

    def test_epix_country_is_known_but_audio_language_remains_unverified(self):
        channel_id = "019de785-3bbb-7b94-89d6-5aaa3a3706aa"
        self.assertEqual(metadata.FORCED_COUNTRY_OVERRIDES[channel_id], "US")
        self.assertNotIn(channel_id, metadata.FORCED_LANGUAGE_OVERRIDES)


if __name__ == "__main__":
    unittest.main()
