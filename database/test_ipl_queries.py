
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from database.ipl_queries import (
    get_top_scorers,
    compare_players,
    get_team_stats,
    get_top_wicket_takers,
    get_season_summary
)


# 1. Top Run Scorers
print("\n===== TOP 5 RUN SCORERS =====")

for player in get_top_scorers(5):
    print(player)


# 2. Player Comparison
print("\n===== PLAYER COMPARISON =====")

for player in compare_players("V Kohli", "RG Sharma"):
    print(player)


# 3. Team Statistics
print("\n===== TEAM STATISTICS =====")

print(get_team_stats("Mumbai Indians"))


# 4. Top Wicket Takers
print("\n===== TOP 10 WICKET TAKERS =====")

for player in get_top_wicket_takers(10):
    print(player)


# 5. Season-wise Match Summary
print("\n===== SEASON-WISE MATCH SUMMARY =====")

for season in get_season_summary():
    print(season)
