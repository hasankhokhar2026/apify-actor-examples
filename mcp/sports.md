# Sports Actors over MCP

Nimbryxo Studio publishes 3 Apify Actors whose main topic is sports, reading 3 websites. Paste one of the URLs below into your MCP client and the Actors it names become tools.

[Back to the README](../README.md)

| Website | Actor | What you get | MCP tool |
| --- | --- | --- | --- |
| **European** | [European Soccer Data: Premier League, LaLiga, Bundesliga](https://apify.com/nimbryxo-studio/european-soccer-league-teams-players-and-results) | Returns source, recordType, teamName and 12 more fields. $0.99 per 1,000 results on the Free plan. [docs](https://hasankhokhar2026.github.io/apify-actor-examples/actors/european-soccer-league-teams-players-and-results/) | `nimbryxo-studio/european-soccer-league-teams-players-and-results` |
| **KHL** | [KHL, IIHF & NHL Hockey Standings, Stats and Schedules](https://apify.com/nimbryxo-studio/khl-season-standings-stats-and-schedule-lookup) | Returns recordType, name, playerName and 19 more fields. $0.99 per 1,000 results on the Free plan. [docs](https://hasankhokhar2026.github.io/apify-actor-examples/actors/khl-season-standings-stats-and-schedule-lookup/) | `nimbryxo-studio/khl-season-standings-stats-and-schedule-lookup` |
| **NCAA** | [NCAA Stats & Scores: Leaderboards, Polls & Standings](https://apify.com/nimbryxo-studio/ncaa-team-and-player-leaderboards-polls) | Returns recordType, optionType, value and 35 more fields. $0.99 per 1,000 results on the Free plan. [docs](https://hasankhokhar2026.github.io/apify-actor-examples/actors/ncaa-team-and-player-leaderboards-polls/) | `nimbryxo-studio/ncaa-team-and-player-leaderboards-polls` |

## Ready-made server URLs

Every Actor on this page:

```text
https://mcp.apify.com?tools=nimbryxo-studio/european-soccer-league-teams-players-and-results,nimbryxo-studio/khl-season-standings-stats-and-schedule-lookup,nimbryxo-studio/ncaa-team-and-player-leaderboards-polls
```

For a single Actor, put its tool name from the table after `https://mcp.apify.com?tools=`; for several, separate the names with commas.

## Add the URL to your client

### Claude (claude.ai and Claude Desktop)

Open **Settings > Connectors**, choose **Add custom connector**, paste the URL and sign in with your Apify account when asked.

### Claude Code

```bash
claude mcp add apify "https://mcp.apify.com?tools=nimbryxo-studio/european-soccer-league-teams-players-and-results,nimbryxo-studio/khl-season-standings-stats-and-schedule-lookup,nimbryxo-studio/ncaa-team-and-player-leaderboards-polls" -t http
```

Claude Code opens the Apify sign-in page the first time it uses the server.

### Cursor

Add this to `~/.cursor/mcp.json` (or `.cursor/mcp.json` in a project) and sign in with Apify when Cursor asks:

```json
{
  "mcpServers": {
    "apify": {
      "url": "https://mcp.apify.com?tools=nimbryxo-studio/european-soccer-league-teams-players-and-results,nimbryxo-studio/khl-season-standings-stats-and-schedule-lookup,nimbryxo-studio/ncaa-team-and-player-leaderboards-polls"
    }
  }
}
```

### n8n

In an AI Agent workflow, add the **MCP Client Tool** node. Set its endpoint to the URL, pick the HTTP Streamable transport if your n8n version offers it, and choose **Bearer** authentication with your Apify API token.

### Any other MCP client

Clients that cannot sign in with OAuth can send your Apify API token in a header instead. Keep the token out of repositories.

```json
{
  "mcpServers": {
    "apify": {
      "url": "https://mcp.apify.com?tools=nimbryxo-studio/european-soccer-league-teams-players-and-results,nimbryxo-studio/khl-season-standings-stats-and-schedule-lookup,nimbryxo-studio/ncaa-team-and-player-leaderboards-polls",
      "headers": {
        "Authorization": "Bearer <APIFY_TOKEN>"
      }
    }
  }
}
```

Runs started from an assistant are billed to your Apify account at the Actor's published price.
