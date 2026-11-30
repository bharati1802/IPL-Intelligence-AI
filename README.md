# 🏏 IPL Intelligence AI

An AI-powered IPL analytics assistant built using **Agentic AI, MCP, LangGraph, FastAPI, PostgreSQL, and Streamlit**.

> **Deployment status:** This project is being prepared for deployment; it has
> not been deployed.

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
├── agent/
│   ├── agent.js
│   └── server.js
├── backend/
│   └── main.py
├── data/
│   ├── class_ipl_22-26_datasett.csv
│   ├── cleaned_ipl_matches.csv
│   ├── cleaned_ipl_players.csv
│   └── IPLPlayerStatt.csv
├── database/
│   ├── db_connection.py
│   ├── import_data.py
│   ├── ipl_queries.py
│   ├── test_ipl_queries.py
│   └── test_query.py
├── frontend/
│   └── app.py
├── mcp_server/
│   ├── server.js
│   └── server.py
├── tests/
│   └── test_db_connection.py
├── notebooks/              # Currently empty
├── data_processing.py
├── .env.example
├── .gitignore
├── package.json
├── package-lock.json
├── README.md
└── requirements.txt

The local `.env` file is ignored by Git. `.env.local` is optional and may be
created for local configuration.

## 🔧 Setup and Installation

1. Clone the repository.
2. Create and activate a Python virtual environment.
3. Install Python and Node.js dependencies using the existing manifests:

   ```bash
   python -m pip install -r requirements.txt
   npm ci
   ```

4. Configure environment variables in the project-root `.env.local` and/or
   `.env` files, using `.env.example` for the supported variable names.

   The Python database layer loads `.env.local` first, then `.env`. For
   variables defined in both files, `.env.local` takes precedence. Environment
   variables already provided by the hosting platform take precedence over
   both files. The Node.js Agent loads `.env` through `dotenv/config` (not
   `.env.local`), so provide `GOOGLE_API_KEY` in `.env` or as a hosting
   environment variable. Keep credentials out of Git.

   For Neon, set `DATABASE_URL` to the connection string for the intended
   project and branch. The database layer uses the `psycopg` driver and
   requires TLS (`sslmode=require` is added if omitted; SSL modes that permit
   plaintext are rejected).

   For local PostgreSQL, the existing component-based settings remain
   supported when `DATABASE_URL` is not set:

   ```env
   DB_HOST=localhost
   DB_PORT=5432
   DB_NAME=ipl_intelligence
   DB_USER=your_user
   DB_PASSWORD=your_password
   GOOGLE_API_KEY=your_google_api_key
   ```

5. Before starting the application, ensure the configured database—including
   Neon—already contains the required `public.matches` and `public.players`
   schema and data. The application does not run schema migrations.

   `database/import_data.py` appends rows and is not idempotent. Do not use it
   to migrate existing data or rerun it against populated tables without
   checking for duplicates.

`.env.example` contains placeholders only; do not put real credentials in it.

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

### FastAPI backend

| Method | Path | Description |
|---|---|---|
| GET | `/` | Backend health check |
| GET | `/top-scorers` | Top run scorers |
| GET | `/compare-players` | Compare two players |
| GET | `/teams` | List IPL teams |
| GET | `/team-stats` | Team statistics |
| GET | `/top-wicket-takers` | Top wicket takers |
| GET | `/season-summary` | Season-wise summary |

### Agent API

| Method | Path | Description |
|---|---|---|
| GET | `/` | Agent API health check |
| POST | `/ask` | Ask the AI assistant |

The MCP server uses stdio transport; it does not expose HTTP endpoints.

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