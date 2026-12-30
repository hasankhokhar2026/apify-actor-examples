# Business Actors over MCP

Nimbryxo Studio publishes 5 Apify Actors whose main topic is business, reading 5 websites. Paste one of the URLs below into your MCP client and the Actors it names become tools.

[Back to the README](../README.md)

| Website | Actor | What you get | MCP tool |
| --- | --- | --- | --- |
| **CourtListener** | [CourtListener Case Law, Dockets & Oral Arguments Extractor](https://apify.com/nimbryxo-studio/courtlistener-case-law-dockets-and-oral-arguments) | Returns recordType, caseName, court and 3 more fields. $0.99 per 1,000 results on the Free plan. [docs](https://hasankhokhar2026.github.io/apify-actor-examples/actors/courtlistener-case-law-dockets-and-oral-arguments/) | `nimbryxo-studio/courtlistener-case-law-dockets-and-oral-arguments` |
| **Google Workspace** | [Google Workspace, Slack & Salesforce App Directory Search](https://apify.com/nimbryxo-studio/google-workspace-marketplace-app-search) | Returns Source, App ID, Name and 7 more fields. $0.99 per 1,000 results on the Free plan. [docs](https://hasankhokhar2026.github.io/apify-actor-examples/actors/google-workspace-marketplace-app-search/) | `nimbryxo-studio/google-workspace-marketplace-app-search` |
| **LinkedIn** | [LinkedIn Ad Library Keyword & Advertiser Scraper](https://apify.com/nimbryxo-studio/linkedin-ad-library-keyword-and-advertiser-scraper) | Returns Advertiser, Format, Headline and 16 more fields. $0.99 per 1,000 results on the Free plan. [docs](https://hasankhokhar2026.github.io/apify-actor-examples/actors/linkedin-ad-library-keyword-and-advertiser-scraper/) | `nimbryxo-studio/linkedin-ad-library-keyword-and-advertiser-scraper` |
| **Numbeo** | [Numbeo City Cost and Quality of Life Scraper](https://apify.com/nimbryxo-studio/numbeo-city-cost-and-quality-of-life-scraper) | Returns recordType, city, country and 5 more fields. $0.99 per 1,000 results on the Free plan. [docs](https://hasankhokhar2026.github.io/apify-actor-examples/actors/numbeo-city-cost-and-quality-of-life-scraper/) | `nimbryxo-studio/numbeo-city-cost-and-quality-of-life-scraper` |
| **YellowPages** | [YellowPages Business Leads from 25+ Country Directories](https://apify.com/nimbryxo-studio/yellowpages-com-business-listings-and-ratings) | Returns name, businessName, companyName and 18 more fields. $0.99 per 1,000 results on the Free plan. [docs](https://hasankhokhar2026.github.io/apify-actor-examples/actors/yellowpages-com-business-listings-and-ratings/) | `nimbryxo-studio/yellowpages-com-business-listings-and-ratings` |

## Ready-made server URLs

Every Actor on this page:

```text
https://mcp.apify.com?tools=nimbryxo-studio/courtlistener-case-law-dockets-and-oral-arguments,nimbryxo-studio/google-workspace-marketplace-app-search,nimbryxo-studio/linkedin-ad-library-keyword-and-advertiser-scraper,nimbryxo-studio/numbeo-city-cost-and-quality-of-life-scraper,nimbryxo-studio/yellowpages-com-business-listings-and-ratings
```

For a single Actor, put its tool name from the table after `https://mcp.apify.com?tools=`; for several, separate the names with commas.

## Add the URL to your client

### Claude (claude.ai and Claude Desktop)

Open **Settings > Connectors**, choose **Add custom connector**, paste the URL and sign in with your Apify account when asked.

### Claude Code

```bash
claude mcp add apify "https://mcp.apify.com?tools=nimbryxo-studio/courtlistener-case-law-dockets-and-oral-arguments,nimbryxo-studio/google-workspace-marketplace-app-search,nimbryxo-studio/linkedin-ad-library-keyword-and-advertiser-scraper,nimbryxo-studio/numbeo-city-cost-and-quality-of-life-scraper,nimbryxo-studio/yellowpages-com-business-listings-and-ratings" -t http
```

Claude Code opens the Apify sign-in page the first time it uses the server.

### Cursor

Add this to `~/.cursor/mcp.json` (or `.cursor/mcp.json` in a project) and sign in with Apify when Cursor asks:

```json
{
  "mcpServers": {
    "apify": {
      "url": "https://mcp.apify.com?tools=nimbryxo-studio/courtlistener-case-law-dockets-and-oral-arguments,nimbryxo-studio/google-workspace-marketplace-app-search,nimbryxo-studio/linkedin-ad-library-keyword-and-advertiser-scraper,nimbryxo-studio/numbeo-city-cost-and-quality-of-life-scraper,nimbryxo-studio/yellowpages-com-business-listings-and-ratings"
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
      "url": "https://mcp.apify.com?tools=nimbryxo-studio/courtlistener-case-law-dockets-and-oral-arguments,nimbryxo-studio/google-workspace-marketplace-app-search,nimbryxo-studio/linkedin-ad-library-keyword-and-advertiser-scraper,nimbryxo-studio/numbeo-city-cost-and-quality-of-life-scraper,nimbryxo-studio/yellowpages-com-business-listings-and-ratings",
      "headers": {
        "Authorization": "Bearer <APIFY_TOKEN>"
      }
    }
  }
}
```

Runs started from an assistant are billed to your Apify account at the Actor's published price.
