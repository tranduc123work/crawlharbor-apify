# CrawlHarbor — Pure-HTTP Web Data Actors, n8n Templates & Apify MCP Suite

**CrawlHarbor** builds lightweight, pure-HTTP Apify Actors (`256 MB` RAM, zero headless browsers, zero residential proxy bloat) engineered for **n8n automations**, **AI agents (MCP)**, **B2B lead generation**, **recruiting intelligence**, and **unlimited Paid scaling (`maxItems = 0`)** with transparent Pay-Per-Event pricing *(Free Apify plans preview `50` items cleanly in Demo Mode)*.

- **Apify Store Profile:** [apify.com/crawlharbor](https://apify.com/crawlharbor?utm_source=github&utm_medium=readme&utm_campaign=crawlharbor_showcase)
- **Hosted MCP Server (All 10 Live Public Actors):**
  `https://mcp.apify.com/?tools=actors,docs,crawlharbor/sec-edgar-form-d-scraper,crawlharbor/multi-ats-career-sites-jobs-api,crawlharbor/uk-companies-house-registry-scraper,crawlharbor/apple-app-store-reviews-scraper,crawlharbor/remote-tech-jobs-aggregator,crawlharbor/b2b-domain-contact-tech-enrichment,crawlharbor/substack-newsletter-archive-scraper,crawlharbor/google-play-store-apps-reviews,crawlharbor/luma-events-organizers-scraper,crawlharbor/chrome-web-store-extensions-leads`
- **LLM Catalog Discovery:** [`llms.txt`](llms.txt)

---

## Live Public Actors on Apify Store (`10 / 10` Live)

All Actors below run on `256 MB` pure HTTP with inline `onlyNew` delta Key-Value Store deduplication and streaming dataset pushes:

| Actor | Best For | Pricing (Free/Bronze PPE) | Live Apify Store | Ready n8n / Quickstart |
|---|---|---|---|---|
| **SEC EDGAR Form D Scraper — Startup Funding & Filings API** | Newly funded US startups (`excludePooledFunds`), `totalOfferingUsd`, `soldRatioPct`, SAFE notes & executive rosters (slides past `10K` hits) | `$0.005` start + `$0.0025`/filing | [Open Actor](https://apify.com/crawlharbor/sec-edgar-form-d-scraper?utm_source=github&utm_medium=readme&utm_campaign=crawlharbor_showcase) | [SEC Form D -> Slack](integrations/n8n/01_sec_form_d_startup_funding_alerts.json) |
| **Greenhouse, Lever & Ashby Jobs Scraper — 7 Career Sites** | Hiring signals from Greenhouse, Lever, Ashby, Workable, SmartRecruiters, Recruitee, Personio + `50` built-in tech/AI boards with salaries & skills | `$0.005` start + `$0.0018`/job | [Open Actor](https://apify.com/crawlharbor/multi-ats-career-sites-jobs-api?utm_source=github&utm_medium=readme&utm_campaign=crawlharbor_showcase) | [ATS Jobs -> Google Sheets](integrations/n8n/04_multi_ats_live_hiring_signals_to_sheets.json) |
| **Website Contact Scraper, Email Extractor & Tech Stack API** | Decoded emails (`cfemail`/`[at]`), phones, LinkedIn/X/GitHub/YouTube, Google Workspace / M365 MX & DMARC + `45+` tech stack | `$0.005` start + `$0.004`/domain | [Open Actor](https://apify.com/crawlharbor/b2b-domain-contact-tech-enrichment?utm_source=github&utm_medium=readme&utm_campaign=crawlharbor_showcase) | [ATS -> B2B Domain Sheets](integrations/n8n/02_multi_ats_hiring_to_b2b_domain_enrichment.json) |
| **UK Companies House Scraper — Directors, PSCs, SIC & Charges** | UK company status, SIC codes, accounts due dates, active directors, PSCs & registered mortgages without an API key | `$0.005` start + `$0.0025`/company | [Open Actor](https://apify.com/crawlharbor/uk-companies-house-registry-scraper?utm_source=github&utm_medium=readme&utm_campaign=crawlharbor_showcase) | [UK KYB -> Google Sheets](integrations/n8n/06_uk_companies_house_due_diligence_sheets.json) |
| **Apple App Store Scraper — iOS Reviews, Ratings & Charts API** | Multi-country iOS/macOS app details, Top Free/Paid/Grossing charts & unlimited reviews across 4 sorts (`mostRecent`/`mostCritical`/`mostFavorable`) | `$0.005` start + `$0.00008`/item (`$0.085/1K`) | [Open Actor](https://apify.com/crawlharbor/apple-app-store-reviews-scraper?utm_source=github&utm_medium=readme&utm_campaign=crawlharbor_showcase) | [1–2★ Reviews -> Slack](integrations/n8n/05_app_store_negative_review_alerts.json) |
| **Google Play Store Scraper — Android Reviews, Ratings & API** | Unlimited paginated Android reviews (`batchexecute` RPC, developer replies & criterias), 1–5★ histograms & `developerEmail` | `$0.005` start + `$0.00009`/item (`$0.095/1K`) | [Open Actor](https://apify.com/crawlharbor/google-play-store-apps-reviews?utm_source=github&utm_medium=readme&utm_campaign=crawlharbor_showcase) | [Sample JSON/CSV](examples/samples/google_play_reviews_sample.csv) |
| **Substack Scraper — Newsletter Posts, Comments & RAG API** | Clean RAG/Markdown newsletter archives, cursor-paginated global topic search, category leaderboards & nested reader comments | `$0.005` start + `$0.0015`/post | [Open Actor](https://apify.com/crawlharbor/substack-newsletter-archive-scraper?utm_source=github&utm_medium=readme&utm_campaign=crawlharbor_showcase) | [Substack AI Digest -> Slack](integrations/n8n/03_substack_daily_ai_digest.json) |
| **Luma (`lu.ma`) Events Scraper — Organizers, Hosts & Leads** | Public Luma events by topic/city/calendar/URL with GPS coords, itemized ticket tiers, full descriptions & host social links | `$0.005` start + `$0.0025`/event | [Open Actor](https://apify.com/crawlharbor/luma-events-organizers-scraper?utm_source=github&utm_medium=readme&utm_campaign=crawlharbor_showcase) | [MCP Tool Ready](integrations/mcp/README.md) |
| **Chrome Web Store Scraper — Extensions, Reviews & Dev Leads** | Active users, ratings, validated websites, EU DSA emails/phones & reviews backed by official 51-shard sitemap deep discovery (`420K+` catalog) | `$0.005` start + `$0.002`/extension | [Open Actor](https://apify.com/crawlharbor/chrome-web-store-extensions-leads?utm_source=github&utm_medium=readme&utm_campaign=crawlharbor_showcase) | [Sample JSON/CSV](examples/samples/chrome_web_store_leads_sample.csv) |
| **Remote Tech & AI Jobs Scraper — 7 Developer Boards** | Deduplicated remote roles across Remotive, RemoteOK, Himalayas, Arbeitnow, Jobicy, WeWorkRemotely & WorkingNomads with `remoteScope` & USD salaries | `$0.005` start + `$0.0012`/job | [Open Actor](https://apify.com/crawlharbor/remote-tech-jobs-aggregator?utm_source=github&utm_medium=readme&utm_campaign=crawlharbor_showcase) | [Remote Jobs -> Slack](integrations/n8n/07_remote_tech_jobs_daily_slack_digest.json) |

---

## Ready-to-Import n8n Templates (`integrations/n8n/`) — All 7 Live Today

Every workflow follows n8n Creator Hub standards: top-left yellow Overview & Setup sticky note, zero hardcoded credentials (`HTTP Header Auth`), clean formatting `Code` nodes, and verified field mappings.

**Quick Import via URL in n8n** (`Workflows -> Import from URL`):
- **SEC EDGAR Form D Funding Alerts -> Slack:**
  `https://raw.githubusercontent.com/tranduc123work/crawlharbor-apify/main/integrations/n8n/01_sec_form_d_startup_funding_alerts.json`
- **Multi-ATS Hiring -> B2B Domain & MX Enrichment -> Sheets:**
  `https://raw.githubusercontent.com/tranduc123work/crawlharbor-apify/main/integrations/n8n/02_multi_ats_hiring_to_b2b_domain_enrichment.json`
- **Substack Archive Daily AI Digest -> Slack:**
  `https://raw.githubusercontent.com/tranduc123work/crawlharbor-apify/main/integrations/n8n/03_substack_daily_ai_digest.json`
- **Multi-ATS Live AI Hiring Signals -> Google Sheets:**
  `https://raw.githubusercontent.com/tranduc123work/crawlharbor-apify/main/integrations/n8n/04_multi_ats_live_hiring_signals_to_sheets.json`
- **Apple App Store 1–2★ Review Alerts -> Slack:**
  `https://raw.githubusercontent.com/tranduc123work/crawlharbor-apify/main/integrations/n8n/05_app_store_negative_review_alerts.json`
- **UK Companies House KYB Due Diligence -> Google Sheets:**
  `https://raw.githubusercontent.com/tranduc123work/crawlharbor-apify/main/integrations/n8n/06_uk_companies_house_due_diligence_sheets.json`
- **Remote Tech & AI Jobs Digest -> Slack:**
  `https://raw.githubusercontent.com/tranduc123work/crawlharbor-apify/main/integrations/n8n/07_remote_tech_jobs_daily_slack_digest.json`

See [integrations/n8n/README.md](integrations/n8n/README.md) for setup details.

---

## Apify MCP Server Integration (`integrations/mcp/`)

Connect **Cursor**, **Claude Code**, **Claude Desktop**, **VS Code**, **Windsurf**, or **Antigravity** directly via Apify's official hosted MCP server:

```bash
apify mcp install cursor --tools actors,docs,crawlharbor/sec-edgar-form-d-scraper,crawlharbor/multi-ats-career-sites-jobs-api,crawlharbor/uk-companies-house-registry-scraper,crawlharbor/apple-app-store-reviews-scraper,crawlharbor/remote-tech-jobs-aggregator,crawlharbor/b2b-domain-contact-tech-enrichment,crawlharbor/substack-newsletter-archive-scraper,crawlharbor/google-play-store-apps-reviews,crawlharbor/luma-events-organizers-scraper,crawlharbor/chrome-web-store-extensions-leads
```

Ready JSON configs & prompt recipes live in [integrations/mcp/README.md](integrations/mcp/README.md).

---

## Python / Node.js Quickstarts & Sample Data (`examples/`)

Inspect real Cloud Run output samples (`CSV` & `JSON`) in [`examples/samples/`](examples/samples) and minimal clients in [`examples/python_quickstart.py`](examples/python_quickstart.py) and [`examples/node_quickstart.mjs`](examples/node_quickstart.mjs).
