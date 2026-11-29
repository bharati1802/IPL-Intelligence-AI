
import sys
from pathlib import Path

# Add project root to Python path
PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from mcp.server.mcpserver import MCPServer

from database.ipl_queries import (
    get_top_scorers,
    compare_players,
    get_team_stats,
    get_top_wicket_takers,
    get_season_summary
)

# Create MCP Server
mcp = MCPServer(
    name="IPL Intelligence AI",
    instructions="You are an IPL analytics server. Use the available tools to retrieve IPL statistics from the database.",
    version="1.0.0"
)

# TOOL 1: Top Run Scorers
@mcp.tool()
def top_run_scorers(limit: int = 10) -> list[dict]:
    """Get the top IPL run scorers."""

    if limit < 1 or limit > 100:
        raise ValueError("Limit must be between 1 and 100")

    return get_top_scorers(limit)

# TOOL 2: Compare Players
@mcp.tool()
def player_comparison(player1: str, player2: str) -> list[dict]:
    """Compare the batting and bowling statistics of two IPL players."""

    result = compare_players(player1, player2)

    if len(result) != 2:
        raise ValueError("One or both players were not found.")

    return result

# TOOL 3: Team Statistics
@mcp.tool()
def team_statistics(team_name: str) -> dict:
    """Get total matches, wins, losses, ties and no-results for an IPL team."""

    result = get_team_stats(team_name)

    if result is None:
        raise ValueError("Team not found.")

    return result

# TOOL 4: Top Wicket Takers
@mcp.tool()
def top_wicket_takers(limit: int = 10) -> list[dict]:
    """Get the top IPL wicket takers."""

    if limit < 1 or limit > 100:
        raise ValueError("Limit must be between 1 and 100")

    return get_top_wicket_takers(limit)

# TOOL 5: Season Summary
@mcp.tool()
def season_wise_summary() -> list[dict]:
    """Get season-wise IPL match statistics."""

    return get_season_summary()

# Run MCP Server
if __name__ == "__main__":
    mcp.run(transport="stdio")