# AI Actors over MCP

Nimbryxo Studio publishes 5 Apify Actors whose main topic is AI, reading 4 websites. Paste one of the URLs below into your MCP client and the Actors it names become tools.

[Back to the README](../README.md)

| Website | Actor | What you get | MCP tool |
| --- | --- | --- | --- |
| **Acquire.com** | [Acquire.com Public Startup Listing Financials Extractor](https://apify.com/nimbryxo-studio/acquire-com-public-startup-listing-financials) | $0.99 per 1,000 results on the Free plan. [Fields and docs](https://hasankhokhar2026.github.io/apify-actor-examples/actors/acquire-com-public-startup-listing-financials/) | `nimbryxo-studio/acquire-com-public-startup-listing-financials` |
| **C&A** | [C&A Fashion Catalog Price & Discount Scraper](https://apify.com/nimbryxo-studio/c-and-a-fashion-catalog-price-and-discount-scraper) | Returns name, brand, price and 7 more fields. $0.99 per 1,000 results on the Free plan. [docs](https://hasankhokhar2026.github.io/apify-actor-examples/actors/c-and-a-fashion-catalog-price-and-discount-scraper/) | `nimbryxo-studio/c-and-a-fashion-catalog-price-and-discount-scraper` |
| **Coursera** | [Coursera Course & Specialization Catalog Scraper](https://apify.com/nimbryxo-studio/coursera-course-and-specialization-catalog-scraper) | Returns recordType, name, partnerName and 4 more fields. $0.99 per 1,000 results on the Free plan. [docs](https://hasankhokhar2026.github.io/apify-actor-examples/actors/coursera-course-and-specialization-catalog-scraper/) | `nimbryxo-studio/coursera-course-and-specialization-catalog-scraper` |
| **YouTube** | [YouTube Caption & Whisper AI Transcript Extractor](https://apify.com/nimbryxo-studio/youtube-caption-and-whisper-ai-transcript) | Returns video_id, title, channel_name and 42 more fields. $0.99 per 1,000 results on the Free plan. [docs](https://hasankhokhar2026.github.io/apify-actor-examples/actors/youtube-caption-and-whisper-ai-transcript/) | `nimbryxo-studio/youtube-caption-and-whisper-ai-transcript` |
| **Not tied to one website** | [The Conversation Academic Article Finder](https://apify.com/nimbryxo-studio/the-conversation-academic-article-finder) | Returns title, authors, publishedAt and 2 more fields. $0.99 per 1,000 results on the Free plan. [docs](https://hasankhokhar2026.github.io/apify-actor-examples/actors/the-conversation-academic-article-finder/) | `nimbryxo-studio/the-conversation-academic-article-finder` |

## Ready-made server URLs

Every Actor on this page:

```text
https://mcp.apify.com?tools=nimbryxo-studio/acquire-com-public-startup-listing-financials,nimbryxo-studio/c-and-a-fashion-catalog-price-and-discount-scraper,nimbryxo-studio/coursera-course-and-specialization-catalog-scraper,nimbryxo-studio/youtube-caption-and-whisper-ai-transcript,nimbryxo-studio/the-conversation-academic-article-finder
```

For a single Actor, put its tool name from the table after `https://mcp.apify.com?tools=`; for several, separate the names with commas.

## Add the URL to your client

### Claude (claude.ai and Claude Desktop)

Open **Settings > Connectors**, choose **Add custom connector**, paste the URL and sign in with your Apify account when asked.

### Claude Code

```bash
claude mcp add apify "https://mcp.apify.com?tools=nimbryxo-studio/acquire-com-public-startup-listing-financials,nimbryxo-studio/c-and-a-fashion-catalog-price-and-discount-scraper,nimbryxo-studio/coursera-course-and-specialization-catalog-scraper,nimbryxo-studio/youtube-caption-and-whisper-ai-transcript,nimbryxo-studio/the-conversation-academic-article-finder" -t http
```

Claude Code opens the Apify sign-in page the first time it uses the server.

### Cursor

Add this to `~/.cursor/mcp.json` (or `.cursor/mcp.json` in a project) and sign in with Apify when Cursor asks:

```json
{
  "mcpServers": {
    "apify": {
      "url": "https://mcp.apify.com?tools=nimbryxo-studio/acquire-com-public-startup-listing-financials,nimbryxo-studio/c-and-a-fashion-catalog-price-and-discount-scraper,nimbryxo-studio/coursera-course-and-specialization-catalog-scraper,nimbryxo-studio/youtube-caption-and-whisper-ai-transcript,nimbryxo-studio/the-conversation-academic-article-finder"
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
      "url": "https://mcp.apify.com?tools=nimbryxo-studio/acquire-com-public-startup-listing-financials,nimbryxo-studio/c-and-a-fashion-catalog-price-and-discount-scraper,nimbryxo-studio/coursera-course-and-specialization-catalog-scraper,nimbryxo-studio/youtube-caption-and-whisper-ai-transcript,nimbryxo-studio/the-conversation-academic-article-finder",
      "headers": {
        "Authorization": "Bearer <APIFY_TOKEN>"
      }
    }
  }
}
```

Runs started from an assistant are billed to your Apify account at the Actor's published price.
