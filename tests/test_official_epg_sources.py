"""Regression tests for official Bangladesh and Pakistan schedule-page discovery."""
import sys
import unittest
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from official_epg_sources import (
    RTV_LIVE_SOURCE, RTV_LEGACY_SOURCES,
    ARY_DIGITAL_SOURCE, ARY_DIGITAL_CHANNEL_ID,
    _parse_ary_weekly_events, fetch_ary_digital_programmes,
    _RtvArticleLinkParser,
    fetch_rtv_programmes,
    _parse_rtv_daily_programmes,
    _parse_rtv_live_programmes,
    _fetch_rtv_live_programmes,
    _parse_rtv_weekly_programmes,
)


class RtvArticleLinkParserTests(unittest.TestCase):
    def parse_links(self, markup):
        parser = _RtvArticleLinkParser()
        parser.feed(markup)
        parser.close()
        return parser.links

    def test_rtv_link_parser_resolves_relative_urls_against_the_page_domain(self):
        parser = _RtvArticleLinkParser("https://rtvbd.tv/")
        parser.feed('<a href="/entertainment/rtv/403544">আরটিভিতে আজ যা দেখবেন</a>')
        parser.close()
        self.assertEqual(parser.links, ["https://rtvbd.tv/entertainment/rtv/403544"])

    def test_rtv_daily_schedule_link_with_bengali_date_in_anchor_text(self):
        links = self.parse_links(
            '<a href="/entertainment/rtv/403544">'
            'আরটিভিতে আজ (১৪ নভেম্বর) যা দেখবেন</a>'
        )
        self.assertEqual(
            links,
            ["https://rtvonline.com/entertainment/rtv/403544"],
        )

    def test_rtv_daily_schedule_link_without_parenthetical_date(self):
        links = self.parse_links(
            '<a href="/entertainment/rtv/417960">'
            'আরটিভিতে আজ যা দেখবেন</a>'
        )
        self.assertEqual(
            links,
            ["https://rtvonline.com/entertainment/rtv/417960"],
        )

    def test_rtv_daily_schedule_link_with_title_in_image_alt_text(self):
        links = self.parse_links(
            '<a href="/entertainment/rtv/403544">'
            '<img src="/media/schedule.jpg" '
            'alt="আরটিভিতে আজ (১৪ নভেম্বর) যা দেখবেন">'
            '</a>'
        )
        self.assertEqual(
            links,
            ["https://rtvonline.com/entertainment/rtv/403544"],
        )

    def test_unrelated_rtv_article_is_not_mistaken_for_a_schedule(self):
        links = self.parse_links(
            '<a href="/news/123">বাংলাদেশ-পাকিস্তানের ম্যাচসহ টিভিতে আজকের খেলা</a>'
        )
        self.assertEqual(links, [])

    def test_daily_schedule_discovered_from_current_entertainment_listing(self):
        from io import BytesIO
        from unittest.mock import patch
        from urllib.error import URLError

        listing = (
            '<a href="/entertainment/rtv/420758">'
            'আরটিভিতে আজ (১০ ডিসেম্বর) যা দেখবেন</a>'
        )
        article = """
        <p>বৃহস্পতিবার, ১০ ডিসেম্বর ২০২৬, ২৫ অগ্রহায়ণ ১৪৩৩।</p>
        <p>সকাল ৯টায় টকশো ‘আজ পত্রিকায়’।</p>
        <p>সকাল ৯টা ৪৫ মিনিটে ‘সকালের সংবাদ’।</p>
        <p>সকাল ১০টা ১০ মিনিটে বাংলা ছায়াছবি ‘প্রেমের প্রতিদান’।</p>
        <p>দুপুর ২টা ১০ মিনিটে বাংলা ছায়াছবি ‘চরম অপমান’।</p>
        <p>বিকেল ৫টা ৩০ মিনিটে নির্বাচিত ধারাবাহিক নাটক।</p>
        <p>সন্ধ্যা ৬টা ৫ মিনিটে ‘লিটল স্টার সিজন-২’।</p>
        <p>সন্ধ্যা ৬টা ৪৫ মিনিটে ‘সন্ধ্যার সংবাদ’।</p>
        <p>সন্ধ্যা ৭টা ৩০ মিনিটে ‘এই রাত তোমার আমার’।</p>
        <p>রাত ৮টায় নির্বাচিত একক নাটক ‘গোলাপজান’।</p>
        <p>রাত ৯টা ২০ মিনিটে ধারাবাহিক নাটক ‘মোস্তফা’।</p>
        <p>রাত ১০টায় ধারাবাহিক নাটক ‘এই ঘর এই সংসার’।</p>
        <p>রাত ১০টা ৪৫ মিনিটে ‘রাতের সংবাদ’।</p>
        <p>রাত ১১টা ২৫ মিনিটে লাইভ ‘মিউজিক স্টেশন’。</p>
        """
        now = datetime(2026, 12, 10, 3, 0, tzinfo=timezone.utc)
        with patch(
            "official_epg_sources.urllib.request.urlopen",
            side_effect=[
                URLError("legacy weekly schedule unavailable"),
                BytesIO(listing.encode("utf-8")),
                BytesIO(article.encode("utf-8")),
            ],
        ) as open_url:
            programmes = fetch_rtv_programmes(now)

        self.assertEqual(open_url.call_count, 3)
        self.assertEqual(
            open_url.call_args_list[1].args[0].full_url,
            "https://rtvonline.com/entertainment/rtv",
        )
        self.assertGreaterEqual(len(programmes), 8)
        self.assertTrue(all(item["channel_id"] == "RTV.bd" for item in programmes))
        self.assertTrue(all(item["stop_dt"] > item["start_dt"] for item in programmes))



class RtvWeeklyScheduleParsingTests(unittest.TestCase):
    def test_current_apex_schedule_host_is_preferred_and_consumed_first(self):
        from io import BytesIO
        from unittest.mock import patch

        self.assertEqual(
            RTV_LEGACY_SOURCES,
            ("https://rtvbd.tv/schedule.php", "https://www.rtvbd.tv/schedule.php"),
        )
        html = """
        <div>sat</div>
        <div>05:00 PM - R-Syudio</div>
        <div>06:04 PM - ASIA-WEEKLY</div>
        <div>07:35 PM - Dawater Ranna SC</div>
        <div>sun</div>
        <div>05:00 PM - Sisimpur Season-15</div>
        <div>06:00 PM - Proshno Korun</div>
        <div>07:30 PM - Dawater Ranna SC</div>
        <div>mon</div>
        <div>05:02 PM - Sisimpur Season-15</div>
        <div>06:05 PM - Proshno Korun</div>
        <div>07:30 PM - R- Investigation</div>
        <div>tue</div>
        <div>05:30 PM - Hat Bariye Dilam</div>
        <div>06:00 PM - CHINA HOUR SESAION-03</div>
        <div>07:32 PM - Xpert Chefs Studio</div>
        <div>wed</div>
        <div>05:05 PM - Okkhorer Golpo</div>
        <div>06:06 PM - CHINA-FOCUS</div>
        <div>07:30 PM - Ai Raat Tomar Amar</div>
        <div>thu</div>
        <div>05:30 PM - Krishi O Krishti</div>
        <div>06:00 PM - China Buletin</div>
        <div>07:30 PM - Music Station</div>
        <div>fri</div>
        <div>05:30 PM - Sisimpur Season-15</div>
        <div>06:00 PM - Proshno Korun</div>
        <div>07:30 PM - Ai Raat Tomar Amar</div>
        """
        now = datetime(2026, 11, 26, 3, 0, tzinfo=timezone.utc)
        with patch(
            "official_epg_sources.urllib.request.urlopen",
            return_value=BytesIO(html.encode("utf-8")),
        ) as open_url:
            programmes = fetch_rtv_programmes(now)

        self.assertEqual(open_url.call_count, 1)
        self.assertIn("https://rtvbd.tv/schedule.php", open_url.call_args.args[0].full_url)
        self.assertGreaterEqual(len(programmes), 10)
        self.assertTrue(all(item["channel_id"] == "RTV.bd" for item in programmes))

    def test_official_weekday_schedule_layout_produces_dated_programmes(self):
        html = """
        <div>sat</div>
        <div>05:00 PM - R-Syudio</div>
        <div>06:04 PM - ASIA-WEEKLY</div>
        <div>07:35 PM - Dawater Ranna SC</div>
        <div>sun</div>
        <div>05:00 PM - Sisimpur Season-15</div>
        <div>06:00 PM - Proshno Korun</div>
        <div>07:30 PM - Dawater Ranna SC</div>
        <div>mon</div>
        <div>05:02 PM - Sisimpur Season-15</div>
        <div>06:05 PM - Proshno Korun</div>
        <div>07:30 PM - R- Investigation</div>
        <div>tue</div>
        <div>05:30 PM - Hat Bariye Dilam</div>
        <div>06:00 PM - CHINA HOUR SESAION-03</div>
        <div>07:32 PM - Xpert Chefs Studio</div>
        <div>wed</div>
        <div>05:05 PM - Okkhorer Golpo</div>
        <div>06:06 PM - CHINA-FOCUS</div>
        <div>07:30 PM - Ai Raat Tomar Amar</div>
        <div>thu</div>
        <div>05:30 PM - Krishi O Krishti</div>
        <div>06:00 PM - China Buletin</div>
        <div>07:30 PM - Music Station</div>
        <div>fri</div>
        <div>05:30 PM - Sisimpur Season-15</div>
        <div>06:00 PM - Proshno Korun</div>
        <div>07:30 PM - Ai Raat Tomar Amar</div>
        """
        now = datetime(2026, 11, 26, 3, 0, tzinfo=timezone.utc)
        programmes = _parse_rtv_weekly_programmes(html, now)
        self.assertGreaterEqual(len(programmes), 10)
        self.assertTrue(all(item["channel_id"] == "RTV.bd" for item in programmes))
        self.assertTrue(all(item["stop_dt"] > item["start_dt"] for item in programmes))


class RtvLiveScheduleParsingTests(unittest.TestCase):
    def test_official_live_page_parses_explicit_english_times(self):
        html = """
        <h2>Today's show on Rtv</h2>
        <div>09:04 AM - Aj Potrikay -> Live</div>
        <div>05:00 PM - R-Syudio</div>
        <div>06:04 PM - ASIA-WEEKLY</div>
        <div>07:35 PM - Dawater Ranna SC</div>
        <div>09:20 PM - Boka Poribar -> Drama</div>
        <div>10:00 PM - Cheater And Gentleman -> Drama</div>
        <div>11:23 PM - Road to Democracy -> Talk Show</div>
        """
        now = datetime(2026, 11, 14, 3, 0, tzinfo=timezone.utc)
        programmes = _parse_rtv_live_programmes(html, now)
        self.assertEqual(RTV_LIVE_SOURCE, "https://www.rtvbd.tv/live.php")
        self.assertEqual(len(programmes), 5)
        self.assertEqual(programmes[0]["title"], "R-Syudio")
        self.assertEqual(
            programmes[0]["start_dt"],
            datetime(2026, 11, 14, 11, 0, tzinfo=timezone.utc),
        )
        self.assertEqual(
            programmes[0]["stop_dt"],
            datetime(2026, 11, 14, 12, 4, tzinfo=timezone.utc),
        )
        self.assertTrue(all(item["channel_id"] == "RTV.bd" for item in programmes))

    def test_live_page_falls_back_to_apex_host_after_www_tls_failure(self):
        from io import BytesIO
        from unittest.mock import patch
        from urllib.error import URLError

        html = """
        <h2>Today's show on Rtv</h2>
        <div>05:00 PM - R-Syudio</div>
        <div>06:04 PM - ASIA-WEEKLY</div>
        <div>07:35 PM - Dawater Ranna SC</div>
        <div>09:20 PM - Boka Poribar -> Drama</div>
        <div>10:00 PM - Cheater And Gentleman -> Drama</div>
        <div>11:23 PM - Road to Democracy -> Talk Show</div>
        """
        now = datetime(2026, 11, 14, 3, 0, tzinfo=timezone.utc)
        with patch(
            "official_epg_sources.urllib.request.urlopen",
            side_effect=[URLError("certificate verify failed"), BytesIO(html.encode("utf-8"))],
        ) as open_url:
            programmes = _fetch_rtv_live_programmes(now)
        self.assertEqual(open_url.call_count, 2)
        self.assertEqual(len(programmes), 5)
        self.assertEqual(programmes[0]["title"], "R-Syudio")

    def test_live_page_requires_the_official_today_schedule_heading(self):
        html = "<h2>Sports news</h2><div>05:00 PM - Unrelated show</div>"
        self.assertEqual(
            _parse_rtv_live_programmes(
                html, datetime(2026, 11, 14, 3, 0, tzinfo=timezone.utc)
            ),
            [],
        )


class RtvDailyScheduleParsingTests(unittest.TestCase):
    def test_bengali_minute_suffix_is_consumed_without_polluting_programme_title(self):
        schedule = """
        শনিবার, ১৪ নভেম্বর ২০২৬, ৩০ কার্তিক ১৪৩৩।
        সকাল ৯টায় লাইভ টকশো ‘আজ পত্রিকায়’।
        সকাল ৯টা ৪৫ মিনিটে ‘সকালের সংবাদ’।
        সকাল ১০টা ১০ মিনিটে বাংলা ছায়াছবি ‘স্বপ্নের পৃথিবী’।
        দুপুর ২টা ১০ মিনিটে বাংলা ছায়াছবি ‘কিলহিম’।
        বিকেল ৫টায় কৃষি বিষয়ক অনুষ্ঠান ‘কৃষি ও কৃষ্টি’।
        সন্ধ্যা ৬টা ৫মিনিটে শিশু-কিশোরদের বাংলা গানের প্রতিযোগিতামূলক আয়োজন ‘লিটল স্টার সিজন-২’।
        সন্ধ্যা ৭টা ৩০ মিনিটে ‘স্টেপ গ্ল্যামার শো’।
        রাত ৮টায় নির্বাচিত নাটক ‘খাল কেটে কুমির’।
        রাত ৯টা ২০ মিনিটে ধারাবাহিক নাটক ‘মোস্তফা’।
        রাত ১০টায় ধারাবাহিক নাটক ‘ম্যানেজ মাস্টার’।
        রাত ১০টা ৪৫ মিনিটে ‘রাতের সংবাদ’।
        রাত ১১টা ২৫ মিনিটে ‘রোড টু ডেমোক্রেসি’।
        রাত ১২টা ১৫ মিনিটে টকশো ‘মনের কথা’।
        রাত ১টায় ‘মধ্যরাতের সংবাদ’।
        """
        programmes = _parse_rtv_daily_programmes(
            schedule, datetime(2026, 11, 14, 0, 0, tzinfo=timezone.utc)
        )
        titles = [programme["title"] for programme in programmes]
        self.assertGreaterEqual(len(programmes), 8)
        self.assertIn("‘সকালের সংবাদ’", titles)
        self.assertIn("‘রাতের সংবাদ’", titles)
        self.assertTrue(all(not title.startswith("ে") for title in titles))


class AryDigitalScheduleParsingTests(unittest.TestCase):
    def sample_html(self):
        days = {
            "Monday": [
                ("9:00 AM", "11:30 AM", "Good Morning Pakistan"),
                ("7:00 PM", "8:00 PM", "Mera Ghar"),
                ("8:00 PM", "9:00 PM", "Rutba"),
                ("9:00 PM", "10:00 PM", "Lagan Lagi"),
            ],
            "Tuesday": [
                ("9:00 AM", "11:30 AM", "Good Morning Pakistan"),
                ("7:00 PM", "8:00 PM", "Mera Ghar"),
            ],
            "Wednesday": [
                ("9:00 AM", "11:30 AM", "Good Morning Pakistan"),
                ("8:00 PM", "9:00 PM", "Hey Fam"),
            ],
            "Thursday": [
                ("9:00 AM", "11:30 AM", "Good Morning Pakistan"),
                ("8:00 PM", "9:00 PM", "Hey Fam"),
            ],
            "Friday": [
                ("9:00 AM", "11:30 AM", "Good Morning Pakistan"),
                ("8:00 PM", "9:00 PM", "Dar-E-Nijaat"),
            ],
            "Saturday": [
                ("11:00 AM", "11:30 AM", "Sitaron Ki Baat Humayun Ke Saath"),
                ("6:30 PM", "7:00 PM", "Bulbulay"),
            ],
            "Sunday": [
                ("10:00 AM", "10:30 AM", "Sitaron Ki Baat Humayun Ke Saath"),
                ("8:00 PM", "9:30 PM", "Jeeto Pakistan"),
            ],
        }
        chunks = []
        for day, shows in days.items():
            chunks.append(f"<h2>{day} {len(shows)} shows</h2>")
            for start, stop, title in shows:
                chunks.append(
                    f"<div class='card'><span>{start}</span><span>{stop}</span>"
                    f"<h3>{title}</h3><p>{start} – {stop}</p><a>View Details</a></div>"
                )
        return "".join(chunks)

    def test_exact_repeated_start_end_cards_are_parsed(self):
        events = _parse_ary_weekly_events(self.sample_html())
        self.assertGreaterEqual(len(events), 12)
        monday = [item for item in events if item["weekday"] == 0]
        self.assertIn("Good Morning Pakistan", [item["title"] for item in monday])
        self.assertIn((9 * 60, 11 * 60 + 30), [
            (item["start_minutes"], item["end_minutes"]) for item in monday
        ])

    def test_compact_inline_weekday_headers_are_recognized(self):
        html = self.sample_html().replace("Monday 4 shows", "Monday4shows")
        events = _parse_ary_weekly_events(html)
        monday = [item for item in events if item["weekday"] == 0]
        self.assertGreaterEqual(len(monday), 4)
        self.assertIn("Good Morning Pakistan", [item["title"] for item in monday])

    def test_weekly_slots_expand_in_pakistan_timezone(self):
        from unittest.mock import patch
        from io import BytesIO

        now = datetime(2026, 11, 30, 0, 0, tzinfo=timezone.utc)
        with patch("official_epg_sources.urllib.request.urlopen", return_value=BytesIO(self.sample_html().encode("utf-8"))):
            programmes = fetch_ary_digital_programmes(now)
        self.assertGreaterEqual(len(programmes), 10)
        first = next(item for item in programmes if item["title"] == "Good Morning Pakistan")
        self.assertEqual(first["channel_id"], ARY_DIGITAL_CHANNEL_ID)
        self.assertEqual(first["start_dt"], datetime(2026, 11, 30, 4, 0, tzinfo=timezone.utc))
        self.assertEqual(first["stop_dt"], datetime(2026, 11, 30, 6, 30, tzinfo=timezone.utc))
        self.assertEqual(ARY_DIGITAL_SOURCE, "https://arydigital.tv/schedule/")

    def test_unlabelled_or_non_repeated_time_cards_are_not_guessed(self):
        html = "<h2>Monday 1 shows</h2><div>9:00 AM 11:30 AM Show Name</div>"
        with self.assertRaises(RuntimeError):
            _parse_ary_weekly_events(html)



if __name__ == "__main__":
    unittest.main()
