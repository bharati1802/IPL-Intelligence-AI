
import os
import requests
import streamlit as st
import plotly.express as px
import pandas as pd


# =====================================================
# PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="IPL Intelligence AI",
    page_icon="🏏",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =====================================================
# API CONFIGURATION
# =====================================================

AGENT_API_URL = os.getenv(
    "AGENT_API_URL",
    "http://127.0.0.1:3000"
).rstrip("/") + "/ask"

BACKEND_URL = os.getenv(
    "BACKEND_URL",
    "http://127.0.0.1:8000"
).rstrip("/")


# =====================================================
# PROFESSIONAL UI STYLING
# =====================================================

st.markdown("""
<style>

/* Main application */
.stApp {
    background: linear-gradient(135deg, #07152e 0%, #0b1d3b 55%, #10264a 100%);
    color: #f1f5ff;
}

/* Main content spacing */
.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
    max-width: 1600px;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #06142c 0%, #0b2450 100%);
    border-right: 1px solid #193c70;
}

[data-testid="stSidebar"] * {
    color: #eaf2ff;
}

/* Sidebar radio */
[data-testid="stSidebar"] .stRadio label {
    font-weight: 600;
    padding: 5px 0;
}

/* Headings */
h1, h2, h3 {
    color: #f4f7ff !important;
    font-weight: 750 !important;
}

p, label {
    color: #c6d5ee;
}

/* Hero section */
.hero {
    background: linear-gradient(110deg, #092b62, #0755a8, #123d79);
    border: 1px solid #2875cb;
    border-radius: 18px;
    padding: 28px 32px;
    margin-bottom: 24px;
    box-shadow: 0 8px 28px rgba(0, 0, 0, 0.25);
}

.hero h1 {
    font-size: 34px;
    margin-bottom: 6px;
}

.hero p {
    font-size: 16px;
    color: #d6e8ff;
    margin-bottom: 0;
}

/* KPI cards */
.kpi-card {
    background: linear-gradient(145deg, #102b52, #153968);
    border: 1px solid #28558d;
    border-radius: 15px;
    padding: 20px;
    min-height: 115px;
    box-shadow: 0 5px 18px rgba(0, 0, 0, 0.18);
}

.kpi-label {
    color: #b9cdea;
    font-size: 14px;
    font-weight: 600;
}

.kpi-value {
    color: #ffffff;
    font-size: 29px;
    font-weight: 800;
    margin-top: 8px;
}

.kpi-icon {
    font-size: 24px;
}

/* Section cards */
.section-card {
    background: #102746;
    border: 1px solid #25466e;
    border-radius: 16px;
    padding: 18px;
    margin-bottom: 15px;
}

/* Chat message styling */
[data-testid="stChatMessage"] {
    background: #102b50;
    border: 1px solid #294e7c;
    border-radius: 14px;
    padding: 12px;
    margin-bottom: 12px;
}

/* Chat input */
[data-testid="stChatInput"] {
    border: 1px solid #3973b5;
    border-radius: 14px;
}

/* Buttons */
.stButton button {
    background: linear-gradient(90deg, #1265d8, #2688ff);
    color: white;
    border: none;
    border-radius: 10px;
    font-weight: 650;
    transition: 0.2s;
}

.stButton button:hover {
    background: linear-gradient(90deg, #247ce8, #48a0ff);
    color: white;
    border: none;
}

/* Select boxes */
.stSelectbox div[data-baseweb="select"] > div {
    background-color: #142f52;
    border-color: #315b8c;
    color: white;
}

/* Dataframes */
[data-testid="stDataFrame"] {
    border: 1px solid #294c75;
    border-radius: 12px;
}

/* Dividers */
hr {
    border-color: #29476c;
}

/* Captions */
.stCaption {
    color: #a9bfdd;
}

/* Hide Streamlit footer */
footer {
    visibility: hidden;
}

/* Responsive adjustments */
@media (max-width: 768px) {
    .hero {
        padding: 20px;
    }

    .hero h1 {
        font-size: 25px;
    }

    .kpi-value {
        font-size: 23px;
    }
}

</style>
""", unsafe_allow_html=True)


# =====================================================
# HELPER FUNCTIONS
# =====================================================

def api_get(endpoint, params=None, timeout=20):
    """Fetch data from FastAPI backend."""
    response = requests.get(
        f"{BACKEND_URL}/{endpoint.lstrip('/')}",
        params=params,
        timeout=timeout
    )
    response.raise_for_status()
    return response.json()


def format_number(value):
    """Format numeric values with commas."""
    try:
        return f"{int(value):,}"
    except (ValueError, TypeError):
        return str(value)


def style_chart(fig, height=350):
    """Apply consistent dark dashboard styling."""
    fig.update_layout(
        template="plotly_dark",
        height=height,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(
            family="Arial",
            color="#eaf2ff",
            size=12
        ),
        title_font=dict(
            size=17,
            color="#ffffff"
        ),
        margin=dict(l=15, r=15, t=55, b=25),
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="right",
            x=1
        )
    )

    fig.update_xaxes(
        gridcolor="#294466",
        zerolinecolor="#294466"
    )

    fig.update_yaxes(
        gridcolor="#294466",
        zerolinecolor="#294466"
    )

    return fig


def show_kpi(label, value, icon):
    """Display a dashboard KPI card."""
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-icon">{icon}</div>
        <div class="kpi-label">{label}</div>
        <div class="kpi-value">{value}</div>
    </div>
    """, unsafe_allow_html=True)


# =====================================================
# SIDEBAR NAVIGATION
# =====================================================

with st.sidebar:

    st.markdown("""
    <div style="text-align:center; padding:15px 5px 25px 5px;">
        <div style="font-size:48px;">🏆</div>
        <h2 style="margin:0; font-size:23px;">IPL Intelligence AI</h2>
        <p style="font-size:12px; color:#9dbce8;">
            Explore • Analyze • Discover
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.divider()

    page = st.radio(
        "NAVIGATION",
        [
            "Dashboard",
            "AI Assistant"
        ],
        index=0
    )

    st.divider()

    st.markdown("### 📊 Analytics")

    st.markdown("""
    <div style="font-size:14px; line-height:2.5; color:#c8dcf7;">
        🏏 Top Run Scorers<br>
        🎯 Top Wicket Takers<br>
        🏆 Team Statistics<br>
        📅 Season Summary<br>
        ⚔️ Player Comparison
    </div>
    """, unsafe_allow_html=True)

    st.divider()

    st.caption("IPL Dataset: 2022–2026")
    st.caption("Powered by Gemini + LangGraph")


# =====================================================
# APPLICATION HEADER
# =====================================================

st.markdown("""
<div class="hero">
    <h1>🏏 IPL Intelligence AI</h1>
    <p>Your AI-Powered IPL Analytics Assistant</p>
</div>
""", unsafe_allow_html=True)


# =====================================================
# AI ASSISTANT
# =====================================================

if page == "AI Assistant":

    st.subheader("🤖 Ask IPL Intelligence AI")

    st.caption(
        "Ask questions about IPL players, teams, matches and seasons."
    )

    if "messages" not in st.session_state:
        st.session_state.messages = []

    # Suggested questions
    st.markdown("### 💡 Try asking")

    suggestions = [
        "Who are the top 5 run scorers?",
        "Who are the top 5 wicket takers?",
        "Show MI team statistics.",
        "Compare V Kohli and RG Sharma.",
        "Give me the season-wise match summary."
    ]

    suggestion_cols = st.columns(2)

    for index, suggestion in enumerate(suggestions):
        with suggestion_cols[index % 2]:
            if st.button(
                suggestion,
                key=f"suggestion_{index}",
                use_container_width=True
            ):
                st.session_state.pending_question = suggestion

    st.divider()

    # Display chat history
    for message in st.session_state.messages:

        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    question = st.chat_input("Ask anything about IPL...")

    if "pending_question" in st.session_state:
        question = st.session_state.pop("pending_question")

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

                    result = response.json()
                    answer = result.get("answer")

                    if not answer:
                        st.error("Agent API returned an empty answer.")

                    else:
                        st.markdown(answer)

                        st.session_state.messages.append({
                            "role": "assistant",
                            "content": answer
                        })

                except requests.exceptions.Timeout:
                    st.error(
                        "The AI Agent took too long to respond. "
                        "Please try again."
                    )

                except requests.exceptions.RequestException as error:
                    st.error(f"Agent API Connection Error: {error}")

                except (KeyError, ValueError):
                    st.error("Invalid response from Agent API.")

    if st.session_state.messages:

        if st.button("🗑️ Clear Conversation"):
            st.session_state.messages = []
            st.rerun()


# =====================================================
# DASHBOARD
# =====================================================

elif page == "Dashboard":

    st.subheader("📊 IPL Analytics Dashboard")

    st.caption(
        "Explore player performance, team statistics and season trends."
    )

    # -------------------------------------------------
    # FETCH DASHBOARD DATA
    # -------------------------------------------------

    top_scorers = []
    wicket_takers = []
    season_data = []
    teams = []

    errors = []

    try:
        top_scorers = api_get(
            "top-scorers",
            params={"limit": 5}
        )
    except requests.exceptions.RequestException as error:
        errors.append(f"Top Scorers API: {error}")

    try:
        wicket_takers = api_get(
            "top-wicket-takers",
            params={"limit": 5}
        )
    except requests.exceptions.RequestException as error:
        errors.append(f"Wicket Takers API: {error}")

    try:
        season_data = api_get("season-summary")
    except requests.exceptions.RequestException as error:
        errors.append(f"Season Summary API: {error}")

    try:
        teams = api_get("teams")
    except requests.exceptions.RequestException as error:
        errors.append(f"Teams API: {error}")

    for error in errors:
        st.warning(error)

    # -------------------------------------------------
    # PREPARE DATAFRAMES
    # -------------------------------------------------

    run_df = pd.DataFrame(top_scorers)
    wicket_df = pd.DataFrame(wicket_takers)
    season_df = pd.DataFrame(season_data)

    # -------------------------------------------------
    # KPI CARDS
    # -------------------------------------------------

    total_seasons = (
        season_df["season"].nunique()
        if not season_df.empty and "season" in season_df.columns
        else 0
    )

    total_matches = (
        season_df["total_matches"].sum()
        if not season_df.empty and "total_matches" in season_df.columns
        else 0
    )

    total_teams = len(teams) if isinstance(teams, list) else 0

    highest_runs = (
        run_df["runs"].max()
        if not run_df.empty and "runs" in run_df.columns
        else 0
    )

    kpi1, kpi2, kpi3, kpi4 = st.columns(4)

    with kpi1:
        show_kpi(
            "Seasons Covered",
            format_number(total_seasons),
            "🏆"
        )

    with kpi2:
        show_kpi(
            "Total Matches",
            format_number(total_matches),
            "🏏"
        )

    with kpi3:
        show_kpi(
            "Teams",
            format_number(total_teams),
            "👥"
        )

    with kpi4:
        show_kpi(
            "Highest Runs (Top 5)",
            format_number(highest_runs),
            "🔥"
        )

    st.markdown("---")

    # -------------------------------------------------
    # TOP RUN SCORERS
    # -------------------------------------------------

    st.subheader("🏏 Top 5 Run Scorers")

    if not run_df.empty:

        col1, col2 = st.columns([1.4, 1])

        with col1:

            fig = px.bar(
                run_df.sort_values("runs", ascending=True),
                x="runs",
                y="player",
                orientation="h",
                text="runs",
                color="runs",
                color_continuous_scale=[
                    "#1473e6",
                    "#36a3ff"
                ],
                labels={
                    "runs": "Total Runs",
                    "player": "Player"
                }
            )

            fig.update_traces(
                texttemplate="%{text:,.0f}",
                textposition="outside",
                cliponaxis=False
            )

            fig.update_layout(
                coloraxis_showscale=False,
                yaxis_title="",
                xaxis_title="Total Runs"
            )

            st.plotly_chart(
                style_chart(fig, 350),
                width="stretch"
            )

        with col2:

            st.markdown("#### 📋 Player Statistics")

            st.dataframe(
                run_df,
                width="stretch",
                hide_index=True
            )

    else:
        st.info("Top run scorers data is currently unavailable.")

    st.markdown("---")

    # -------------------------------------------------
    # TOP WICKET TAKERS
    # -------------------------------------------------

    st.subheader("🎯 Top 5 Wicket Takers")

    if not wicket_df.empty:

        col1, col2 = st.columns([1.4, 1])

        with col1:

            fig = px.bar(
                wicket_df.sort_values("wickets", ascending=True),
                x="wickets",
                y="player",
                orientation="h",
                text="wickets",
                color="wickets",
                color_continuous_scale=[
                    "#5544d9",
                    "#9a72ff"
                ],
                labels={
                    "wickets": "Total Wickets",
                    "player": "Player"
                }
            )

            fig.update_traces(
                textposition="outside",
                cliponaxis=False
            )

            fig.update_layout(
                coloraxis_showscale=False,
                yaxis_title="",
                xaxis_title="Total Wickets"
            )

            st.plotly_chart(
                style_chart(fig, 350),
                width="stretch"
            )

        with col2:

            st.markdown("#### 📋 Bowling Statistics")

            st.dataframe(
                wicket_df,
                width="stretch",
                hide_index=True
            )

    else:
        st.info("Wicket takers data is currently unavailable.")

    st.markdown("---")

    # -------------------------------------------------
    # SEASON-WISE ANALYSIS
    # -------------------------------------------------

    st.subheader("📅 Season-wise IPL Analysis")

    if not season_df.empty:

        required_columns = {
            "season",
            "total_matches",
            "decided_matches",
            "no_results",
            "ties"
        }

        if required_columns.issubset(season_df.columns):

            fig = px.bar(
                season_df,
                x="season",
                y=[
                    "total_matches",
                    "decided_matches",
                    "no_results"
                ],
                barmode="group",
                color_discrete_sequence=[
                    "#2388ff",
                    "#24c5b8",
                    "#a17aff"
                ],
                labels={
                    "season": "IPL Season",
                    "value": "Number of Matches",
                    "variable": "Match Category"
                }
            )

            st.plotly_chart(
                style_chart(fig, 380),
                width="stretch"
            )

            st.markdown("#### 🔎 Explore Individual Season")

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

            c1, c2, c3, c4 = st.columns(4)

            with c1:
                show_kpi(
                    "Total Matches",
                    format_number(selected_data["total_matches"]),
                    "🏏"
                )

            with c2:
                show_kpi(
                    "Decided Matches",
                    format_number(selected_data["decided_matches"]),
                    "✅"
                )

            with c3:
                show_kpi(
                    "No Results",
                    format_number(selected_data["no_results"]),
                    "🌧️"
                )

            with c4:
                show_kpi(
                    "Ties",
                    format_number(selected_data["ties"]),
                    "🤝"
                )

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

            fig = px.pie(
                outcome_df,
                names="Match Result",
                values="Matches",
                hole=0.55,
                color_discrete_sequence=[
                    "#2388ff",
                    "#a17aff",
                    "#24c5b8"
                ]
            )

            fig.update_traces(
                textposition="inside",
                textinfo="label+value"
            )

            st.plotly_chart(
                style_chart(fig, 350),
                width="stretch"
            )

        else:
            st.warning(
                "Season API returned an unexpected data structure."
            )

    else:
        st.info("Season data is currently unavailable.")

    st.markdown("---")

    # -------------------------------------------------
    # TEAM COMPARISON
    # -------------------------------------------------

    st.subheader("⚔️ IPL Team Comparison")

    if isinstance(teams, list) and len(teams) >= 2:

        col1, col2 = st.columns(2)

        with col1:
            team1 = st.selectbox(
                "Select First Team",
                teams,
                index=(
                    teams.index("Mumbai Indians")
                    if "Mumbai Indians" in teams
                    else 0
                ),
                key="team1_dynamic"
            )

        with col2:
            team2 = st.selectbox(
                "Select Second Team",
                teams,
                index=(
                    teams.index("Chennai Super Kings")
                    if "Chennai Super Kings" in teams
                    else 1
                ),
                key="team2_dynamic"
            )

        if team1 == team2:

            st.warning("Please select two different teams.")

        else:

            try:
                response1 = api_get(
                    "team-stats",
                    params={"team_name": team1}
                )

                response2 = api_get(
                    "team-stats",
                    params={"team_name": team2}
                )

                comparison_df = pd.DataFrame([
                    response1,
                    response2
                ])

                comparison_df["win_percentage"] = (
                    comparison_df["wins"]
                    / comparison_df["total_matches"].replace(0, pd.NA)
                    * 100
                ).round(2)

                st.markdown("#### 📊 Team Performance")

                st.dataframe(
                    comparison_df,
                    width="stretch",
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
                    color_discrete_sequence=[
                        "#2388ff",
                        "#9a72ff"
                    ],
                    labels={
                        "team": "IPL Team",
                        "Matches": "Number of Matches",
                        "Result": "Match Result"
                    }
                )

                st.plotly_chart(
                    style_chart(fig, 350),
                    width="stretch"
                )

            except requests.exceptions.RequestException as error:
                st.error(f"Team Comparison API Error: {error}")

            except (KeyError, ValueError) as error:
                st.error(
                    f"Unexpected team statistics response: {error}"
                )

    else:
        st.info("Team information is currently unavailable.")


# =====================================================
# FOOTER
# =====================================================

st.markdown("---")

st.markdown("""
<div style="text-align:center; color:#91acd1; padding:10px;">
    🏏 <b>IPL Intelligence AI</b><br>
    <small>Powered by Agentic AI • MCP • LangGraph • Google Gemini</small>
</div>
""", unsafe_allow_html=True)
