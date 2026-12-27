# News Actors over MCP

Nimbryxo Studio publishes 9 Apify Actors whose main topic is news, reading 8 websites. Paste one of the URLs below into your MCP client and the Actors it names become tools.

[Back to the README](../README.md)

| Website | Actor | What you get | MCP tool |
| --- | --- | --- | --- |
| **ESPN** | [ESPN Game Center Scraper: Scores, Schedules, Teams & Odds](https://apify.com/nimbryxo-studio/espn-live-scores-schedules-and-game-odds-scraper) | Returns Type, Game ID, League and 17 more fields. $0.99 per 1,000 results on the Free plan. [docs](https://hasankhokhar2026.github.io/apify-actor-examples/actors/espn-live-scores-schedules-and-game-odds-scraper/) | `nimbryxo-studio/espn-live-scores-schedules-and-game-odds-scraper` |
|  | [ESPN NFL Stats, Rosters, Injuries & Depth Charts Scraper](https://apify.com/nimbryxo-studio/espn-nfl-roster-standings-and-schedule-scraper) | Returns recordType, teamName, teamAbbreviation and 9 more fields. $0.99 per 1,000 results on the Free plan. [docs](https://hasankhokhar2026.github.io/apify-actor-examples/actors/espn-nfl-roster-standings-and-schedule-scraper/) | `nimbryxo-studio/espn-nfl-roster-standings-and-schedule-scraper` |
| **Google News** | [Google News Keyword & Full-Text Article Scraper](https://apify.com/nimbryxo-studio/google-news-keyword-and-full-text-article-scraper) | Returns Query, Title, Source and 8 more fields. $0.99 per 1,000 results on the Free plan. [docs](https://hasankhokhar2026.github.io/apify-actor-examples/actors/google-news-keyword-and-full-text-article-scraper/) | `nimbryxo-studio/google-news-keyword-and-full-text-article-scraper` |
| **Naver** | [Naver Blog Post Search & Full Content Extractor](https://apify.com/nimbryxo-studio/naver-blog-post-search-and-full-content-extractor) | Returns title, authorName, blogName and 6 more fields. $0.99 per 1,000 results on the Free plan. [docs](https://hasankhokhar2026.github.io/apify-actor-examples/actors/naver-blog-post-search-and-full-content-extractor/) | `nimbryxo-studio/naver-blog-post-search-and-full-content-extractor` |
| **Our** | [Our World in Data Chart & Article Extractor](https://apify.com/nimbryxo-studio/our-world-in-data-chart-and-article-extractor) | Returns recordType, title, authors and 18 more fields. $0.99 per 1,000 results on the Free plan. [docs](https://hasankhokhar2026.github.io/apify-actor-examples/actors/our-world-in-data-chart-and-article-extractor/) | `nimbryxo-studio/our-world-in-data-chart-and-article-extractor` |
| **Quora** | [Quora Space Activity & Content Change Monitor](https://apify.com/nimbryxo-studio/quora-space-activity-and-content-change-monitor) | Returns Type, Parser strategy, Parser version and 143 more fields. $0.99 per 1,000 results on the Free plan. [docs](https://hasankhokhar2026.github.io/apify-actor-examples/actors/quora-space-activity-and-content-change-monitor/) | `nimbryxo-studio/quora-space-activity-and-content-change-monitor` |
| **TipRanks** | [TipRanks Analyst Ratings & Consensus Tracker](https://apify.com/nimbryxo-studio/yahoo-finance-analyst-ratings-and-consensus) | Returns ticker, companyName, consensus and 36 more fields. $0.99 per 1,000 results on the Free plan. [docs](https://hasankhokhar2026.github.io/apify-actor-examples/actors/yahoo-finance-analyst-ratings-and-consensus/) | `nimbryxo-studio/yahoo-finance-analyst-ratings-and-consensus` |
| **Traveloka** | [Traveloka Indonesia Lodging & Xperience Articles](https://apify.com/nimbryxo-studio/traveloka-indonesia-lodging-and-xperience-articles) | Returns recordType, name, title and 14 more fields. $0.99 per 1,000 results on the Free plan. [docs](https://hasankhokhar2026.github.io/apify-actor-examples/actors/traveloka-indonesia-lodging-and-xperience-articles/) | `nimbryxo-studio/traveloka-indonesia-lodging-and-xperience-articles` |
| **YouTube** | [YouTube Trending Feed Extractor by Category & Market](https://apify.com/nimbryxo-studio/youtube-trending-feed-extractor-by-category) | Returns #, Source, Title and 67 more fields. $0.99 per 1,000 results on the Free plan. [docs](https://hasankhokhar2026.github.io/apify-actor-examples/actors/youtube-trending-feed-extractor-by-category/) | `nimbryxo-studio/youtube-trending-feed-extractor-by-category` |

## Ready-made server URLs

Every Actor on this page:

```text
https://mcp.apify.com?tools=nimbryxo-studio/espn-live-scores-schedules-and-game-odds-scraper,nimbryxo-studio/espn-nfl-roster-standings-and-schedule-scraper,nimbryxo-studio/google-news-keyword-and-full-text-article-scraper,nimbryxo-studio/naver-blog-post-search-and-full-content-extractor,nimbryxo-studio/our-world-in-data-chart-and-article-extractor,nimbryxo-studio/quora-space-activity-and-content-change-monitor,nimbryxo-studio/yahoo-finance-analyst-ratings-and-consensus,nimbryxo-studio/traveloka-indonesia-lodging-and-xperience-articles,nimbryxo-studio/youtube-trending-feed-extractor-by-category
```

ESPN only (2 Actors):

```text
https://mcp.apify.com?tools=nimbryxo-studio/espn-live-scores-schedules-and-game-odds-scraper,nimbryxo-studio/espn-nfl-roster-standings-and-schedule-scraper
```

For a single Actor, put its tool name from the table after `https://mcp.apify.com?tools=`; for several, separate the names with commas.

## Add the URL to your client

### Claude (claude.ai and Claude Desktop)

Open **Settings > Connectors**, choose **Add custom connector**, paste the URL and sign in with your Apify account when asked.

### Claude Code

```bash
claude mcp add apify "https://mcp.apify.com?tools=nimbryxo-studio/espn-live-scores-schedules-and-game-odds-scraper,nimbryxo-studio/espn-nfl-roster-standings-and-schedule-scraper,nimbryxo-studio/google-news-keyword-and-full-text-article-scraper,nimbryxo-studio/naver-blog-post-search-and-full-content-extractor,nimbryxo-studio/our-world-in-data-chart-and-article-extractor,nimbryxo-studio/quora-space-activity-and-content-change-monitor,nimbryxo-studio/yahoo-finance-analyst-ratings-and-consensus,nimbryxo-studio/traveloka-indonesia-lodging-and-xperience-articles,nimbryxo-studio/youtube-trending-feed-extractor-by-category" -t http
```

Claude Code opens the Apify sign-in page the first time it uses the server.

### Cursor

Add this to `~/.cursor/mcp.json` (or `.cursor/mcp.json` in a project) and sign in with Apify when Cursor asks:

```json
{
  "mcpServers": {
    "apify": {
      "url": "https://mcp.apify.com?tools=nimbryxo-studio/espn-live-scores-schedules-and-game-odds-scraper,nimbryxo-studio/espn-nfl-roster-standings-and-schedule-scraper,nimbryxo-studio/google-news-keyword-and-full-text-article-scraper,nimbryxo-studio/naver-blog-post-search-and-full-content-extractor,nimbryxo-studio/our-world-in-data-chart-and-article-extractor,nimbryxo-studio/quora-space-activity-and-content-change-monitor,nimbryxo-studio/yahoo-finance-analyst-ratings-and-consensus,nimbryxo-studio/traveloka-indonesia-lodging-and-xperience-articles,nimbryxo-studio/youtube-trending-feed-extractor-by-category"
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
      "url": "https://mcp.apify.com?tools=nimbryxo-studio/espn-live-scores-schedules-and-game-odds-scraper,nimbryxo-studio/espn-nfl-roster-standings-and-schedule-scraper,nimbryxo-studio/google-news-keyword-and-full-text-article-scraper,nimbryxo-studio/naver-blog-post-search-and-full-content-extractor,nimbryxo-studio/our-world-in-data-chart-and-article-extractor,nimbryxo-studio/quora-space-activity-and-content-change-monitor,nimbryxo-studio/yahoo-finance-analyst-ratings-and-consensus,nimbryxo-studio/traveloka-indonesia-lodging-and-xperience-articles,nimbryxo-studio/youtube-trending-feed-extractor-by-category",
      "headers": {
        "Authorization": "Bearer <APIFY_TOKEN>"
      }
    }
  }
}
```

Runs started from an assistant are billed to your Apify account at the Actor's published price.
