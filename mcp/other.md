# Other Actors over MCP

Nimbryxo Studio publishes 4 Apify Actors whose main topic is uncategorised tools, reading 4 websites. Paste one of the URLs below into your MCP client and the Actors it names become tools.

[Back to the README](../README.md)

| Website | Actor | What you get | MCP tool |
| --- | --- | --- | --- |
| **FlixPatrol** | [FlixPatrol Daily Top 10 Streaming Rank Extractor](https://apify.com/nimbryxo-studio/flixpatrol-daily-top-10-streaming-rank-extractor) | Returns rank, title, platform and 8 more fields. $0.99 per 1,000 results on the Free plan. [docs](https://hasankhokhar2026.github.io/apify-actor-examples/actors/flixpatrol-daily-top-10-streaming-rank-extractor/) | `nimbryxo-studio/flixpatrol-daily-top-10-streaming-rank-extractor` |
| **Gametime** | [Gametime Event & Ticket Price Monitor](https://apify.com/nimbryxo-studio/gametime-event-and-ticket-price-monitor) | Returns name, localDateTime, venueName and 4 more fields. $0.99 per 1,000 results on the Free plan. [docs](https://hasankhokhar2026.github.io/apify-actor-examples/actors/gametime-event-and-ticket-price-monitor/) | `nimbryxo-studio/gametime-event-and-ticket-price-monitor` |
| **Viagogo** | [Viagogo Event Search & Ticket Listing Extractor](https://apify.com/nimbryxo-studio/viagogo-event-search-and-ticket-listing-extractor) | Returns title, venueName, venueCity and 3 more fields. $0.99 per 1,000 results on the Free plan. [docs](https://hasankhokhar2026.github.io/apify-actor-examples/actors/viagogo-event-search-and-ticket-listing-extractor/) | `nimbryxo-studio/viagogo-event-search-and-ticket-listing-extractor` |
| **Vivid** | [Vivid Seats Ticket Marketplace Scraper](https://apify.com/nimbryxo-studio/vivid-seats-ticket-marketplace-scraper) | Returns name, localDate, venueName and 8 more fields. $0.99 per 1,000 results on the Free plan. [docs](https://hasankhokhar2026.github.io/apify-actor-examples/actors/vivid-seats-ticket-marketplace-scraper/) | `nimbryxo-studio/vivid-seats-ticket-marketplace-scraper` |

## Ready-made server URLs

Every Actor on this page:

```text
https://mcp.apify.com?tools=nimbryxo-studio/flixpatrol-daily-top-10-streaming-rank-extractor,nimbryxo-studio/gametime-event-and-ticket-price-monitor,nimbryxo-studio/viagogo-event-search-and-ticket-listing-extractor,nimbryxo-studio/vivid-seats-ticket-marketplace-scraper
```

For a single Actor, put its tool name from the table after `https://mcp.apify.com?tools=`; for several, separate the names with commas.

## Add the URL to your client

### Claude (claude.ai and Claude Desktop)

Open **Settings > Connectors**, choose **Add custom connector**, paste the URL and sign in with your Apify account when asked.

### Claude Code

```bash
claude mcp add apify "https://mcp.apify.com?tools=nimbryxo-studio/flixpatrol-daily-top-10-streaming-rank-extractor,nimbryxo-studio/gametime-event-and-ticket-price-monitor,nimbryxo-studio/viagogo-event-search-and-ticket-listing-extractor,nimbryxo-studio/vivid-seats-ticket-marketplace-scraper" -t http
```

Claude Code opens the Apify sign-in page the first time it uses the server.

### Cursor

Add this to `~/.cursor/mcp.json` (or `.cursor/mcp.json` in a project) and sign in with Apify when Cursor asks:

```json
{
  "mcpServers": {
    "apify": {
      "url": "https://mcp.apify.com?tools=nimbryxo-studio/flixpatrol-daily-top-10-streaming-rank-extractor,nimbryxo-studio/gametime-event-and-ticket-price-monitor,nimbryxo-studio/viagogo-event-search-and-ticket-listing-extractor,nimbryxo-studio/vivid-seats-ticket-marketplace-scraper"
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
      "url": "https://mcp.apify.com?tools=nimbryxo-studio/flixpatrol-daily-top-10-streaming-rank-extractor,nimbryxo-studio/gametime-event-and-ticket-price-monitor,nimbryxo-studio/viagogo-event-search-and-ticket-listing-extractor,nimbryxo-studio/vivid-seats-ticket-marketplace-scraper",
      "headers": {
        "Authorization": "Bearer <APIFY_TOKEN>"
      }
    }
  }
}
```

Runs started from an assistant are billed to your Apify account at the Actor's published price.
