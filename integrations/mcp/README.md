# CrawlHarbor — Apify MCP Server & AI Agents Guide

Connect **Claude Desktop, Cursor, Claude Code, VS Code, Windsurf, Codex CLI, or Antigravity** directly to CrawlHarbor's pure-HTTP Apify Actors using the official hosted **Apify MCP Server** (`https://mcp.apify.com/`).

Public GitHub Showcase & n8n Templates: [tranduc123work/crawlharbor-apify](https://github.com/tranduc123work/crawlharbor-apify)

No self-hosted MCP wrapper or extra proxy fees required — Apify natively exposes every Actor's `input_schema.json` and structured `output_schema.json` directly as typed AI tool calls with OAuth or API token authentication.

---

## 1. One-Command CLI Setup (Recommended)

Use the official `apify` CLI (`>= 1.14.0`) to wire your preferred AI coding client cleanly:

```bash
# Cursor (All 10 Live Public Actors)
apify mcp install cursor --tools actors,docs,crawlharbor/sec-edgar-form-d-scraper,crawlharbor/multi-ats-career-sites-jobs-api,crawlharbor/uk-companies-house-registry-scraper,crawlharbor/apple-app-store-reviews-scraper,crawlharbor/remote-tech-jobs-aggregator,crawlharbor/b2b-domain-contact-tech-enrichment,crawlharbor/substack-newsletter-archive-scraper,crawlharbor/google-play-store-apps-reviews,crawlharbor/luma-events-organizers-scraper,crawlharbor/chrome-web-store-extensions-leads

# Claude Code
apify mcp install claude-code --tools actors,docs,crawlharbor/sec-edgar-form-d-scraper,crawlharbor/multi-ats-career-sites-jobs-api,crawlharbor/uk-companies-house-registry-scraper,crawlharbor/apple-app-store-reviews-scraper,crawlharbor/remote-tech-jobs-aggregator,crawlharbor/b2b-domain-contact-tech-enrichment,crawlharbor/substack-newsletter-archive-scraper,crawlharbor/google-play-store-apps-reviews,crawlharbor/luma-events-organizers-scraper,crawlharbor/chrome-web-store-extensions-leads

# VS Code / Antigravity / Codex / Kiro
apify mcp install vscode --tools actors,crawlharbor/sec-edgar-form-d-scraper
apify mcp install antigravity --tools actors,crawlharbor/sec-edgar-form-d-scraper
```

---

## 2. Manual `mcp.json` / Claude Desktop Setup

Paste either [mcp_public_now.json](mcp_public_now.json) or [mcp_full_suite.json](mcp_full_suite.json) into your client's MCP configuration file:

```json
{
  "mcpServers": {
    "apify-crawlharbor": {
      "type": "http",
      "url": "https://mcp.apify.com/?tools=actors,docs,crawlharbor/sec-edgar-form-d-scraper,crawlharbor/multi-ats-career-sites-jobs-api,crawlharbor/uk-companies-house-registry-scraper"
    }
  }
}
```

- **OAuth Sign-In:** Leave headers empty and approve the Apify OAuth prompt when your AI client first connects.
- **Headless / Token Auth:** Add `"headers": { "Authorization": "Bearer <YOUR_APIFY_TOKEN>" }` if your client runs non-interactively.

---

## 3. All 10 CrawlHarbor MCP Tools

| # | Actor Tool Identifier | Store Status | Best AI Agent Prompt Trigger |
|---|---|---|---|
| **1** | `crawlharbor/multi-ats-career-sites-jobs-api` | Public | Query live engineering/sales roles across Greenhouse, Lever, Ashby, Workable, SmartRecruiters, Recruitee & Personio |
| **2** | `crawlharbor/apple-app-store-reviews-scraper` | Public | Analyze iOS 1–2 star pain points (`mostHelpful` / `mostRecent`) across countries via Web Catalog API + RSS |
| **3** | `crawlharbor/remote-tech-jobs-aggregator` | Public | Find newly posted remote tech & AI jobs across 4 boards |
| **4** | `crawlharbor/b2b-domain-contact-tech-enrichment` | Public | Enrich prospect domains with emails, phones, LinkedIn, Google/M365 MX & tech stack |
| **5** | `crawlharbor/chrome-web-store-extensions-leads` | Public | Source profitable Chrome extensions + developer contact emails/phones |
| **6** | `crawlharbor/google-play-store-apps-reviews` | Public | Pull deep paginated Android reviews + developer emails for product research |
| **7** | `crawlharbor/luma-events-organizers-scraper` | Public | Discover upcoming AI/startup meetups & host LinkedIn/website leads |
| **8** | `crawlharbor/substack-newsletter-archive-scraper` | Public | Fetch clean full-text newsletter archives for RAG & summarization |
| **9** | `crawlharbor/sec-edgar-form-d-scraper` | Public | Track newly funded US startups, SAFE notes, amounts raised & CEO phone/contacts |
| **10** | `crawlharbor/uk-companies-house-registry-scraper` | Public | Verify UK companies, SIC codes, addresses, active/resigned directors, PSCs & charges |

---

## 4. High-Value Agent Prompt Recipes

- **VC & Outbound Deal Sourcing:** *"Use `crawlharbor/sec-edgar-form-d-scraper` to pull the latest 10 Form D filings in California (`stateFilter: CA`) raising at least `$1,000,000`. Summarize each company, amount sold, SAFE valuation notes, and primary executive."*
- **Competitive Product Intelligence:** *"Use `crawlharbor/apple-app-store-reviews-scraper` on Notion (`1232780281`) with `sortBy: mostHelpful` and `maxRating: 2` in `us` and `gb` to cluster the top 5 user complaints."*
- **Hiring-Signal Prospecting:** *"Run `crawlharbor/multi-ats-career-sites-jobs-api` on `greenhouse:stripe` and `ashby:linear` filtering for `AI` roles and summarize team expansion focus areas."*
