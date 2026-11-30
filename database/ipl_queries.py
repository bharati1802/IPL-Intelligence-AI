
from sqlalchemy import text
from database.db_connection import engine


# 1. Get Top Run Scorers
# 1. Get Top Run Scorers
def get_top_scorers(limit=10):

    if not 1 <= limit <= 100:
        raise ValueError("Limit must be between 1 and 100")

    query = text("""
        SELECT player, runs, matches,
               batting_avg, batting_strike_rate
        FROM public.players
        ORDER BY runs DESC
        LIMIT :limit
    """)

    with engine.connect() as connection:
        result = connection.execute(query, {"limit": limit})
        return [dict(row._mapping) for row in result]


# 2. Compare Two Players
def compare_players(player1, player2):

    query = text("""
        SELECT player, runs, batting_avg,
               batting_strike_rate, matches, wickets
        FROM public.players
        WHERE player IN (:player1, :player2)
        ORDER BY CASE
            WHEN player = :player1 THEN 1
            WHEN player = :player2 THEN 2
        END
    """)

    with engine.connect() as connection:
        result = connection.execute(
            query,
            {
                "player1": player1,
                "player2": player2
            }
        )

        return [dict(row._mapping) for row in result]


# 3. Get Team Statistics
def get_team_stats(team_name):

    # Normalize old RCB name
    if team_name in [
        "Royal Challengers Bangalore",
        "Royal Challengers Bengaluru"
    ]:
        team_name = "Royal Challengers Bengaluru"

    query = text("""
        SELECT
            COUNT(*) AS total_matches,

            COUNT(*) FILTER (
                WHERE
                    CASE
                        WHEN winner IN (
                            'Royal Challengers Bangalore',
                            'Royal Challengers Bengaluru'
                        )
                        THEN 'Royal Challengers Bengaluru'
                        ELSE winner
                    END = :team_name
                AND COALESCE(result_type, '') NOT ILIKE '%tie%'
            ) AS wins,

            COUNT(*) FILTER (
                WHERE winner IS NOT NULL
                AND
                    CASE
                        WHEN winner IN (
                            'Royal Challengers Bangalore',
                            'Royal Challengers Bengaluru'
                        )
                        THEN 'Royal Challengers Bengaluru'
                        ELSE winner
                    END != :team_name
                AND COALESCE(result_type, '') NOT ILIKE '%tie%'
            ) AS losses,

            COUNT(*) FILTER (
                WHERE COALESCE(result_type, '') ILIKE '%tie%'
            ) AS ties,

            COUNT(*) FILTER (
                WHERE winner IS NULL
                AND COALESCE(result_type, '') NOT ILIKE '%tie%'
            ) AS no_results

        FROM public.matches

        WHERE
            CASE
                WHEN team1 IN (
                    'Royal Challengers Bangalore',
                    'Royal Challengers Bengaluru'
                )
                THEN 'Royal Challengers Bengaluru'
                ELSE team1
            END = :team_name

            OR

            CASE
                WHEN team2 IN (
                    'Royal Challengers Bangalore',
                    'Royal Challengers Bengaluru'
                )
                THEN 'Royal Challengers Bengaluru'
                ELSE team2
            END = :team_name
    """)

    with engine.connect() as connection:

        result = connection.execute(
            query,
            {"team_name": team_name}
        )

        row = result.fetchone()

        if row is None or row[0] == 0:
            return None

        return {
            "team": team_name,
            "total_matches": row[0],
            "wins": row[1],
            "losses": row[2],
            "ties": row[3],
            "no_results": row[4]
        }



# 4. Get Top Wicket Takers
def get_top_wicket_takers(limit=10):

    if not 1 <= limit <= 100:
        raise ValueError("Limit must be between 1 and 100")

    query = text("""
        SELECT player, wickets, matches,
               bowling_economy, bowling_avg,
               bowling_strike_rate
        FROM public.players
        WHERE wickets > 0
        ORDER BY wickets DESC
        LIMIT :limit
    """)

    with engine.connect() as connection:
        result = connection.execute(query, {"limit": limit})
        return [dict(row._mapping) for row in result]



# 5. Get Season-wise Match Summary
def get_season_summary():

    query = text("""
        SELECT
            season,
            COUNT(*) AS total_matches,

            COUNT(*) FILTER (
                WHERE winner IS NOT NULL
            ) AS decided_matches,

            COUNT(*) FILTER (
                WHERE winner IS NULL
                AND COALESCE(result_type, '') NOT ILIKE '%tie%'
            ) AS no_results,

            COUNT(*) FILTER (
                WHERE COALESCE(result_type, '') ILIKE '%tie%'
            ) AS ties

        FROM public.matches
        GROUP BY season
        ORDER BY season
    """)

    with engine.connect() as connection:
        result = connection.execute(query)
        return [dict(row._mapping) for row in result]


# 6. Get All IPL Teams
def get_all_teams():

    query = text("""
        SELECT DISTINCT team_name
        FROM (
            SELECT
                CASE
                    WHEN team1 IN (
                        'Royal Challengers Bangalore',
                        'Royal Challengers Bengaluru'
                    )
                    THEN 'Royal Challengers Bengaluru'
                    ELSE team1
                END AS team_name
            FROM public.matches

            UNION

            SELECT
                CASE
                    WHEN team2 IN (
                        'Royal Challengers Bangalore',
                        'Royal Challengers Bengaluru'
                    )
                    THEN 'Royal Challengers Bengaluru'
                    ELSE team2
                END AS team_name
            FROM public.matches
        ) AS teams

        WHERE team_name IS NOT NULL
        ORDER BY team_name
    """)

    with engine.connect() as connection:
        result = connection.execute(query)
        return [row[0] for row in result]
