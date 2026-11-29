
import "dotenv/config";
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

// Project paths
const currentDir = path.dirname(fileURLToPath(import.meta.url));
const projectRoot = path.resolve(currentDir, "..");
const mcpServerPath = path.join(
  projectRoot,
  "mcp_server",
  "server.js"
);

// Gemini model
const model = new ChatGoogle({
  model: "gemini-2.5-flash",
});

// Connect Node.js MCP Server
const adapter = new MCPAdapter({
  servers: {
    ipl: {
      command: "C:\\Program Files\\nodejs\\node.exe",
      args: [mcpServerPath],
    },
  },
});

const systemPrompt = `
You are IPL Intelligence AI, an IPL data analytics assistant.

Your job is to answer questions using the available IPL MCP tools.

Rules:
1. Use MCP tools whenever the user asks for IPL statistics or database facts.
2. Never invent player statistics, team records, or match results.
3. Explain results in simple and clear language.
4. The match dataset covers IPL seasons 2022 to 2026.
5. The player statistics dataset contains aggregate statistics and does not support season-wise player statistics.
6. This project does not contain ball-by-ball or live score data.
7. If the available tools cannot answer a question, clearly explain the limitation.
8. Keep answers concise but informative.
`;

async function main() {
  try {
    // Discover MCP tools
    const tools = await adapter.listTools();

    console.log("\nMCP tools connected:");
    tools.forEach((tool) => console.log("-", tool.name));

    if (tools.length === 0) {
      throw new Error("No MCP tools were discovered.");
    }

    // Bind tools to Gemini
    const llm = model.bindTools(tools);

    // Agent node
    async function callModel(state) {
      const response = await llm.invoke([
        new SystemMessage(systemPrompt),
        ...state.messages,
      ]);

      return {
        messages: [response],
      };
    }

    // Build LangGraph workflow
    const graph = new StateGraph(MessagesAnnotation)
      .addNode("agent", callModel)
      .addNode("tools", new ToolNode(tools))
      .addEdge(START, "agent")
      .addConditionalEdges("agent", toolsCondition, [
        "tools",
        END,
      ])
      .addEdge("tools", "agent")
      .compile();

    // User question from terminal
    const question =
      process.argv.slice(2).join(" ") ||
      "Who are the top 5 run scorers in the IPL dataset?";

    console.log("\nYou:", question);
    console.log("\nIPL Intelligence AI is thinking...\n");

    const result = await graph.invoke({
      messages: [new HumanMessage(question)],
    });

    const finalMessage = result.messages.at(-1);

    console.log("IPL Intelligence AI:");
    console.log(
      typeof finalMessage.content === "string"
        ? finalMessage.content
        : JSON.stringify(finalMessage.content, null, 2)
    );
  } catch (error) {
    console.error("\nAgent Error:", error.message);
  } finally {
    await adapter.close();
  }
}

main();
