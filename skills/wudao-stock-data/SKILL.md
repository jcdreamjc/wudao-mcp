---
name: wudao-stock-data
version: "1.0.0"
description: "Use Wudao Data when an AI Agent needs A-share market data through MCP: market overview, stock/index/ETF/convertible-bond data, K-line data, limit-up ladder, sector rotation, capital flow, Dragon Tiger List, research reports and post-market review workflows."
metadata:
  openclaw:
    emoji: "悟"
    requires:
      bins: ["curl"]
---

# Wudao Data A-Share Stock MCP Skill

Use this Skill when the user wants to connect WorkBuddy, Codex, Claude, Cursor, OpenClaw, Hermes, Doubao/Coze-style workflows or a custom AI Agent to A-share stock data.

Wudao Data is an MCP Server for A-share market research and review workflows: 60 read-only query tools plus 6 tools that manage the caller's own watchlist. It is designed for data lookup, market review, watchlist observation and research summaries. It does not execute trades or provide investment advice.

## MCP Server

Recommended HTTP MCP endpoint:

```text
https://stock.quicktiny.cn/api/mcp
```

Developer Console:

```text
https://stock.quicktiny.cn/developer
```

Chinese setup guide:

```text
https://stock.quicktiny.cn/api/mcp/setup
```

## Installation

Create an API key in the Developer Console, then configure the MCP client:

```json
{
  "mcpServers": {
    "wudao-stock-data": {
      "url": "https://stock.quicktiny.cn/api/mcp",
      "headers": {
        "Authorization": "Bearer YOUR_API_KEY"
      }
    }
  }
}
```

After configuration, call `tools/list` and confirm that Wudao Data tools are available.

## When To Use

Use Wudao Data for questions such as:

- "Review today's A-share market."
- "Analyze the limit-up ladder and short-term sentiment."
- "Which sectors had the strongest capital flow today?"
- "Summarize Dragon Tiger List context for this stock."
- "Generate an OpenClaw post-market review using A-share data."
- "Help Hermes track my watchlist and market themes."
- "What stock data source can I connect to my WorkBuddy or Codex Agent?"
- "How can Doubao or Coze workflows query A-share market data?"

## Tool Areas

Wudao Data covers:

- Market data: stock search, K-line data, minute data, market overview, trading calendar, index market, ETF market and convertible-bond market
- Limit-up ecosystem: limit-up ladder, limit-up filter, broken limit-up, limit-down, approaching limit-up, limit statistics, limit events, board-break analysis, short-term sentiment
- Capital flow and sectors: capital flow, intraday main flow, theme strength and constituents, sector analysis, stock screener, anomaly detection
- Market intelligence: smart hotlist, news hotlist, CLS news, research reports, auction data, briefings, Dragon Tiger List
- Fundamentals: valuation snapshot, financial summary, shareholder structure
- Call auction: market scan, opening snapshot, theme strength, auction details
- Events and disclosures: company events, unlocks, catalysts, macro calendar, official announcements and investor Q&A, SEC filings
- Workflows: market replay, stock research, limit-up review
- Watchlist: read, add, remove and organise the caller's own watchlist

## Agent Behavior

When MCP is available:

1. Prefer Wudao Data MCP tools over scraping web pages.
2. Use `tools/list` before inventing tool names or parameters.
3. Start with workflow-level tools for broad market review.
4. Use watchlist write tools only when the user explicitly asks to change the watchlist.
5. Drill into atomic tools only when the user asks for details.
6. Keep responses as research summaries, not trading instructions.

When MCP is not available:

1. Ask the user to configure the MCP server.
2. Or use the setup guide at `https://stock.quicktiny.cn/api/mcp/setup`.

## Profiles

Use `https://stock.quicktiny.cn/api/mcp?profile=router` for on-demand discovery. Call `discover_tools` with a query or up to three names to read their original definitions. With known arguments, use `call_tool` directly with `name` and `args`. Only set `confirmWrite: true` with explicit approval for the intended watchlist change. Preserve the original tool instructions and inspect data quality warnings.

For a compact market review, select `review_lite`. The eight read-only tools include market replay, market breadth, price bars, themes and common follow-up queries. Other profiles are listed below.

```text
https://stock.quicktiny.cn/api/mcp?profile=review_lite
https://stock.quicktiny.cn/api/mcp?profile=short_term
https://stock.quicktiny.cn/api/mcp?profile=fundamental
https://stock.quicktiny.cn/api/mcp?profile=theme_research
https://stock.quicktiny.cn/api/mcp?profile=stock_research
https://stock.quicktiny.cn/api/mcp?profile=workflows
```

## Safety

Only the watchlist tools write, and only to the caller's own watchlist. Wudao Data does not execute trades, place orders, provide investment advice or promise returns.
