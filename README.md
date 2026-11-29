# 🏏 IPL Intelligence AI

An AI-powered IPL analytics assistant built using **Agentic AI, MCP, LangGraph, FastAPI, PostgreSQL, and Streamlit**.

## 📌 Project Overview

IPL Intelligence AI is an interactive analytics platform that allows users to explore IPL statistics through a conversational AI assistant and an interactive dashboard.

The AI agent understands user questions, selects appropriate MCP tools, retrieves statistics from a PostgreSQL database through FastAPI, and generates responses using Google Gemini.

## 🚀 Key Features

- Top IPL Run Scorers
- Top IPL Wicket Takers
- Player Comparison
- Team Statistics
- Season-wise Match Summary
- AI-powered conversational interface
- Interactive IPL Analytics Dashboard
- Dynamic database queries

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend and data processing |
| PostgreSQL | Database |
| FastAPI | REST API |
| Node.js | MCP server and AI agent |
| Model Context Protocol (MCP) | Tool integration |
| LangGraph | Agent workflow |
| Google Gemini | LLM |
| Streamlit | Frontend |
| Pandas | Data processing |
| Plotly | Data visualization |
| SQLAlchemy | Database connectivity |

## 🏗️ Architecture

User → Streamlit Frontend → LangGraph Agent → Gemini

LangGraph Agent → MCP Adapter → MCP Server → FastAPI → PostgreSQL

The retrieved database results are passed back to the AI agent to generate the final response.

## 📂 Project Structure


IPL_Intelligence_AI/
│
├── agent/
│   ├── agent.js
│   └── server.js
│
├── backend/
│   └── main.py
│
├── data/
│   ├── class_ipl_22-26_datasett.csv
│   ├── cleaned_ipl_matches.csv
│   ├── cleaned_ipl_players.csv
│   └── IPLPlayerStat.csv
│
├── database/
│   ├── db_connection.py
│   ├── import_data.py
│   ├── ipl_queries.py
│   ├── test_ipl_queries.py
│   └── test_query.py
│
├── frontend/
│   └── app.py
│
├── mcp_server/
│   ├── server.js
│   └── server.py
│
├── notebooks/
├── tests/
├── .gitignore
├── package.json
├── package-lock.json
└── README.md

## 🔧 Setup and Installation

1. Clone the repository.
2. Create and activate a Python virtual environment.
3. Install the required Python and Node.js dependencies.
4. Configure PostgreSQL and create the `ipl_intelligence` database.
5. Import the IPL dataset into the database.
6. Configure environment variables in `.env`.

Required environment variables:

```env
DB_HOST=
DB_PORT=
DB_NAME=
DB_USER=
DB_PASSWORD=
GOOGLE_API_KEY=
```

## ▶️ Running the Project

Start the FastAPI backend:

```bash
python -m uvicorn backend.main:app --reload
```

Start the Agent API:

```bash
node agent/server.js
```

Start the Streamlit frontend:

```bash
streamlit run frontend/app.py
```

The Agent API initializes the MCP server through its MCP adapter.

## 🔗 API Endpoints

| Endpoint | Description |
|---|---|
| `/` | Backend health check |
| `/top-scorers` | Top run scorers |
| `/compare-players` | Compare players |
| `/teams` | List IPL teams |
| `/team-stats` | Team statistics |
| `/top-wicket-takers` | Top wicket takers |
| `/season-summary` | Season-wise summary |
| `/ask` | AI assistant endpoint |

FastAPI documentation: `http://127.0.0.1:8000/docs`

## 📊 Dataset

The project uses IPL match and player datasets covering seasons 2022–2026.

- Matches table
- Players table

Note: Player statistics are aggregate statistics in the supplied dataset, not season-wise player statistics.

## ⚠️ Limitations

- No live IPL scores.
- No ball-by-ball analysis.
- Results are limited to the available dataset.
- AI responses depend on database results and LLM availability.

## 🎯 Project Objective

To demonstrate the practical implementation of Agentic AI, MCP-based tool integration, LLM-powered question answering, REST APIs, and database-driven sports analytics.