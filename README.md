# 🏏 IPL Intelligence AI

An AI-powered IPL analytics platform built using **Agentic AI, Model Context Protocol (MCP), LangGraph, FastAPI, PostgreSQL, Google Gemini, and Streamlit.**

<kbd> </kbd>

## 🚀 Live Deployment

**Deployment Status: Successfully Deployed**

| Component | Live URL |
|---|---|
| Streamlit Frontend | https://ipl-intelligence-frontend.onrender.com |
| FastAPI Backend | https://ipl-intelligence-ai.onrender.com |
| AI Agent API | https://ipl-intelligence-ai-1.onrender.com |
| Backend API Documentation | https://ipl-intelligence-ai.onrender.com/docs |

The application is deployed using Render, with Neon PostgreSQL as the hosted database.

## 📌 Project Overview

IPL Intelligence AI is an interactive IPL analytics platform that allows users to explore cricket statistics through a conversational AI assistant and an interactive dashboard.

The AI agent understands user questions, selects appropriate MCP tools, retrieves statistics from a PostgreSQL database through FastAPI, and generates contextual responses using Google Gemini.

The platform combines database-driven analytics with an AI-powered conversational interface.

## 🚀 Key Features

- Top IPL Run Scorers
- Top IPL Wicket Takers
- Player Comparison
- Team Statistics
- Season-wise Match Summary
- AI-powered conversational interface
- Interactive IPL Analytics Dashboard
- MCP-based tool integration
- Database-driven statistical retrieval

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend and data processing |
| PostgreSQL | Database |
| Neon PostgreSQL | Hosted database |
| FastAPI | REST API |
| Node.js | MCP server and AI agent |
| Model Context Protocol (MCP) | Tool integration |
| LangGraph | Agent workflow |
| Google Gemini | Large Language Model |
| Streamlit | Frontend |
| Pandas | Data processing |
| Plotly | Data visualization |
| SQLAlchemy | Database connectivity |
| Render | Application deployment |

## 🏗️ System Architecture

```text
                USER
                  |
                  v
          STREAMLIT FRONTEND
                  |
                  v
           LANGGRAPH AGENT
                  |
             GOOGLE GEMINI
                  |
                  v
              MCP ADAPTER
                  |
                  v
               MCP SERVER
                  |
                  v
             FASTAPI BACKEND
                  |
                  v
           NEON POSTGRESQL
```

### Workflow

1. User submits a natural-language question through Streamlit.
2. LangGraph Agent processes the question.
3. Gemini determines the appropriate action.
4. MCP tools retrieve the required statistics through FastAPI.
5. FastAPI queries the PostgreSQL database.
6. Retrieved results are passed back to the AI agent.
7. Gemini generates a contextual response for the user.

## 📂 Project Structure

```text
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
│   └── IPLPlayerStatt.csv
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
├── tests/
│   └── test_db_connection.py
│
├── notebooks/
├── data_processing.py
├── .env.example
├── .gitignore
├── package.json
├── package-lock.json
├── README.md
└── requirements.txt
```

## 🔧 Setup and Installation

### 1. Clone the Repository

```bash
git clone https://github.com/bharati1802/IPL-Intelligence-AI.git

cd IPL-Intelligence-AI
```

### 2. Create a Python Virtual Environment

```bash
python -m venv venv
```

Activate it:

**Windows:**
```bash
venv\Scripts\activate
```

**Linux / macOS:**
```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
python -m pip install -r requirements.txt
npm ci
```

### 4. Configure Environment Variables

Create `.env` and/or `.env.local` in the project root using `.env.example` as a reference.

Required configuration includes:

```env
DATABASE_URL=your_postgresql_connection_string
GOOGLE_API_KEY=your_google_api_key
API_BASE_URL=http://127.0.0.1:8000
BACKEND_URL=http://127.0.0.1:8000
AGENT_API_URL=http://127.0.0.1:3000
```

Use your own valid credentials and connection strings. Never commit real credentials to GitHub.

The Python database layer loads `.env.local` first, then `.env`. The Node.js Agent loads `.env` through dotenv. Hosting environment variables take precedence.

For Neon PostgreSQL, use a connection string with TLS enabled.

### 5. Database Requirements

Before running the application, ensure the configured database contains:

- `public.matches`
- `public.players`

The application does not automatically run database schema migrations.

**Note:** `database/import_data.py` appends rows and is not idempotent. Check for duplicate records before running it against an already populated database.

## ▶️ Running the Project Locally

Start the FastAPI Backend:

```bash
python -m uvicorn backend.main:app --reload
```

Start the Agent API in another terminal:

```bash
node agent/server.js
```

Start the Streamlit Frontend:

```bash
streamlit run frontend/app.py
```

The Agent API initializes the MCP server through its MCP adapter.

## 🔗 API Endpoints

### FastAPI Backend

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Backend health check |
| GET | `/top-scorers` | Top run scorers |
| GET | `/compare-players` | Compare two players |
| GET | `/teams` | List IPL teams |
| GET | `/team-stats` | Team statistics |
| GET | `/top-wicket-takers` | Top wicket takers |
| GET | `/season-summary` | Season-wise summary |

### Agent API

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Agent health check |
| POST | `/ask` | Ask the AI assistant |

The MCP server uses stdio transport and is initialized by the Agent API. It does not expose a separate public HTTP endpoint.

## 📊 Dataset

The project uses IPL match and player datasets covering seasons **2022–2026**.

Database tables:

- Matches
- Players

Player statistics represent aggregate statistics within the supplied dataset, not necessarily complete all-time IPL career records.

## 🧪 Deployment Testing

The following core functionalities have been tested after deployment:

- FastAPI backend health check
- PostgreSQL database connectivity
- Top run scorers retrieval
- MCP tool initialization
- LangGraph and Gemini integration
- AI-powered top scorer query
- AI-powered player comparison
- Streamlit dashboard data retrieval

## ⚠️ Limitations

- No live IPL scores.
- No ball-by-ball analysis.
- Statistics are limited to the available dataset.
- AI responses depend on database availability and LLM service availability.
- Free hosting services may experience cold starts.

## 🎯 Project Objective

To demonstrate the practical implementation of Agentic AI, MCP-based tool integration, LLM-powered question answering, REST APIs, database connectivity, and interactive sports analytics.

---

**Developed by Bharati Patil**

GitHub: https://github.com/bharati1802
