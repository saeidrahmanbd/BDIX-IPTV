import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import international_group_order as policy


class InternationalGroupOrderTests(unittest.TestCase):
    def test_permanent_order_is_independent_and_existing_groups_are_prefix(self):
        baseline = policy.load_order()
        self.assertEqual(len(baseline), 60)
        merged = policy.merge_order(set(baseline) | {"New Country"})
        self.assertEqual(merged[:len(baseline)], baseline)
        self.assertEqual(merged[-1], "New Country")

    def test_permanent_registry_excludes_retired_discovery_queues(self):
        baseline = policy.load_order()
        retired = {"New Channels", "New Backups", "New Backup"}
        self.assertFalse(retired.intersection(baseline))
        self.assertEqual(baseline[-3:], ["Review", "Backup", "Adult"])
        source = (ROOT / "scripts" / "discover_international_channels.py").read_text(encoding="utf-8")
        self.assertNotIn('target="New Channels"', source)
        self.assertNotIn('target="New Backups"', source)
        self.assertIn('target="Backup"', source)
        self.assertIn("primary_target(base,code,country_groups)", source)

    def test_new_primary_and_alternate_destinations_are_permanent_groups(self):
        import discover_international_channels as discovery
        self.assertEqual(discovery.primary_target("International Movies", "RO", set()), "International")
        self.assertEqual(discovery.primary_target("International Movies", "RO", {"RO"}), "Romania")
        self.assertEqual(discovery.primary_target("Indian Movies", "IN", set()), "Indian Movies")
        self.assertEqual(discovery.primary_target("Bangladesh", "BD", set()), "Bangladesh")
        self.assertEqual(discovery.primary_target("Pakistani", "PK", set()), "International")
        self.assertEqual(discovery.primary_target("Pakistani", "PK", {"PK"}), "Pakistani")

    def test_rejects_reordered_or_renamed_permanent_groups(self):
        baseline = policy.load_order()
        changed = list(baseline)
        changed[0], changed[1] = changed[1], changed[0]
        with self.assertRaises(SystemExit):
            policy.validate_order(changed, [])

    def test_rejects_missing_permanent_group(self):
        baseline = policy.load_order()
        with self.assertRaises(SystemExit):
            policy.validate_order(baseline[1:], [])

    def test_accepts_existing_registry_with_appended_new_groups(self):
        baseline = policy.load_order()
        registry = baseline + ["Newly Approved Country"]
        present = [baseline[0], baseline[3], "Newly Approved Country"]
        self.assertTrue(policy.validate_order(registry, present))

    def test_dominican_republic_has_no_stale_iso_code_category(self):
        playlist = (ROOT / "International-Playlist.m3u").read_text(encoding="utf-8")
        registry_line = next(
            line for line in playlist.splitlines()
            if line.startswith("#PLAYLIST-STUDIO-CATEGORIES:")
        )
        registry = json.loads(registry_line.split(":", 1)[1])
        self.assertIn("Dominican Republic", registry)
        self.assertNotIn("DO", registry)
        self.assertIn('group-title="Dominican Republic"', playlist)
        self.assertNotIn('group-title="DO"', playlist)

    def test_review_quarantine_entries_remain_in_the_international_playlist_contract(self):
        playlist = (ROOT / "International-Playlist.m3u").read_text(encoding="utf-8")
        registry_line = next(
            line for line in playlist.splitlines()
            if line.startswith("#PLAYLIST-STUDIO-CATEGORIES:")
        )
        registry = json.loads(registry_line.split(":", 1)[1])
        self.assertIn("Review", registry)
        self.assertIn('group-title="Review"', playlist)
        self.assertNotIn('group-title="Not Playing"', playlist)

    def test_candidate_transition_preserves_registry_and_row_order(self):
        baseline = policy.load_order()
        before = "#EXTM3U\n#PLAYLIST-STUDIO-CATEGORIES:" + __import__("json").dumps(baseline) + "\n"
        before += f'#EXTINF:-1 group-title="{baseline[0]}",A\nhttps://a.example/live\n'
        before += f'#EXTINF:-1 group-title="{baseline[1]}",B\nhttps://b.example/live\n'
        after_registry = baseline + ["New Country"]
        after = "#EXTM3U\n#PLAYLIST-STUDIO-CATEGORIES:" + __import__("json").dumps(after_registry) + "\n"
        after += f'#EXTINF:-1 group-title="{baseline[0]}",A\nhttps://a.example/live\n'
        after += f'#EXTINF:-1 group-title="{baseline[1]}",B\nhttps://b.example/live\n'
        after += '#EXTINF:-1 group-title="New Country",C\nhttps://c.example/live\n'
        self.assertTrue(policy.validate_transition(before, after))

    def test_configured_not_playing_title_is_not_rejected_as_a_legacy_group(self):
        from pathlib import Path
        import ast
        config = json.loads((ROOT / "config" / "international-group-order.json").read_text(encoding="utf-8"))
        self.assertNotIn("Not Playing", config["groups"])
        tree = ast.parse((ROOT / "scripts" / "validate_international_playlist.py").read_text(encoding="utf-8"))
        forbidden = next(
            ast.literal_eval(node.value)
            for node in tree.body
            if isinstance(node, ast.Assign)
            and any(isinstance(target, ast.Name) and target.id == "FORBIDDEN" for target in node.targets)
        )
        self.assertNotIn("not playing", forbidden)

    def test_candidate_transition_rejects_reordered_rows(self):
        baseline = policy.load_order()
        header = "#EXTM3U\n#PLAYLIST-STUDIO-CATEGORIES:" + __import__("json").dumps(baseline) + "\n"
        before = header + f'#EXTINF:-1 group-title="{baseline[0]}",A\nhttps://a.example/live\n' + f'#EXTINF:-1 group-title="{baseline[1]}",B\nhttps://b.example/live\n'
        after = header + f'#EXTINF:-1 group-title="{baseline[1]}",B\nhttps://b.example/live\n' + f'#EXTINF:-1 group-title="{baseline[0]}",A\nhttps://a.example/live\n'
        with self.assertRaises(SystemExit):
            policy.validate_transition(before, after)


if __name__ == "__main__":
    unittest.main()
