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

    def test_legacy_discovery_queues_are_omitted_from_permanent_registry(self):
        baseline = policy.load_order()
        merged = policy.merge_order({"Indian Movies", "New Channels", "New Backups"})
        self.assertEqual(merged, baseline)
        with self.assertRaisesRegex(SystemExit, "obsolete discovery queues"):
            policy.validate_order(baseline + ["New Backups"], [])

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

    def test_permanent_contract_excludes_discovery_queue_categories(self):
        baseline = policy.load_order()
        normalized = {group.casefold() for group in baseline}
        self.assertNotIn("new channels", normalized)
        self.assertNotIn("new backups", normalized)
        validator = (ROOT / "scripts" / "validate_international_playlist.py").read_text(encoding="utf-8")
        self.assertNotIn('"New Channels", "New Backups"', validator)
        self.assertIn('"Review", "Backup"', validator)

    def test_permanent_groups_accept_new_rows_without_discovery_queues(self):
        baseline = policy.load_order()
        registry = baseline + ["Newly Approved Country"]
        present = ["Indian Movies", "Review", "Backup"]
        self.assertTrue(policy.validate_order(registry, present))

    def test_candidate_transition_rejects_reordered_rows(self):
        baseline = policy.load_order()
        header = "#EXTM3U\n#PLAYLIST-STUDIO-CATEGORIES:" + __import__("json").dumps(baseline) + "\n"
        before = header + f'#EXTINF:-1 group-title="{baseline[0]}",A\nhttps://a.example/live\n' + f'#EXTINF:-1 group-title="{baseline[1]}",B\nhttps://b.example/live\n'
        after = header + f'#EXTINF:-1 group-title="{baseline[1]}",B\nhttps://b.example/live\n' + f'#EXTINF:-1 group-title="{baseline[0]}",A\nhttps://a.example/live\n'
        with self.assertRaises(SystemExit):
            policy.validate_transition(before, after)


if __name__ == "__main__":
    unittest.main()
