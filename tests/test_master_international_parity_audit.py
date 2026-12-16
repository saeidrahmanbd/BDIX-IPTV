"""Regression tests for read-only master/International stream-parity auditing."""
import importlib.util
from pathlib import Path

MODULE_PATH = Path(__file__).resolve().parents[1] / "scripts" / "audit_master_international_parity.py"
SPEC = importlib.util.spec_from_file_location("audit_master_international_parity", MODULE_PATH)
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC and SPEC.loader
SPEC.loader.exec_module(MODULE)


def test_parity_uses_stream_url_not_epg_id_or_display_name():
    master = '''#EXTM3U
#EXTINF:-1 tvg-id="Alias.one" group-title="Bangladesh",Channel A
https://EXAMPLE.com/live/a.m3u8
'''
    international = '''#EXTM3U
#EXTINF:-1 tvg-id="Different.alias" group-title="Backup",Different Display Name
https://example.com/live/a.m3u8
'''
    result = MODULE.audit_parity(master, international)
    assert result["missing_count"] == 0
    assert result["represented_master_count"] == 1


def test_master_review_backup_and_manual_queues_are_not_required_primary_rows():
    master = '''#EXTM3U
#EXTINF:-1 group-title="Review",Review row
https://example.com/review.m3u8
#EXTINF:-1 group-title="Backup",Backup row
https://example.com/backup.m3u8
#EXTINF:-1 group-title="New Channels",Queue row
https://example.com/new.m3u8
#EXTINF:-1 group-title="New Backups",Queue backup row
https://example.com/new-backup.m3u8
'''
    result = MODULE.audit_parity(master, "#EXTM3U\n")
    assert result["master_primary_count"] == 0
    assert result["missing_count"] == 0


def test_same_stable_channel_id_with_alternate_stream_is_represented():
    master = '''#EXTM3U
#EXTINF:-1 tvg-id="Channel52.bd" group-title="Bangladesh",Channel 52
https://master.example/channel52.m3u8
'''
    international = '''#EXTM3U
#EXTINF:-1 tvg-id="Channel52.bd" group-title="Bangladesh",Channel 52
https://international.example/channel52.m3u8
'''
    result = MODULE.audit_parity(master, international)
    assert result["missing_count"] == 0
    assert result["represented_master_count"] == 1


def test_review_only_identity_does_not_satisfy_master_primary_parity():
    master = '''#EXTM3U
#EXTINF:-1 tvg-id="Example.bd" group-title="Bangladesh",Example Channel
https://master.example/live.m3u8
'''
    international = '''#EXTM3U
#EXTINF:-1 tvg-id="Example.bd" group-title="Review",Example Channel
https://review.example/live.m3u8
'''
    result = MODULE.audit_parity(master, international)
    assert result["missing_count"] == 1


def test_missing_primary_stream_is_reported_without_rewriting_or_guessing():
    master = '''#EXTM3U
#EXTINF:-1 tvg-id="missing.id" group-title="Sports",Sports Channel
https://example.com/live/SPORTS.m3u8?token=A
'''
    before = master
    result = MODULE.audit_parity(master, "#EXTM3U\n")
    assert result["missing_count"] == 1
    assert result["missing"][0]["name"] == "Sports Channel"
    assert master == before


def test_url_path_and_query_remain_case_sensitive():
    master = '''#EXTM3U
#EXTINF:-1 group-title="Bangladesh",Channel A
https://example.com/Live/A.m3u8?Token=ABC
'''
    international = '''#EXTM3U
#EXTINF:-1 group-title="Bangladesh",Channel A
https://example.com/live/a.m3u8?token=abc
'''
    assert MODULE.audit_parity(master, international)["missing_count"] == 1


def test_published_master_parity_audit_is_read_only_and_report_only():
    # The two maintained playlists have independent curation scopes. This audit
    # reports primary streams absent from International but must not force an
    # IPTV-only repair to rewrite International-Playlist.m3u.
    root = MODULE_PATH.parents[1]
    master_path = root / "IPTV-Playlist.m3u"
    international_path = root / "International-Playlist.m3u"
    if not master_path.is_file() or not international_path.is_file():
        return
    international_before = international_path.read_bytes()
    result = MODULE.audit_parity(
        master_path.read_text(encoding="utf-8-sig"),
        international_path.read_text(encoding="utf-8-sig"),
    )
    assert result["master_primary_count"] > 0
    assert result["missing_count"] == len(result["missing"])
    assert result["missing_count"] == 0, result["missing"]
    assert international_path.read_bytes() == international_before


def test_international_playlist_does_not_advertise_the_iptv_only_epg():
    root = MODULE_PATH.parents[1]
    international = (root / "International-Playlist.m3u").read_text(encoding="utf-8-sig")
    header = international.splitlines()[0]
    assert "url-tvg=" not in header
    assert "x-tvg-url=" not in header


def test_international_active_rows_have_stable_identity_mirrors():
    root = MODULE_PATH.parents[1]
    content = (root / "International-Playlist.m3u").read_text(encoding="utf-8-sig")
    excluded = {"backup", "review", "new channels", "new backups", "not playing"}
    for line in content.splitlines():
        if not line.startswith("#EXTINF:"):
            continue
        attrs = dict(__import__("re").findall(r'([\w-]+)="([^"]*)"', line))
        if attrs.get("group-title", "").casefold() in excluded:
            continue
        assert attrs.get("tvg-id"), line
        assert attrs.get("channel-id") == attrs.get("tvg-id"), line
