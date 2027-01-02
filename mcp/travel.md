# Travel Actors over MCP

Nimbryxo Studio publishes 3 Apify Actors whose main topic is travel, reading 3 websites. Paste one of the URLs below into your MCP client and the Actors it names become tools.

[Back to the README](../README.md)

| Website | Actor | What you get | MCP tool |
| --- | --- | --- | --- |
| **FlightAware** | [FlightAware Flight Status, ADS-B, On-Time Stats & Airports](https://apify.com/nimbryxo-studio/flightaware-live-flight-status-and-airport-board) | Returns source, recordType, flightIdent and 5 more fields. $0.99 per 1,000 results on the Free plan. [docs](https://hasankhokhar2026.github.io/apify-actor-examples/actors/flightaware-live-flight-status-and-airport-board/) | `nimbryxo-studio/flightaware-live-flight-status-and-airport-board` |
| **Tiqets** | [Tiqets & Fever Attraction, Event and Ticket Price Finder](https://apify.com/nimbryxo-studio/tiqets-attraction-and-ticket-price-finder-by-city) | Returns source, recordType, name and 6 more fields. $0.99 per 1,000 results on the Free plan. [docs](https://hasankhokhar2026.github.io/apify-actor-examples/actors/tiqets-attraction-and-ticket-price-finder-by-city/) | `nimbryxo-studio/tiqets-attraction-and-ticket-price-finder-by-city` |
| **Traveloka** | [Traveloka & RedDoorz Hotel Rates, Reviews & Travel Guides](https://apify.com/nimbryxo-studio/traveloka-indonesia-lodging-and-xperience-articles) | Returns source, recordType, name and 19 more fields. $0.99 per 1,000 results on the Free plan. [docs](https://hasankhokhar2026.github.io/apify-actor-examples/actors/traveloka-indonesia-lodging-and-xperience-articles/) | `nimbryxo-studio/traveloka-indonesia-lodging-and-xperience-articles` |

## Ready-made server URLs

Every Actor on this page:

```text
https://mcp.apify.com?tools=nimbryxo-studio/flightaware-live-flight-status-and-airport-board,nimbryxo-studio/tiqets-attraction-and-ticket-price-finder-by-city,nimbryxo-studio/traveloka-indonesia-lodging-and-xperience-articles
```

For a single Actor, put its tool name from the table after `https://mcp.apify.com?tools=`; for several, separate the names with commas.

## Add the URL to your client

### Claude (claude.ai and Claude Desktop)

Open **Settings > Connectors**, choose **Add custom connector**, paste the URL and sign in with your Apify account when asked.

### Claude Code

```bash
claude mcp add apify "https://mcp.apify.com?tools=nimbryxo-studio/flightaware-live-flight-status-and-airport-board,nimbryxo-studio/tiqets-attraction-and-ticket-price-finder-by-city,nimbryxo-studio/traveloka-indonesia-lodging-and-xperience-articles" -t http
```

Claude Code opens the Apify sign-in page the first time it uses the server.

### Cursor

Add this to `~/.cursor/mcp.json` (or `.cursor/mcp.json` in a project) and sign in with Apify when Cursor asks:

```json
{
  "mcpServers": {
    "apify": {
      "url": "https://mcp.apify.com?tools=nimbryxo-studio/flightaware-live-flight-status-and-airport-board,nimbryxo-studio/tiqets-attraction-and-ticket-price-finder-by-city,nimbryxo-studio/traveloka-indonesia-lodging-and-xperience-articles"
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
      "url": "https://mcp.apify.com?tools=nimbryxo-studio/flightaware-live-flight-status-and-airport-board,nimbryxo-studio/tiqets-attraction-and-ticket-price-finder-by-city,nimbryxo-studio/traveloka-indonesia-lodging-and-xperience-articles",
      "headers": {
        "Authorization": "Bearer <APIFY_TOKEN>"
      }
    }
  }
}
```

Runs started from an assistant are billed to your Apify account at the Actor's published price.
