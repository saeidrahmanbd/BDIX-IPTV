import sys as _sys, pathlib as _pathlib  # playlist safety guard
_sys.path.insert(0, str(_pathlib.Path(__file__).resolve().parent)); import playlist_guard  # noqa: E402,F401
import sys
import unittest
from datetime import datetime, timezone
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from automation.engines.epg.candidate_engine import build_epg_candidate
from automation.engines.epg.alias_apply import ApprovedAlias

PLAYLIST='#EXTM3U\n#EXTINF:-1 tvg-id="target" group-title="Bangladesh",Target\nhttps://target.example/live\n'
BASE='<tv><channel id="source"><display-name>Target</display-name></channel><programme channel="source" start="20261113090000 +0600" stop="20261113100000 +0600"/></tv>'
AS_OF=datetime(2026,11,13,2,0,tzinfo=timezone.utc)

class EpgCandidateEngineTests(unittest.TestCase):
    def test_approved_alias_improves_active_channel_mapping(self):
        result=build_epg_candidate(PLAYLIST,BASE,approved_aliases=[ApprovedAlias("source","target","verified provider match",True)],as_of=AS_OF)
        self.assertTrue(result.decision.accepted)
        self.assertFalse(result.publish)
        self.assertIn('channel="target"',result.xml_text)

    def test_unapproved_alias_is_rejected(self):
        with self.assertRaisesRegex(ValueError,"explicit approval"):
            build_epg_candidate(PLAYLIST,BASE,approved_aliases=[ApprovedAlias("source","target","",False)],as_of=AS_OF)

    def test_missing_fresh_schedule_falls_back_when_source_candidate_is_stale(self):
        playlist='#EXTM3U\n#EXTINF:-1 tvg-id="a" group-title="Bangladesh",A\nhttps://a.example/a\n'
        baseline='<tv><channel id="a"/><programme channel="a" start="20261113090000 +0600" stop="20261113100000 +0600"><title>Fresh baseline</title></programme></tv>'
        candidate='<tv><channel id="a"/><programme channel="a" start="20261111090000 +0600" stop="20261111100000 +0600"/></tv>'
        result=build_epg_candidate(playlist,baseline,candidate,as_of=AS_OF)
        self.assertTrue(result.decision.accepted, result.decision.reason)
        self.assertIn("<title>Fresh baseline</title>",result.xml_text)

    def test_missing_source_schedule_restores_only_fresh_baseline_programmes(self):
        playlist='#EXTM3U\n#EXTINF:-1 tvg-id="a" group-title="Bangladesh",A\nhttps://a.example/live\n'
        baseline='<tv><channel id="a"><display-name>A</display-name></channel><programme channel="a" start="20261113090000 +0600" stop="20261113100000 +0600"><title>Fresh</title></programme></tv>'
        result=build_epg_candidate(
            playlist, baseline, '<tv/>',
            as_of=datetime(2026,11,13,2,0,tzinfo=timezone.utc),
        )
        self.assertTrue(result.decision.accepted, result.decision.reason)
        self.assertIn('channel id="a"', result.xml_text)
        self.assertIn("<title>Fresh</title>", result.xml_text)
        self.assertFalse(result.publish)

    def test_expired_baseline_schedule_is_not_resurrected(self):
        playlist='#EXTM3U\n#EXTINF:-1 tvg-id="a" group-title="Bangladesh",A\nhttps://a.example/live\n'
        baseline='<tv><channel id="a"/><programme channel="a" start="20261112090000 +0600" stop="20261112100000 +0600"><title>Expired</title></programme></tv>'
        result=build_epg_candidate(
            playlist, baseline, '<tv/>',
            as_of=datetime(2026,11,13,2,0,tzinfo=timezone.utc),
        )
        self.assertFalse(result.decision.accepted)
        self.assertNotIn("<title>Expired</title>", result.xml_text)

    def test_candidate_engine_never_publishes_and_preserves_noop_text(self):
        result=build_epg_candidate(PLAYLIST,BASE,as_of=AS_OF)
        self.assertFalse(result.publish)
        self.assertEqual(result.xml_text,BASE)
        self.assertIn("publication remains disabled",result.decision.reason)

if __name__=="__main__":
    unittest.main()


    def test_two_playlist_active_channels_retain_all_last_known_good_coverage(self):
        from automation.engines.epg.candidate_engine import restore_lost_active_coverage
        playlist = (
            '#EXTM3U\\n'
            '#EXTINF:-1 tvg-id="bd.one" group-title="Bangladesh",BD One\\nhttps://a.example/live\\n'
            '#EXTM3U\\n'
            '#EXTINF:-1 tvg-id="intl.one" group-title="India",Intl One\\nhttps://b.example/live\\n'
        )
        baseline = (
            '<tv><channel id="bd.one"/><channel id="intl.one"/>'
            '<programme channel="bd.one" start="20261114090000 +0600" stop="20261114100000 +0600"><title>BD</title></programme>'
            '<programme channel="intl.one" start="20261114090000 +0600" stop="20261114100000 +0600"><title>Intl</title></programme></tv>'
        )
        candidate = (
            '<tv><channel id="bd.one"/>'
            '<programme channel="bd.one" start="20261114090000 +0600" stop="20261114100000 +0600"><title>BD</title></programme></tv>'
        )
        result = restore_lost_active_coverage(
            playlist, baseline, candidate,
            datetime(2026, 11, 13, 2, 0, tzinfo=timezone.utc),
        )
        self.assertIn('channel id="intl.one"', result)
        self.assertIn('channel="intl.one"', result)
        from automation.engines.epg.coverage import calculate_coverage
        from automation.engines.epg.freshness import calculate_freshness
        self.assertEqual(
            calculate_coverage(playlist, baseline).mapped_ids,
            calculate_coverage(playlist, result).mapped_ids,
        )
        self.assertEqual(
            calculate_freshness(playlist, baseline, datetime(2026, 11, 13, 2, 0, tzinfo=timezone.utc)).fresh_scheduled_channel_ids,
            calculate_freshness(playlist, result, datetime(2026, 11, 13, 2, 0, tzinfo=timezone.utc)).fresh_scheduled_channel_ids,
        )
