# Education Actors over MCP

Nimbryxo Studio publishes 2 Apify Actors whose main topic is education, reading 2 websites. Paste one of the URLs below into your MCP client and the Actors it names become tools.

[Back to the README](../README.md)

| Website | Actor | What you get | MCP tool |
| --- | --- | --- | --- |
| **College** | [College Rankings & Tuition: BestColleges, US News, Scorecard](https://apify.com/nimbryxo-studio/bestcolleges-program-rankings-and-tuition-scraper) | Returns source, recordType, schoolName and 13 more fields. $0.99 per 1,000 results on the Free plan. [docs](https://hasankhokhar2026.github.io/apify-actor-examples/actors/bestcolleges-program-rankings-and-tuition-scraper/) | `nimbryxo-studio/bestcolleges-program-rankings-and-tuition-scraper` |
| **Coursera** | [Coursera, Udacity, DataCamp & More Online Course Catalog](https://apify.com/nimbryxo-studio/coursera-course-and-specialization-catalog-scraper) | Returns source, recordType, title and 6 more fields. $0.99 per 1,000 results on the Free plan. [docs](https://hasankhokhar2026.github.io/apify-actor-examples/actors/coursera-course-and-specialization-catalog-scraper/) | `nimbryxo-studio/coursera-course-and-specialization-catalog-scraper` |

## Ready-made server URLs

Every Actor on this page:

```text
https://mcp.apify.com?tools=nimbryxo-studio/bestcolleges-program-rankings-and-tuition-scraper,nimbryxo-studio/coursera-course-and-specialization-catalog-scraper
```

For a single Actor, put its tool name from the table after `https://mcp.apify.com?tools=`; for several, separate the names with commas.

## Add the URL to your client

### Claude (claude.ai and Claude Desktop)

Open **Settings > Connectors**, choose **Add custom connector**, paste the URL and sign in with your Apify account when asked.

### Claude Code

```bash
claude mcp add apify "https://mcp.apify.com?tools=nimbryxo-studio/bestcolleges-program-rankings-and-tuition-scraper,nimbryxo-studio/coursera-course-and-specialization-catalog-scraper" -t http
```

Claude Code opens the Apify sign-in page the first time it uses the server.

### Cursor

Add this to `~/.cursor/mcp.json` (or `.cursor/mcp.json` in a project) and sign in with Apify when Cursor asks:

```json
{
  "mcpServers": {
    "apify": {
      "url": "https://mcp.apify.com?tools=nimbryxo-studio/bestcolleges-program-rankings-and-tuition-scraper,nimbryxo-studio/coursera-course-and-specialization-catalog-scraper"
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
      "url": "https://mcp.apify.com?tools=nimbryxo-studio/bestcolleges-program-rankings-and-tuition-scraper,nimbryxo-studio/coursera-course-and-specialization-catalog-scraper",
      "headers": {
        "Authorization": "Bearer <APIFY_TOKEN>"
      }
    }
  }
}
```

Runs started from an assistant are billed to your Apify account at the Actor's published price.
