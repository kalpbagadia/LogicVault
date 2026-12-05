"""CSV leaderboard handling for LogicVault."""

import csv
from datetime import datetime
from pathlib import Path

LEADERBOARD_FILE = "leaderboard.csv"
FIELDNAMES = ["name", "escape_time", "date"]

def load_scores():
    path = Path(LEADERBOARD_FILE)
    if not path.exists():
        return []
    try:
        with path.open("r", newline="", encoding="utf-8") as file:
            return list(csv.DictReader(file))
    except (OSError, csv.Error) as error:
        print(f"Could not read leaderboard: {error}")
        return []

def save_score(player):
    scores = load_scores()
    scores.append({
        "name": player.name,
        "escape_time": str(player.escape_time),
        "date": datetime.now().strftime("%d-%m-%Y")
    })
    try:
        scores.sort(key=lambda item: int(item["escape_time"]))
        with open(LEADERBOARD_FILE, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
            writer.writeheader()
            writer.writerows(scores[:5])
        print("Your score has been added to the leaderboard.")
    except (OSError, ValueError, csv.Error) as error:
        print(f"Could not save score: {error}")

def show_leaderboard():
    scores = load_scores()
    print("\n===== LOGICVAULT LEADERBOARD =====")
    if not scores:
        print("No scores yet. Escape to set the first record!")
        return
    scores.sort(key=lambda item: int(item["escape_time"]))
    print(f"{'Rank':<6}{'Player':<22}{'Escape time':<15}{'Date'}")
    print("-" * 58)
    for rank, score in enumerate(scores[:5], start=1):
        print(f"{rank:<6}{score['name'][:20]:<22}{score['escape_time'] + ' s':<15}{score['date']}")
