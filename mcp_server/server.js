
import { McpServer } from "@modelcontextprotocol/sdk/server/mcp.js";
import { StdioServerTransport } from "@modelcontextprotocol/sdk/server/stdio.js";
import { z } from "zod";

const API_BASE_URL = (
    process.env.API_BASE_URL || "http://127.0.0.1:8000"
).replace(/\/+$/, "");

console.error("MCP API_BASE_URL:", API_BASE_URL);

const server = new McpServer({
    name: "IPL Intelligence AI",
    version: "1.0.0"
});

async function callAPI(endpoint, params = {}) {
    const url = new URL(endpoint, API_BASE_URL);

    for (const [key, value] of Object.entries(params)) {
        if (value !== undefined) {
            url.searchParams.set(key, String(value));
        }
    }

    console.error("MCP calling API:", url.toString());
    const response = await fetch(url);
    console.error("MCP API status:", response.status);
    if (!response.ok) {
        const errorText = await response.text();
        throw new Error(`API Error ${response.status}: ${errorText}`);
    }

    return await response.json();
}

function toolResult(data) {
    return {
        content: [
            {
                type: "text",
                text: JSON.stringify(data, null, 2)
            }
        ]
    };
}

// Player Name Mapping
function normalizePlayerName(name) {
    const playerMap = {
        "virat kohli": "V Kohli",
        "v kohli": "V Kohli",
        "rohit sharma": "RG Sharma",
        "rg sharma": "RG Sharma"
    };

    const normalizedName = name.trim().toLowerCase();

    return playerMap[normalizedName] || name.trim();
}

// 1. Top Run Scorers
server.registerTool(
    "top_run_scorers",
    {
        description: "Get the top IPL run scorers.",
        inputSchema: {
            limit: z.number().int().min(1).max(100).default(10)
        }
    },
    async ({ limit }) => {
        try {
            const data = await callAPI("/top-scorers", { limit });
            return toolResult(data);
        } catch (error) {
    console.error("TOP RUN SCORERS TOOL ERROR:", error);

    return {
        content: [{ type: "text", text: error.message }],
        isError: true
    };
}
    }
);

// 2. Player Comparison
server.registerTool(
    "player_comparison",
    {
        description: "Compare two IPL players. Accept full names or abbreviated database names.",
        inputSchema: {
            player1: z.string().min(1),
            player2: z.string().min(1)
        }
    },
    async ({ player1, player2 }) => {
        try {
            const normalizedPlayer1 = normalizePlayerName(player1);
            const normalizedPlayer2 = normalizePlayerName(player2);

            const data = await callAPI("/compare-players", {
                player1: normalizedPlayer1,
                player2: normalizedPlayer2
            });

            return toolResult(data);

        } catch (error) {
            return {
                content: [{ type: "text", text: error.message }],
                isError: true
            };
        }
    }
);

// 3. Team Statistics
server.registerTool(
    "team_statistics",
    {
        description: "Get match statistics for an IPL team.",
        inputSchema: {
            team_name: z.string().min(1)
        }
    },
    async ({ team_name }) => {
        try {
            const data = await callAPI("/team-stats", {
                team_name
            });

            return toolResult(data);

        } catch (error) {
            return {
                content: [{ type: "text", text: error.message }],
                isError: true
            };
        }
    }
);

// 4. Top Wicket Takers
server.registerTool(
    "top_wicket_takers",
    {
        description: "Get the top IPL wicket takers.",
        inputSchema: {
            limit: z.number().int().min(1).max(100).default(10)
        }
    },
    async ({ limit }) => {
        try {
            const data = await callAPI("/top-wicket-takers", { limit });
            return toolResult(data);

        } catch (error) {
            return {
                content: [{ type: "text", text: error.message }],
                isError: true
            };
        }
    }
);

// 5. Season-wise Summary
server.registerTool(
    "season_wise_summary",
    {
        description: "Get season-wise IPL match statistics.",
        inputSchema: {},
    },
    async () => {
        try {
            const data = await callAPI("/season-summary");
            return toolResult(data);

        } catch (error) {
            return {
                content: [{ type: "text", text: error.message }],
                isError: true
            };
        }
    }
);

// Start MCP Server
async function main() {
    const transport = new StdioServerTransport();

    await server.connect(transport);

    console.error("IPL Intelligence MCP Server is running!");
}

main().catch((error) => {
    console.error("MCP Server failed:", error);
    process.exit(1);
});
