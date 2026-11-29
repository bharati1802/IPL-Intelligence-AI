
import streamlit as st
import requests
import plotly.express as px
import pandas as pd

st.set_page_config(
    page_title="IPL Intelligence AI",
    page_icon="🏏",
    layout="wide"
)

AGENT_API_URL = "http://127.0.0.1:3000/ask"
BACKEND_URL = "http://127.0.0.1:8000"

st.title("🏏 IPL Intelligence AI")
st.caption("Your AI-powered IPL Analytics Assistant")

page = st.sidebar.radio(
    "Navigation",
    ["AI Assistant", "Dashboard"]
)

# ---------------- AI ASSISTANT ----------------

if page == "AI Assistant":

    st.subheader("💬 Ask IPL Intelligence AI")

    if "messages" not in st.session_state:
        st.session_state.messages = []

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    question = st.chat_input("Ask anything about IPL...")

    if question:

        st.session_state.messages.append({
            "role": "user",
            "content": question
        })

        with st.chat_message("user"):
            st.markdown(question)

        with st.chat_message("assistant"):

            with st.spinner("Analyzing IPL data..."):

                try:
                    response = requests.post(
                        AGENT_API_URL,
                        json={"question": question},
                        timeout=90
                    )

                    response.raise_for_status()

                    answer = response.json()["answer"]

                    st.markdown(answer)

                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": answer
                    })

                except requests.exceptions.RequestException as error:
                    st.error(f"API Connection Error: {error}")

                except (KeyError, ValueError):
                    st.error("Invalid response from Agent API.")


# ---------------- DASHBOARD ----------------

elif page == "Dashboard":

    st.header("📊 IPL Analytics Dashboard")

    # ---------------- TOP RUN SCORERS ----------------

    st.subheader("🏏 Top 5 Run Scorers")

    try:
        response = requests.get(
            f"{BACKEND_URL}/top-scorers",
            params={"limit": 5},
            timeout=15
        )

        response.raise_for_status()

        data = response.json()
        df = pd.DataFrame(data)

        if not df.empty:

            fig = px.bar(
                df,
                x="runs",
                y="player",
                orientation="h",
                text="runs",
                title="Top 5 IPL Run Scorers",
                labels={
                    "runs": "Total Runs",
                    "player": "Player"
                }
            )

            fig.update_layout(
                yaxis={"categoryorder": "total ascending"}
            )

            st.plotly_chart(fig, use_container_width=True)

            st.subheader("📋 Player Statistics")

            st.dataframe(
                df,
                use_container_width=True,
                hide_index=True
            )

        else:
            st.info("No player data available.")

    except requests.exceptions.RequestException as error:
        st.error(f"Backend API Error: {error}")

    # ---------------- TOP WICKET TAKERS ----------------

    st.divider()

    st.subheader("🎯 Top 5 Wicket Takers")

    try:
        response = requests.get(
            f"{BACKEND_URL}/top-wicket-takers",
            params={"limit": 5},
            timeout=15
        )

        response.raise_for_status()

        bowling_data = response.json()
        bowling_df = pd.DataFrame(bowling_data)

        if not bowling_df.empty:

            fig = px.bar(
                bowling_df,
                x="wickets",
                y="player",
                orientation="h",
                text="wickets",
                title="Top 5 IPL Wicket Takers",
                labels={
                    "wickets": "Total Wickets",
                    "player": "Bowler"
                }
            )

            fig.update_layout(
                yaxis={"categoryorder": "total ascending"}
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

            st.subheader("📋 Bowling Statistics")

            st.dataframe(
                bowling_df,
                use_container_width=True,
                hide_index=True
            )

        else:
            st.info("No bowling data available.")

    except requests.exceptions.RequestException as error:
        st.error(f"Bowling API Error: {error}")

    # ---------------- SEASON-WISE ANALYSIS ----------------

    st.divider()

    st.subheader("📅 Season-wise IPL Analysis")

    try:
        response = requests.get(
            f"{BACKEND_URL}/season-summary",
            timeout=15
        )

        response.raise_for_status()

        season_data = response.json()

        season_df = pd.DataFrame(season_data)

        if not season_df.empty:

            fig = px.bar(
                season_df,
                x="season",
                y=[
                    "total_matches",
                    "decided_matches",
                    "no_results"
                ],
                barmode="group",
                title="IPL Season-wise Match Analysis",
                labels={
                    "season": "IPL Season",
                    "value": "Number of Matches",
                    "variable": "Match Category"
                }
            )

            st.plotly_chart(fig, use_container_width=True)

            # -------- SEASON FILTER --------

            st.subheader("🔎 Explore Individual Season")

            selected_season = st.selectbox(
                "Select IPL Season",
                sorted(
                    season_df["season"].unique(),
                    reverse=True
                )
            )

            selected_data = season_df[
                season_df["season"] == selected_season
            ].iloc[0]

            # -------- KPI METRICS --------

            col1, col2, col3, col4 = st.columns(4)

            col1.metric(
                "Total Matches",
                int(selected_data["total_matches"])
            )

            col2.metric(
                "Decided Matches",
                int(selected_data["decided_matches"])
            )

            col3.metric(
                "No Results",
                int(selected_data["no_results"])
            )

            col4.metric(
                "Ties",
                int(selected_data["ties"])
            )

            # -------- SELECTED SEASON CHART --------

            outcome_df = pd.DataFrame({
                "Match Result": [
                    "Decided",
                    "No Results",
                    "Ties"
                ],
                "Matches": [
                    int(selected_data["decided_matches"]),
                    int(selected_data["no_results"]),
                    int(selected_data["ties"])
                ]
            })

            fig = px.bar(
                outcome_df,
                x="Match Result",
                y="Matches",
                text="Matches",
                title=f"IPL {selected_season} Match Outcomes"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        else:
            st.info("No season data available.")

    except requests.exceptions.RequestException as error:
        st.error(f"Season API Error: {error}")

    # ---------------- TEAM COMPARISON ----------------

    st.divider()

    st.subheader("⚔️ IPL Team Comparison")

    
    # ---------------- TEAM COMPARISON ----------------

    st.divider()

    st.subheader("⚔️ IPL Team Comparison")

    try:
        teams_response = requests.get(
            f"{BACKEND_URL}/teams",
            timeout=15
        )

        teams_response.raise_for_status()

        teams = teams_response.json()

        if len(teams) < 2:
            st.warning("At least two teams are required for comparison.")

        else:
            col1, col2 = st.columns(2)

            with col1:
                team1 = st.selectbox(
                    "Select First Team",
                    teams,
                    index=teams.index("Mumbai Indians")
                    if "Mumbai Indians" in teams else 0,
                    key="team1_dynamic"
                )

            with col2:
                team2 = st.selectbox(
                    "Select Second Team",
                    teams,
                    index=teams.index("Chennai Super Kings")
                    if "Chennai Super Kings" in teams else 1,
                    key="team2_dynamic"
                )

            if team1 == team2:

                st.warning("Please select two different teams.")

            else:

                response1 = requests.get(
                    f"{BACKEND_URL}/team-stats",
                    params={"team_name": team1},
                    timeout=15
                )

                response2 = requests.get(
                    f"{BACKEND_URL}/team-stats",
                    params={"team_name": team2},
                    timeout=15
                )

                response1.raise_for_status()
                response2.raise_for_status()

                team1_data = response1.json()
                team2_data = response2.json()

                comparison_df = pd.DataFrame([
                    team1_data,
                    team2_data
                ])

                comparison_df["win_percentage"] = (
                    comparison_df["wins"] /
                    comparison_df["total_matches"].replace(0, pd.NA) * 100
                ).round(2)

                st.subheader("📊 Team Statistics")

                st.dataframe(
                    comparison_df,
                    use_container_width=True,
                    hide_index=True
                )

                chart_df = comparison_df.melt(
                    id_vars=["team"],
                    value_vars=["wins", "losses"],
                    var_name="Result",
                    value_name="Matches"
                )

                fig = px.bar(
                    chart_df,
                    x="team",
                    y="Matches",
                    color="Result",
                    barmode="group",
                    text="Matches",
                    title="Team Performance Comparison",
                    labels={
                        "team": "IPL Team",
                        "Matches": "Number of Matches",
                        "Result": "Match Result"
                    }
                )

                st.plotly_chart(
                    fig,
                    use_container_width=True
                )

    except requests.exceptions.RequestException as error:
        st.error(f"Team Comparison API Error: {error}")


    col1, col2 = st.columns(2)

    with col1:
        team1 = st.selectbox(
            "Select First Team",
            teams,
            index=0,
            key="team1"
        )

    with col2:
        team2 = st.selectbox(
            "Select Second Team",
            teams,
            index=1,
            key="team2"
        )

    if team1 == team2:

        st.warning("Please select two different teams.")

    else:

        try:
            response1 = requests.get(
                f"{BACKEND_URL}/team-stats",
                params={"team_name": team1},
                timeout=15
            )

            response2 = requests.get(
                f"{BACKEND_URL}/team-stats",
                params={"team_name": team2},
                timeout=15
            )

            response1.raise_for_status()
            response2.raise_for_status()

            team1_data = response1.json()
            team2_data = response2.json()

            comparison_df = pd.DataFrame([
                team1_data,
                team2_data
            ])

            # -------- WIN PERCENTAGE --------

            comparison_df["win_percentage"] = (
                comparison_df["wins"] /
                comparison_df["total_matches"].replace(0, pd.NA) * 100
            ).round(2)

            st.subheader("📊 Team Statistics")

            st.dataframe(
                comparison_df,
                use_container_width=True,
                hide_index=True
            )

            # -------- TEAM PERFORMANCE CHART --------

            chart_df = comparison_df.melt(
                id_vars=["team"],
                value_vars=["wins", "losses"],
                var_name="Result",
                value_name="Matches"
            )

            fig = px.bar(
                chart_df,
                x="team",
                y="Matches",
                color="Result",
                barmode="group",
                text="Matches",
                title="Team Performance Comparison",
                labels={
                    "team": "IPL Team",
                    "Matches": "Number of Matches",
                    "Result": "Match Result"
                }
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        except requests.exceptions.RequestException as error:
            st.error(f"Team Comparison API Error: {error}")
