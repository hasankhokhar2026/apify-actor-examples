# Real Estate Actors over MCP

Nimbryxo Studio publishes 4 Apify Actors whose main topic is real estate, reading 3 websites. Paste one of the URLs below into your MCP client and the Actors it names become tools.

[Back to the README](../README.md)

| Website | Actor | What you get | MCP tool |
| --- | --- | --- | --- |
| **Airbnb** | [Airbnb Stay Finder: Nightly Rates, Fees & Availability](https://apify.com/nimbryxo-studio/airbnb-listing-price-and-location-finder) | Returns Name, Nightly price, Stay total and 27 more fields. $0.99 per 1,000 results on the Free plan. [docs](https://hasankhokhar2026.github.io/apify-actor-examples/actors/airbnb-listing-price-and-location-finder/) | `nimbryxo-studio/airbnb-listing-price-and-location-finder` |
| **Vrbo** | [Vrbo, Evolve, RedWeek & Airbnb Vacation Rental Listings](https://apify.com/nimbryxo-studio/vrbo-destination-rental-listings-extractor) | $0.99 per 1,000 results on the Free plan. [Fields and docs](https://hasankhokhar2026.github.io/apify-actor-examples/actors/vrbo-destination-rental-listings-extractor/) | `nimbryxo-studio/vrbo-destination-rental-listings-extractor` |
| **Zillow** | [Zillow Home Values, Rent Estimates & HUD Fair Market Rents](https://apify.com/nimbryxo-studio/zillow-market-trends-scraper) | Returns Location, Type, Zillow region and 188 more fields. $0.99 per 1,000 results on the Free plan. [docs](https://hasankhokhar2026.github.io/apify-actor-examples/actors/zillow-market-trends-scraper/) | `nimbryxo-studio/zillow-market-trends-scraper` |
|  | [Zillow, HotPads & PropertyShark Home Listings and Sales](https://apify.com/nimbryxo-studio/zillow-for-sale-rent-and-sold-listing-extractor) | Returns Source, Address, Price and 235 more fields. $0.99 per 1,000 results on the Free plan. [docs](https://hasankhokhar2026.github.io/apify-actor-examples/actors/zillow-for-sale-rent-and-sold-listing-extractor/) | `nimbryxo-studio/zillow-for-sale-rent-and-sold-listing-extractor` |

## Ready-made server URLs

Every Actor on this page:

```text
https://mcp.apify.com?tools=nimbryxo-studio/airbnb-listing-price-and-location-finder,nimbryxo-studio/vrbo-destination-rental-listings-extractor,nimbryxo-studio/zillow-market-trends-scraper,nimbryxo-studio/zillow-for-sale-rent-and-sold-listing-extractor
```

Zillow only (2 Actors):

```text
https://mcp.apify.com?tools=nimbryxo-studio/zillow-market-trends-scraper,nimbryxo-studio/zillow-for-sale-rent-and-sold-listing-extractor
```

For a single Actor, put its tool name from the table after `https://mcp.apify.com?tools=`; for several, separate the names with commas.

## Add the URL to your client

### Claude (claude.ai and Claude Desktop)

Open **Settings > Connectors**, choose **Add custom connector**, paste the URL and sign in with your Apify account when asked.

### Claude Code

```bash
claude mcp add apify "https://mcp.apify.com?tools=nimbryxo-studio/airbnb-listing-price-and-location-finder,nimbryxo-studio/vrbo-destination-rental-listings-extractor,nimbryxo-studio/zillow-market-trends-scraper,nimbryxo-studio/zillow-for-sale-rent-and-sold-listing-extractor" -t http
```

Claude Code opens the Apify sign-in page the first time it uses the server.

### Cursor

Add this to `~/.cursor/mcp.json` (or `.cursor/mcp.json` in a project) and sign in with Apify when Cursor asks:

```json
{
  "mcpServers": {
    "apify": {
      "url": "https://mcp.apify.com?tools=nimbryxo-studio/airbnb-listing-price-and-location-finder,nimbryxo-studio/vrbo-destination-rental-listings-extractor,nimbryxo-studio/zillow-market-trends-scraper,nimbryxo-studio/zillow-for-sale-rent-and-sold-listing-extractor"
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
      "url": "https://mcp.apify.com?tools=nimbryxo-studio/airbnb-listing-price-and-location-finder,nimbryxo-studio/vrbo-destination-rental-listings-extractor,nimbryxo-studio/zillow-market-trends-scraper,nimbryxo-studio/zillow-for-sale-rent-and-sold-listing-extractor",
      "headers": {
        "Authorization": "Bearer <APIFY_TOKEN>"
      }
    }
  }
}
```

Runs started from an assistant are billed to your Apify account at the Actor's published price.
