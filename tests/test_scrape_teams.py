import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / ".github" / "scripts"))

from scrape_teams import extract_team_names, remove_bot_teams, sort_team_names


class TestScrapeTeams(unittest.TestCase):
    def test_extracts_supported_team_name_fields(self):
        data = [
            {"name": "Club One"},
            {"teamName": "Club Two"},
            {"title": "Club Three"},
            {"label": "Club Four"},
            "Club Five",
            {"name": ""},
        ]

        self.assertEqual(
            extract_team_names(data),
            ["Club One", "Club Two", "Club Three", "Club Four", "Club Five"],
        )

    def test_removes_bot_teams_without_removing_other_names(self):
        names = ["Ampex", "Club One", "Future Bot Team"]

        self.assertEqual(
            remove_bot_teams(names, ["ampex", "Future Bot Team"]),
            ["Club One"],
        )

    def test_sorts_team_names_alphabetically_case_insensitive(self):
        self.assertEqual(
            sort_team_names(["Zonkify", "ampex", "Fujikai"]),
            ["ampex", "Fujikai", "Zonkify"],
        )


if __name__ == "__main__":
    unittest.main()
