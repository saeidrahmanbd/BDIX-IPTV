"""Country-independent genre precedence for the International playlist."""
import sys as _sys, pathlib as _pathlib  # playlist safety guard
_sys.path.insert(0, str(_pathlib.Path(__file__).resolve().parent)); import playlist_guard  # noqa: E402,F401
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import reorganize_international_playlist as organizer


def classify(name, country, group="International"):
    attrs = {
        "tvg-country": country,
        "tvg-id": f"custom.{name.lower().replace(' ', '')}.{country.lower()}",
        "tvg-name": name,
    }
    return organizer.classify(attrs, name, group, country)


def test_iso_country_code_group_title_is_canonicalized():
    attrs = {
        "tvg-country": "DO",
        "tvg-id": "MaimonTVCanal3.do@SD",
        "tvg-content": "Music",
    }
    assert organizer.classify(attrs, "Maimon TV Canal 3", "DO", "DO")[0] == "Dominican Republic"


def test_foreign_sports_is_quarantined_to_review():
    assert classify("ESPN", "US")[0] == "Review"


def test_foreign_kids_is_quarantined_to_review():
    assert classify("Cartoon Network", "US")[0] == "Review"


def test_foreign_documentary_is_quarantined_to_review():
    assert classify("National Geographic", "US")[0] == "Review"


def test_foreign_religious_is_quarantined_to_review():
    assert classify("Quran TV", "SA")[0] == "Review"


def test_foreign_news_is_quarantined_to_review():
    assert classify("BBC News", "GB")[0] == "Review"


def test_indian_sports_is_not_demoted_to_indian_country_group():
    assert classify("Star Sports", "IN", "Indian Entertainment")[0] == "Indian Entertainment"


def test_music_and_movie_remain_in_country_groups():
    assert classify("Classic Movies", "US")[0] == "__FOREIGN__"
    assert classify("Music Channel", "US")[0] == "__FOREIGN__"


def test_indian_news_and_all_religious_channels_are_quarantined():
    assert classify("India Today", "IN", "Indian Entertainment")[0] == "Review"
    assert classify("Islamic TV", "IN", "Religious")[0] == "Review"


def test_bangladesh_and_pakistan_keep_genre_freedom():
    assert classify("Somoy TV", "BD", "News")[0] == "Bangladesh"
    assert classify("PTV Sports", "PK", "Sports")[0] == "Sports"
def test_backup_policy_is_deferred_until_identity_resolution():
    # Backup rows are staged without promotion; the identity pass decides whether
    # to retain a valid alternate or quarantine an ineligible one in Review.
    assert organizer.classify({"tvg-country":"US","tvg-content":"Sports"},"US Sports","Backup","US")[0] == "Backup"
    assert organizer.classify({"tvg-country":"US","tvg-content":"Movies"},"US Cinema","Backup","US")[0] == "Backup"
    assert organizer.classify({"tvg-country":"IN"},"Islamic TV","Backup","IN")[0] == "Review"
    assert organizer.classify({"tvg-country":"IN","tvg-content":"Sports"},"India Sports","Backup","IN")[0] == "Backup"
