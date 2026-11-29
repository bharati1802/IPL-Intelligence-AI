
import sys
from pathlib import Path
from sqlalchemy import text

# Add project root to Python path
sys.path.append(str(Path(__file__).resolve().parent.parent))

from database.db_connection import engine


# Function 1: Get Top Run Scorers
def get_top_scorers(limit):

    query = text("""
        SELECT player, runs
        FROM public.players
        ORDER BY runs DESC
        LIMIT :limit
    """)

    with engine.connect() as connection:
        result = connection.execute(
            query,
            {"limit": limit}
        )

        print("\n===== TOP RUN SCORERS =====")

        for row in result:
            print("Player:", row[0])
            print("Runs:", row[1])
            print("----------------")


# Function 2: Compare Two Players
def compare_players(player1, player2):

    query = text("""
        SELECT player, runs, batting_avg,
               batting_strike_rate, matches
        FROM public.players
        WHERE player IN (:player1, :player2)
    """)

    with engine.connect() as connection:
        result = connection.execute(
            query,
            {
                "player1": player1,
                "player2": player2
            }
        )

        print("\n===== PLAYER COMPARISON =====")

        for row in result:
            print("Player:", row[0])
            print("Runs:", row[1])
            print("Batting Average:", row[2])
            print("Strike Rate:", row[3])
            print("Matches:", row[4])
            print("----------------")


# Function Calls
if __name__ == "__main__":

    get_top_scorers(10)

    compare_players("V Kohli", "RG Sharma")
