
import sys
from pathlib import Path

from fastapi import FastAPI, HTTPException

# Add project root to Python path
sys.path.append(str(Path(__file__).resolve().parent.parent))

from database.ipl_queries import (
    get_top_scorers,
    compare_players,
    get_team_stats,
    get_top_wicket_takers,
    get_season_summary,
    get_all_teams
)

# Create FastAPI application
app = FastAPI(
    title="IPL Intelligence AI",
    description="IPL Analytics API",
    version="1.0.0"
)

# Home endpoint
@app.get("/")
def home():
    return {
        "message": "Welcome to IPL Intelligence AI API",
        "status": "Running"
    }

# 1. Top Run Scorers
@app.get("/top-scorers")
def top_scorers(limit: int = 10):

    if limit < 1 or limit > 100:
        raise HTTPException(
            status_code=400,
            detail="Limit must be between 1 and 100"
        )

    return get_top_scorers(limit)

# 2. Compare Players
@app.get("/compare-players")
def player_comparison(player1: str, player2: str):

    result = compare_players(player1, player2)

    if len(result) != 2:
        raise HTTPException(
            status_code=404,
            detail="One or both players not found"
        )

    return result

# 3. Get All IPL Teams
@app.get("/teams")
def all_teams():

    return get_all_teams()

# 4. Team Statistics
@app.get("/team-stats")
def team_statistics(team_name: str):

    result = get_team_stats(team_name)

    if result is None:
        raise HTTPException(
            status_code=404,
            detail="Team not found"
        )

    return result

# 5. Top Wicket Takers
@app.get("/top-wicket-takers")
def top_wicket_takers(limit: int = 10):

    if limit < 1 or limit > 100:
        raise HTTPException(
            status_code=400,
            detail="Limit must be between 1 and 100"
        )

    return get_top_wicket_takers(limit)

# 6. Season Summary
@app.get("/season-summary")
def season_summary():

    return get_season_summary()