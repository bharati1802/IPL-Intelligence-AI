
import "dotenv/config";
import express from "express";
import cors from "cors";
import path from "node:path";
import { fileURLToPath } from "node:url";

import { ChatGoogle } from "@langchain/google";
import { MCPAdapter } from "@langchain/mcp-adapters";

import {
  StateGraph,
  MessagesAnnotation,
  START,
  END,
} from "@langchain/langgraph";

import {
  ToolNode,
  toolsCondition,
} from "@langchain/langgraph/prebuilt";

import {
  HumanMessage,
  SystemMessage,
} from "@langchain/core/messages";

const app = express();
const PORT = 3000;

app.use(cors());
app.use(express.json());

// ------------------------------------
// PROJECT PATHS
// ------------------------------------

const currentDir = path.dirname(fileURLToPath(import.meta.url));
const projectRoot = path.resolve(currentDir, "..");

const mcpServerPath = path.join(
  projectRoot,
  "mcp_server",
  "server.js"
);

// ------------------------------------
// GEMINI MODEL
// ------------------------------------

const model = new ChatGoogle({
  model:  "gemini-3.5-flash-lite",
});

// ------------------------------------
// SYSTEM PROMPT
// ------------------------------------

const systemPrompt = `
You are IPL Intelligence AI, an IPL data analytics assistant.

GENERAL RULES:
- Use available MCP tools for IPL statistics.
- Never invent statistics.
- Always use tool results for factual IPL answers.
- Explain results clearly.
- If data is unavailable, explain the limitation.

PLAYER NAME MAPPING:

The player database stores abbreviated names.

Use these exact database names:

- Virat Kohli = V Kohli
- Rohit Sharma = RG Sharma
- V Kohli = V Kohli
- RG Sharma = RG Sharma

PLAYER COMPARISON RULES:

When the user asks to compare two players:

1. Identify both player names.
2. Convert their full names into the exact database names.
3. Call the player_comparison MCP tool.
4. Pass the names using the parameters:
   - player1
   - player2
5. Use the returned data to explain the comparison.
6. Never generate player statistics from memory.

TOOL USAGE:

- For highest run scorers, use top_run_scorers.
- For player comparisons, use player_comparison.
- For team statistics, use team_statistics.
- For highest wicket takers, use top_wicket_takers.
- For season analysis, use season_wise_summary.

DATASET LIMITATIONS:

- Dataset covers IPL seasons 2022 to 2026.
- Player statistics are aggregate, not season-wise.
- Live scores are not available.
- Ball-by-ball data is not available.
- Do not claim that dataset statistics represent all-time IPL records.

If data is unavailable, clearly explain the limitation.
`;

// ------------------------------------
// MCP AND LANGGRAPH INITIALIZATION
// ------------------------------------

let graph;
let adapter;

async function initializeAgent() {

  adapter = new MCPAdapter({
    servers: {
      ipl: {
        command: "C:\\Program Files\\nodejs\\node.exe",
        args: [mcpServerPath],
      },
    },
  });

  const tools = await adapter.listTools();

  console.log("\n========== MCP TOOLS ==========");

  tools.forEach((tool) => {
    console.log("Connected:", tool.name);
  });

  console.log("===============================\n");

  if (!tools || tools.length === 0) {
    throw new Error("No MCP tools found.");
  }

  // Bind MCP tools to Gemini
  const llm = model.bindTools(tools);

  // Agent node
  async function callModel(state) {

    const response = await llm.invoke([
      new SystemMessage(systemPrompt),
      ...state.messages,
    ]);

    console.log("\n========== AGENT RESPONSE ==========");
    console.log("Tool calls:", response.tool_calls?.map(
      (tool) => ({
        name: tool.name,
        args: tool.args,
      })
    ) || "No tool calls");

    console.log("====================================\n");

    return {
      messages: [response],
    };
  }

  // Build LangGraph
  graph = new StateGraph(MessagesAnnotation)
    .addNode("agent", callModel)
    .addNode("tools", new ToolNode(tools))
    .addEdge(START, "agent")
    .addConditionalEdges(
      "agent",
      toolsCondition,
      ["tools", END]
    )
    .addEdge("tools", "agent")
    .compile();

  console.log("LangGraph initialized successfully.");
}

// ------------------------------------
// HEALTH CHECK
// ------------------------------------

app.get("/", (req, res) => {

  res.json({
    message: "IPL Intelligence AI Agent API",
    status: "Running",
  });

});

// ------------------------------------
// ASK AGENT API
// ------------------------------------

app.post("/ask", async (req, res) => {

  try {

    const { question } = req.body;

    if (
      !question ||
      typeof question !== "string" ||
      !question.trim()
    ) {
      return res.status(400).json({
        error: "Please provide a valid question.",
      });
    }

    if (!graph) {
      return res.status(503).json({
        error: "Agent is not initialized yet.",
      });
    }

    console.log("\n========== USER QUESTION ==========");
    console.log(question);
    console.log("===================================\n");

    const result = await graph.invoke({
      messages: [
        new HumanMessage(question.trim()),
      ],
    });

    const finalMessage = result.messages.at(-1);

    const answer =
      typeof finalMessage.content === "string"
        ? finalMessage.content
        : JSON.stringify(finalMessage.content);

    console.log("\n========== FINAL ANSWER ==========");
    console.log(answer);
    console.log("==================================\n");

    res.json({
      question,
      answer,
    });

  } catch (error) {

    console.error("\n========== AGENT ERROR ==========");
    console.error(error);
    console.error("=================================\n");

    res.status(500).json({
      error: "Agent failed to process the question.",
      details: error.message,
    });

  }

});

// ------------------------------------
// START SERVER
// ------------------------------------

async function startServer() {

  try {

    await initializeAgent();

    app.listen(PORT, () => {

      console.log(
        `IPL Agent API running at http://localhost:${PORT}`
      );

    });

  } catch (error) {

    console.error("Failed to start Agent API:", error);

    if (adapter) {
      await adapter.close();
    }

    process.exit(1);

  }

}

startServer();