"""The repository front page (README.md) and one MCP setup file per topic.

GitHub shows README.md first, to people and to the crawlers of AI assistants, so its first screen answers three
questions: what data the Actors return and which Actor to use (grouped by the website it reads), how to connect them
to Claude, Cursor or n8n (Apify's hosted MCP server, Actors chosen with ?tools=), and where the full reference lives.
Each topic file lists that topic's Actors with ready-made MCP server URLs.

Pacing: README.md and the topic files change at most once per UTC day; the day and the published topics are recorded
in .sync/readme.json inside the repository, so every runner of this code (scheduled or the repository's own workflow)
applies the same rule. The first change publishes the README alone; each later day adds up to TOPICS_PER_DAY topic
files and links them from the README.
"""

import json
from pathlib import Path
import re

from . import content as facts
from .render import json_text

PACE_FILE = ".sync/readme.json"
NOTEBOOK = "notebooks/featured-actors.ipynb"
NOTEBOOK_ROWS = 20   # the notebook asks for at most this many results per Actor, so a first run costs cents
COLAB_BADGE = "https://colab.research.google.com/assets/colab-badge.svg"
TOPIC_DIR = "mcp"
TOPICS_PER_DAY = 4
TOOLS_PER_URL = 15   # MCP clients get slow and vague with long tool lists; a longer group is split
MCP = "https://mcp.apify.com"
TOP_SITES = 5

COPY = {
    "studio": {
        "connect_intro": "Apify's hosted MCP server loads exactly the Actors named in its `tools` parameter. This URL loads {listed}:",
        "swap": "To use other Actors, replace the list after `tools=` with their tool names from the table below, separated by commas.",
        "topics_lead": "Ready-made URLs by topic:",
        "claude": "Open **Settings > Connectors**, choose **Add custom connector**, paste the URL and sign in with your Apify account when asked.",
        "n8n": "In an AI Agent workflow, add the **MCP Client Tool** node. Set its endpoint to the URL, pick the HTTP Streamable transport if your n8n version offers it, and choose **Bearer** authentication with your Apify API token.",
        "other_clients": "Clients that cannot sign in with OAuth can send your Apify API token in a header instead. Keep the token out of repositories.",
        "billing": "Runs started from an assistant are billed to your Apify account at the Actor's published price.",
        "h1": "{brand}: {count} Apify Actors for web data",
        "lead": "Structured data from {sites} websites, ready for your own code, n8n and AI assistants over MCP. Every Actor below is published and maintained by {brand} on Apify.",
        "q_data": "What data can I get, and with which Actor?",
        "q_connect": "How do I connect it to Claude, Cursor or n8n?",
        "q_docs": "Where are the full docs?",
        "a_connect": "Add one URL as a remote MCP server; every Actor named after `tools=` becomes a tool your assistant can call.",
        "a_docs": "every output field, the inputs, Free-plan prices and code in Python, JavaScript, cURL and MCP.",
        "cols": ("Website", "Actor", "What you get", "MCP tool"),
        "data_intro": "{count} Actors, grouped by the website they read. The name opens the Actor on Apify, where it runs; **docs** opens its full reference. Prices are Apify's Free-plan prices per 1,000 results.",
        "other": "Not tied to one website",
        "topic_h1": "{topic} Actors over MCP",
        "topic_lead": "{brand} publishes {count} Apify Actors whose main topic is {topic_lower}, reading {sites}. Paste one of the URLs below into your MCP client and the Actors it names become tools.",
    },
    "lab": {
        "connect_intro": "The `tools` parameter of Apify's MCP server decides what your assistant sees: only the Actors you list, each as one tool. Starter set: {listed}.",
        "swap": "Swap in any tool name from the table below; separate several with commas.",
        "topics_lead": "Prefer a ready list? Topic files:",
        "claude": "**Settings > Connectors > Add custom connector**, paste the URL, then log in to Apify when Claude prompts you. Works on claude.ai and in Claude Desktop.",
        "n8n": "Drop an **MCP Client Tool** node into your AI Agent workflow, paste the URL as its endpoint (HTTP Streamable transport, where your version asks), and authenticate with **Bearer** plus your Apify API token.",
        "other_clients": "No OAuth in your client? Pass your Apify API token as a header. Never commit the token.",
        "billing": "Every run goes to your own Apify account, priced as listed on the Actor's Store page.",
        "h1": "{brand} Apify Actors",
        "lead": "{count} Actors that turn {sites} websites into clean JSON, CSV or Excel. Call them from code, from n8n, or let an AI assistant call them over MCP.",
        "q_data": "Which Actor gets the data I need?",
        "q_connect": "How do I plug it into Claude, Cursor or n8n?",
        "q_docs": "Where is the full reference?",
        "a_connect": "Point your MCP client at one URL. The Actors listed in `tools=` show up as tools, nothing else loads.",
        "a_docs": "field tables, input reference, run totals per plan and copy-paste code for each Actor.",
        "cols": ("Site", "Actor", "Returns", "Tool name"),
        "data_intro": "All {count} Actors by the site they read. Click a name to run it on Apify, or **docs** for the full reference. Prices are per 1,000 results on Apify's Free plan.",
        "other": "Works on any site or none",
        "topic_h1": "{topic}: MCP setup for {brand} Actors",
        "topic_lead": "{count} {brand} Actors list {topic_lower} as their main topic, across {sites}. Each URL below loads a set of them into Apify's hosted MCP server.",
    },
    "editorial": {
        "connect_intro": "Apify runs a hosted MCP server; the Actors named in its `tools` parameter are the only ones it offers your assistant. The address below offers {listed}:",
        "swap": "Any other Actor can take their place: copy its MCP tool name from the table below, and separate several names with commas.",
        "topics_lead": "Ready-made addresses are grouped by topic:",
        "claude": "In **Settings > Connectors**, select **Add custom connector**, enter the address and sign in to Apify when Claude asks. The connector serves claude.ai and Claude Desktop alike.",
        "n8n": "Add the **MCP Client Tool** node to an AI Agent workflow, enter the address as its endpoint, choose the HTTP Streamable transport where the node offers it, and select **Bearer** authentication with your Apify API token.",
        "other_clients": "Where a client cannot complete the OAuth sign-in, an Apify API token sent as a header works too. Keep it out of shared files and repositories.",
        "billing": "Runs an assistant starts are charged to your Apify account at the price published for each Actor.",
        "h1": "{brand} Actor library on Apify",
        "lead": "{count} Apify Actors that collect evidence from {sites} sources: listings, reviews, profiles, prices and more. Use them from code, from n8n, or from an AI assistant over MCP.",
        "q_data": "What data is available, and from which Actor?",
        "q_connect": "How do I connect an Actor to Claude, Cursor or n8n?",
        "q_docs": "Where is the complete documentation?",
        "a_connect": "Register one MCP server URL; the Actors named in its `tools` parameter appear as tools in your assistant.",
        "a_docs": "what each record holds, what each run needs, what it costs on each plan, and code to call it.",
        "cols": ("Source", "Actor", "What a record holds", "MCP tool"),
        "data_intro": "{count} Actors, arranged by the source they read. Each name leads to the Actor on Apify; **docs** leads to its reference page. Prices are Apify's Free-plan prices per 1,000 results.",
        "other": "General-purpose tools",
        "topic_h1": "{topic} sources over MCP",
        "topic_lead": "{count} {brand} Actors have {topic_lower} as their main topic and read {sites}. The URLs below load them into Apify's hosted MCP server, ready for an assistant to call.",
    },
}
COPY["classic"] = COPY["studio"]

NOTEBOOK_COPY = {
    "studio": {
        "title": "Try three {brand} Actors in Colab",
        "intro": "This notebook runs {listed} with your own Apify account and shows the first rows of each result as a table. Nothing runs until you run a cell.",
        "token": "Paste your Apify API token when asked (Apify Console > Settings > API & Integrations). It stays in this Colab session; the notebook never saves it.",
        "badge": "Run the featured Actors in Google Colab with your own Apify token:",
        "after": "Each Actor's full reference (every field, every input, prices and more code) is on the documentation site: {docs}",
        "billing": "Every run is billed to your own Apify account at the Actor's published price.",
    },
    "lab": {
        "title": "{brand} quickstart notebook",
        "intro": "Three Actors, three cells: {listed}. Paste a token, run a cell, get a DataFrame.",
        "token": "You need your own Apify API token (Console > Settings > API & Integrations). getpass keeps it out of the notebook file.",
        "badge": "Quickstart in Google Colab (bring your own Apify token):",
        "after": "Field tables, inputs and per-plan costs for every Actor: {docs}",
        "billing": "Runs go to your own Apify account, at the price on each Actor's Store page.",
    },
    "editorial": {
        "title": "A first look at {brand} data, in Colab",
        "intro": "The cells below call {listed} through the Apify API with your own account, then lay out the first records of each as a table.",
        "token": "Have your Apify API token ready (Apify Console, Settings, API & Integrations). It is read with getpass and is not written into the notebook.",
        "badge": "Open the featured Actors in Google Colab and run them with your own Apify token:",
        "after": "The documentation website describes what each record holds, what each run needs and what it costs: {docs}",
        "billing": "Each run is charged to your Apify account at the price published for the Actor.",
    },
}
NOTEBOOK_COPY["classic"] = NOTEBOOK_COPY["studio"]


def md(value):
    """Publisher text as literal Markdown: one line, no table breaks, links, emphasis or HTML. Unlike HTML
    escaping, '&' and apostrophes stay readable in the raw file (crawlers read the raw Markdown too)."""
    value = " ".join(str(value).split())
    for char in "\\`*[]|":
        value = value.replace(char, "\\" + char)
    return value.replace("<", "&lt;").replace(">", "&gt;")


def gh_anchor(heading):
    """The anchor GitHub gives a Markdown heading."""
    return re.sub(r"[^\w\- ]", "", heading.strip().lower()).replace(" ", "-")


def tool_name(actor):
    return f"{actor['username']}/{actor['name']}"


def mcp_urls(actors):
    """Server URLs that load these Actors, TOOLS_PER_URL at a time."""
    names = [tool_name(a) for a in actors]
    return [MCP + "?tools=" + ",".join(names[i:i + TOOLS_PER_URL]) for i in range(0, len(names), TOOLS_PER_URL)]


def topic_words(name):
    """A topic name inside a sentence: lower case, acronyms kept ('AI', 'SEO tools'), 'Other' made explicit."""
    if name.casefold() == "other":
        return "uncategorised tools"
    return " ".join(w if w.isupper() and len(w) > 1 else w.lower() for w in name.split())


def plural(count, word):
    return f"{count} {word}" + ("" if count == 1 else "s")


class FrontPage:
    def __init__(self, site, examples=()):
        from .site import category_name, category_slug
        self.site = site
        self.brand = site.brand
        self.copy = COPY.get(site.theme, COPY["studio"])
        self.actors = site.actors
        self.examples = list(examples)
        topics = {}
        for actor in self.actors:
            category = site.primary_category(actor)
            topics.setdefault(category, []).append(actor)
        # Biggest topic first: it serves the most readers and is published first.
        self.topics = [{"slug": category_slug(c), "name": category_name(c), "actors": members}
                       for c, members in sorted(topics.items(), key=lambda item: (-len(item[1]), item[0]))]

    # ---------------------------------------------------------------- shared pieces

    def groups(self, actors):
        """[(website or None, [actor])], websites A to Z, tools without one website last."""
        by_site = {}
        for actor in actors:
            by_site.setdefault(self.site.platform[actor["id"]], []).append(actor)
        named = sorted((k for k in by_site if k), key=str.casefold)
        return [(k, by_site[k]) for k in named] + ([(None, by_site[None])] if None in by_site else [])

    def docs_url(self, actor):
        return self.site.base + self.site.doc_path(actor)

    def what_you_get(self, actor):
        """The site's card line (dataset labels + Free-plan price). Without declared fields the card points at
        'the publisher's README', which reads oddly in the publisher's own repository: the price stays and the
        docs link says where the fields are."""
        text = self.site.card_line(actor)
        if not facts.dataset_fields(actor):
            price = self.site.price_phrase(actor)
            return (md(price[0].upper() + price[1:] + " on the Free plan.") + " " if price else "") + f"[Fields and docs]({self.docs_url(actor)})"
        return md(text) + f" [docs]({self.docs_url(actor)})"

    def table(self, actors):
        cols = self.copy["cols"]
        rows = ["| " + " | ".join(cols) + " |", "| --- | --- | --- | --- |"]
        for name, members in self.groups(actors):
            label = "**" + md(name or self.copy["other"]) + "**"
            for index, actor in enumerate(members):
                rows.append(f"| {label if index == 0 else ''} | [{md(actor['title'])}]({actor['url']}) | "
                            f"{self.what_you_get(actor)} | `{tool_name(actor)}` |")
        return rows

    def site_count_text(self, actors):
        count = len({self.site.platform[a["id"]] for a in actors if self.site.platform[a["id"]]})
        return plural(count, "website") if count else "general-purpose sources"

    def client_setup(self, url, heading="##"):
        """How to add one MCP server URL to Claude, Claude Code, Cursor and n8n (Apify's documented setup)."""
        c = self.copy
        cursor = json.dumps({"mcpServers": {"apify": {"url": url}}}, indent=2)
        header = json.dumps({"mcpServers": {"apify": {"url": url, "headers": {"Authorization": "Bearer <APIFY_TOKEN>"}}}}, indent=2)
        return [
            f"{heading}# Claude (claude.ai and Claude Desktop)", "", c["claude"], "",
            f"{heading}# Claude Code", "",
            "```bash", f'claude mcp add apify "{url}" -t http', "```", "",
            "Claude Code opens the Apify sign-in page the first time it uses the server.", "",
            f"{heading}# Cursor", "",
            "Add this to `~/.cursor/mcp.json` (or `.cursor/mcp.json` in a project) and sign in with Apify when Cursor asks:", "",
            "```json", cursor, "```", "",
            f"{heading}# n8n", "", c["n8n"], "",
            f"{heading}# Any other MCP client", "", c["other_clients"], "",
            "```json", header, "```", "",
            c["billing"],
        ]

    # ---------------------------------------------------------------- README.md

    def readme(self, published, notebook_url=None):
        c, site = self.copy, self.site
        count, sites = len(self.actors), len(site.platforms)
        featured = site.featured()[:3]
        url = mcp_urls(featured)[0] if featured else MCP
        ranked = sorted(site.platforms, key=lambda s: (-len(site.platforms[s]), s.casefold()))
        top = [f"{md(name)} ({plural(len(site.platforms[name]), 'Actor')})" if i == 0 else f"{md(name)} ({len(site.platforms[name])})"
               for i, name in enumerate(ranked[:TOP_SITES])]
        more = sites - len(top)
        data_answer = (", ".join(top) + (f" and {plural(more, 'more website')}" if more > 0 else "") + "." if top
                       else f"{plural(count, 'Actor')}.")
        docs_host = site.base.split("://", 1)[1].rstrip("/")
        lines = [
            "# " + c["h1"].format(brand=self.brand, count=count), "",
            c["lead"].format(brand=self.brand, count=count, sites=sites), "",
            "| Question | Short answer |", "| --- | --- |",
            f"| **{c['q_data']}** | {data_answer} [See every Actor by website](#{gh_anchor(c['q_data'])}). |",
            f"| **{c['q_connect']}** | {c['a_connect']} [Copy-paste setup](#{gh_anchor(c['q_connect'])}). |",
            f"| **{c['q_docs']}** | [{docs_host}]({site.base}): {c['a_docs']} |", "",
        ]
        if notebook_url:
            nb = NOTEBOOK_COPY.get(site.theme, NOTEBOOK_COPY["studio"])
            lines += [f"{nb['badge']} [![Open In Colab]({COLAB_BADGE})]({notebook_url})", ""]
        lines += [
            "## " + c["q_connect"], "",
        ]
        names = [f"[{md(a['title'])}]({a['url']})" for a in featured] or ["Apify's default tools"]
        listed = names[0] if len(names) == 1 else ", ".join(names[:-1]) + " and " + names[-1]
        lines += [c["connect_intro"].format(listed=listed), "", "```text", url, "```", "", c["swap"]]
        topics = [t for t in self.topics if t["slug"] in published]
        if topics:
            links = ", ".join(f"[{md(t['name'])}]({TOPIC_DIR}/{t['slug']}.md)" for t in topics)
            lines[-1] += " " + c["topics_lead"] + " " + links + "."
        lines += [""] + self.client_setup(url) + [""]
        lines += ["## " + c["q_data"], "", c["data_intro"].format(count=count), ""] + self.table(self.actors) + [""]
        lines += ["## " + c["q_docs"], "",
                  f"- **[Documentation website]({site.base})**: one reference page per Actor with its output fields, input reference, "
                  "run totals on each Apify plan and code in Python, JavaScript, cURL and MCP.",
                  "- [CATALOG.md](CATALOG.md) and [actors.json](actors.json): the same Actors as a table and as JSON with stable Actor IDs.",
                  f"- [llms.txt]({site.base}llms.txt): the documentation index written for language models."]
        if topics:
            lines.append("- MCP setup by topic: " + ", ".join(f"[{md(t['name'])}]({TOPIC_DIR}/{t['slug']}.md) ({len(t['actors'])})" for t in topics) + ".")
        if self.examples:
            lines.append("- Runnable Python examples: " + ", ".join(f"[{md(title)}](examples/{folder}/README.md)" for folder, title in self.examples) + ".")
        lines += ["",
                  "Reference files update automatically when a published Actor changes; current prices and availability are on Apify. "
                  "Help: [SUPPORT.md](SUPPORT.md). Improvements: [CONTRIBUTING.md](CONTRIBUTING.md). Attribution and license: [NOTICE.md](NOTICE.md)."]
        return "\n".join(lines).rstrip() + "\n"

    # ---------------------------------------------------------------- notebooks/featured-actors.ipynb

    def notebook_url(self):
        org = self.site.org
        owner, repo, branch = org.get("github_owner"), org.get("repository"), org.get("branch", "main")
        return f"https://colab.research.google.com/github/{owner}/{repo}/blob/{branch}/{NOTEBOOK}" if owner and repo else None

    def notebook(self):
        """A Colab notebook for the brand's three featured Actors (own Actors only: site.featured() draws from this
        organization's Actors). The reader's own token, read with getpass; each Actor's README example or published
        prefills as input, its result caps lowered to NOTEBOOK_ROWS; no outputs stored (nothing was run by us)."""
        from .site import py_literal
        featured = self.site.featured()[:3]
        if not featured:
            return None
        nb = NOTEBOOK_COPY.get(self.site.theme, NOTEBOOK_COPY["studio"])
        names = [a["title"] for a in featured]
        listed = names[0] if len(names) == 1 else ", ".join(names[:-1]) + " and " + names[-1]
        cells = [md_cell(["# " + nb["title"].format(brand=self.brand), "", nb["intro"].format(listed=listed), "",
                          nb["token"], "", nb["billing"]]),
                 code_cell(["%pip install --quiet apify-client pandas"]),
                 code_cell(["from getpass import getpass", "", "import pandas as pd", "from apify_client import ApifyClient", "",
                            'client = ApifyClient(getpass("Apify API token: "))'])]
        for actor in featured:
            run_input, label = facts.best_input(actor)
            run_input, capped = notebook_input(actor, run_input)
            if len(label) < 6 or (capped and re.search(r"\d", label)):
                # a README heading such as "s" says nothing, and "500 reviews" is no longer true once capped
                label = "the publisher's example" + (", scaled down" if capped else "")
            note = (f" The input caps `{'`, `'.join(capped)}` at {NOTEBOOK_ROWS} so a first run stays small; raise {'it' if len(capped) == 1 else 'them'} for more."
                    if capped else "")
            ident = tool_name(actor)
            cells.append(md_cell([f"## {actor['title']}", "",
                                  f"{self.site.card_line(actor)} Input: {label.lower() if label[:1].isupper() and not label[1:2].isupper() else label}.{note}",
                                  "", f"[On Apify]({actor['url']}) · [Reference]({self.docs_url(actor)})"]))
            cells.append(code_cell([f"run_input = {py_literal(run_input)}", "",
                                    f'run = client.actor("{ident}").call(run_input=run_input)',
                                    f'items = client.dataset(run["defaultDatasetId"]).list_items(limit={NOTEBOOK_ROWS}).items',
                                    "pd.DataFrame(items).head(10)"]))
        cells.append(md_cell([nb["after"].format(docs=self.site.base)]))
        doc = {"nbformat": 4, "nbformat_minor": 5,
               "metadata": {"colab": {"name": NOTEBOOK.rsplit("/", 1)[-1], "provenance": []},
                            "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
                            "language_info": {"name": "python"}},
               "cells": cells}
        for index, cell in enumerate(doc["cells"]):
            cell["id"] = f"cell-{index:02d}"
        return json.dumps(doc, indent=1, ensure_ascii=False) + "\n"

    # ---------------------------------------------------------------- mcp/<topic>.md

    def topic_file(self, topic):
        c = self.copy
        actors = topic["actors"]
        lines = ["# " + c["topic_h1"].format(topic=topic["name"], brand=self.brand), "",
                 c["topic_lead"].format(brand=self.brand, count=len(actors), topic_lower=topic_words(topic["name"]),
                                        sites=self.site_count_text(actors)), "",
                 "[Back to the README](../README.md)", ""]
        lines += self.table(actors) + ["", "## Ready-made server URLs", ""]
        ordered = [a for _, members in self.groups(actors) for a in members]   # table order
        whole = mcp_urls(ordered)
        for index, url in enumerate(whole, start=1):
            part = f", part {index} of {len(whole)}" if len(whole) > 1 else ""
            lines += [f"Every Actor on this page{part}:", "", "```text", url, "```", ""]
        for name, members in self.groups(actors):
            if not name or len(members) < 2 or len(members) == len(actors):
                continue
            urls = mcp_urls(members)
            for index, url in enumerate(urls, start=1):
                part = f", part {index} of {len(urls)}" if len(urls) > 1 else ""
                lines += [f"{name} only ({plural(len(members), 'Actor')}{part}):", "", "```text", url, "```", ""]
        lines += [f"For a single Actor, put its tool name from the table after `{MCP}?tools=`; for several, separate the names with commas.", "",
                  "## Add the URL to your client", ""]
        lines += self.client_setup(whole[0])
        return "\n".join(lines).rstrip() + "\n"


# max.../limit... fields that count things fetched (2026-12-22 preview: maxReviews 500 and maxCrawlPages 500 slipped
# past content.NOT_A_CAP, which reads "view" and "age" inside those names as filters)
COUNT_CAP = re.compile(r"^(max|limit)[A-Za-z]*?(Items|Results|Reviews|Pages|Posts|Comments|Videos|Places|Companies|Products|"
                       r"Profiles|Jobs|Listings|Records|Rows|Urls|Tweets|Pins|Ads|Hotels|Properties|Leads|Contacts|Answers|"
                       r"Questions|Articles|Events|Users|Channels|Images|Entries|Per[A-Z][A-Za-z]*)$")


def notebook_input(actor, run_input):
    """The example input with every count cap lowered to NOTEBOOK_ROWS (a first run should cost cents): the Actor's
    documented caps (content.limit_fields) and any integer field named max.../limit... that the schema does not mark
    as a filter (content.NOT_A_CAP). Never below the field's own minimum. Returns (input, capped field names)."""
    props = (actor.get("input_schema") or {}).get("properties") or {}
    keys = [f["field"] for f in facts.limit_fields(actor)]
    keys += [k for k, v in run_input.items() if k not in keys and isinstance(v, int) and not isinstance(v, bool)
             and (COUNT_CAP.search(k) or (facts.LIMIT_FIELD.search(k) and not facts.NOT_A_CAP.search(k)))]
    out, capped = dict(run_input), []
    for key in keys:
        prop = props.get(key) if isinstance(props.get(key), dict) else {}
        floor = prop.get("minimum") if isinstance(prop.get("minimum"), int) else 1
        target = max(NOTEBOOK_ROWS, floor)
        current = out.get(key)
        if not isinstance(current, int) or isinstance(current, bool) or current > target:
            out[key] = target
            capped.append(key)
    return out, capped


def md_cell(lines):
    text = "\n".join(lines)
    return {"cell_type": "markdown", "metadata": {}, "source": [line + "\n" for line in text.split("\n")[:-1]] + [text.split("\n")[-1]]}


def code_cell(lines):
    text = "\n".join(lines)
    parts = text.split("\n")
    return {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [],
            "source": [line + "\n" for line in parts[:-1]] + [parts[-1]]}


def example_titles(checkout):
    """(folder, title) of the runnable examples kept in the repository, from each example README's first heading."""
    out = []
    for readme in sorted(Path(checkout).glob("examples/*/README.md")):
        if readme.is_symlink():
            continue
        first = readme.read_text(encoding="utf-8").split("\n", 1)[0]
        match = re.match(r"^#\s+(.+?)\s*$", first)
        if match and re.fullmatch(r"[a-z0-9][a-z0-9-]*", readme.parent.name):
            out.append((readme.parent.name, match.group(1)))
    return out


def read_json(path):
    try:
        value = json.loads(Path(path).read_text(encoding="utf-8")) if Path(path).is_file() else {}
    except (ValueError, OSError):
        return {}
    return value if isinstance(value, dict) else {}


def front_page_due(checkout, today):
    """True when today's front-page change has not been made yet."""
    return read_json(Path(checkout) / PACE_FILE).get("date") != today


ALT_FILE = ".sync/alt-titles.json"


def alt_titles(org, checkout, due, source=None):
    """Alternative Actor page titles, as (titles by Actor name, file text to commit or None).

    The titles in force are the ones committed in the repository (ALT_FILE), so every runner of this code builds the
    same pages. New titles come from the operator's `source` export (entries of this organization only) and are taken
    only on a day the front page is due, so they travel in that day's paced change."""
    committed = read_json(Path(checkout) / ALT_FILE).get("titles")
    committed = {k: v for k, v in committed.items() if isinstance(k, str) and isinstance(v, str)} if isinstance(committed, dict) else {}
    if not due or not source:
        return committed, None
    entries = read_json(source).get("actors")
    if not isinstance(entries, dict):
        return committed, None
    own = org["apify_username"].lower()
    fresh = {}
    for entry in entries.values():
        if (isinstance(entry, dict) and str(entry.get("org", "")).lower() == own and isinstance(entry.get("name"), str)
                and isinstance(entry.get("altTitle"), str)):
            fresh[entry["name"]] = entry["altTitle"]
    if fresh == committed:
        return committed, None
    return fresh, json_text({"schema_version": 1, "titles": dict(sorted(fresh.items()))})


def front_files(site, checkout, today, topics_per_day=TOPICS_PER_DAY, extra=None):
    """Files for README.md, mcp/<topic>.md, `extra` paced files and the pace record, or nothing when today's change
    was already made. Returns (files, status) with status one of: deferred, unchanged, updated."""
    checkout = Path(checkout)
    pace = read_json(checkout / PACE_FILE)
    if pace.get("date") == today:
        return {}, "deferred"
    page = FrontPage(site, example_titles(checkout))
    slugs = [t["slug"] for t in page.topics]
    published = [s for s in (pace.get("topics") or []) if s in slugs]
    if pace.get("date"):
        # Not the first front-page change: add the next topics in order (biggest first).
        published += [s for s in slugs if s not in published][:max(0, topics_per_day)]
    published = [s for s in slugs if s in published]
    notebook = page.notebook()
    notebook_url = page.notebook_url() if notebook else None
    files = {"README.md": page.readme(set(published), notebook_url)}
    if notebook:
        files[NOTEBOOK] = notebook
    for topic in page.topics:
        if topic["slug"] in published:
            files[f"{TOPIC_DIR}/{topic['slug']}.md"] = page.topic_file(topic)
    files.update(extra or {})

    def current(name):
        path = checkout / name
        return path.read_text(encoding="utf-8") if path.is_file() else None

    if all(current(name) == text for name, text in files.items()):
        return files, "unchanged"
    files[PACE_FILE] = json_text({"schema_version": 1, "date": today, "topics": published})
    return files, "updated"
