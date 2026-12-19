#!/usr/bin/env python3
"""Scrape team list from TPV Hub API endpoint."""
from pathlib import Path
import json
import urllib.request

URL = "https://tpvirtualhub.com/api/teams"
ROOT = Path(__file__).resolve().parents[2]
BOT_TEAMS_PATH = ROOT / "bot_teams_list.json"
TEAMS_PATH = ROOT / "teams_list.json"


def load_bot_teams():
    with BOT_TEAMS_PATH.open(encoding="utf-8") as file:
        bot_teams = json.load(file)
    if not isinstance(bot_teams, list) or any(
        not isinstance(team, str) for team in bot_teams
    ):
        raise ValueError(
            f"{BOT_TEAMS_PATH.name} must contain a JSON array of team names."
        )
    return bot_teams


def extract_team_names(data):
    if not isinstance(data, list):
        raise ValueError("The TPV team response must be a JSON array.")

    names = []
    for item in data:
        if isinstance(item, dict):
            name = (
                item.get("name")
                or item.get("teamName")
                or item.get("title")
                or item.get("label")
            )
            if isinstance(name, str) and name.strip():
                names.append(name.strip())
        elif isinstance(item, str) and item.strip():
            names.append(item.strip())
    return names


def remove_bot_teams(names, bot_teams):
    bot_team_keys = {team.strip().casefold() for team in bot_teams}
    return [
        name for name in names if name.strip().casefold() not in bot_team_keys
    ]


def sort_team_names(names):
    return sorted(names, key=str.casefold)


def main():
    with urllib.request.urlopen(URL, timeout=15) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    names = extract_team_names(data)
    bot_teams = load_bot_teams()
    filtered_names = sort_team_names(remove_bot_teams(names, bot_teams))

    print(f"Team names extracted: {len(names)}")
    print(f"Bot team names excluded: {len(names) - len(filtered_names)}")
    if filtered_names:
        print("Sample:", filtered_names[:10])
    with TEAMS_PATH.open("w", encoding="utf-8") as file:
        json.dump(filtered_names, file, indent=2)
    print(f"Saved to {TEAMS_PATH.name}")


if __name__ == "__main__":
    main()
