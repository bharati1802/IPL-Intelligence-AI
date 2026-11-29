import pandas as pd
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from database.db_connection import engine
# Load cleaned datasets
matches_df = pd.read_csv(
    "data/cleaned_ipl_matches.csv",
    parse_dates=["date"]
)
players_df = pd.read_csv("data/cleaned_ipl_players.csv")

# Import matches data
matches_df.to_sql(
    "matches",
    engine,
    if_exists="append",
    index=False
)

# Import players data
players_df.to_sql(
    "players",
    engine,
    if_exists="append",
    index=False
)

print("IPL data imported successfully!")
print("Matches imported:", len(matches_df))
print("Players imported:", len(players_df))