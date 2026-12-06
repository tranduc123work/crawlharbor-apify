# CrawlHarbor — Pure-HTTP Web Data Actors, n8n Templates & Apify MCP Suite

**CrawlHarbor** builds lightweight, pure-HTTP Apify Actors (`256 MB` RAM, zero headless browsers, zero residential proxy bloat) engineered for **n8n automations**, **AI agents (MCP)**, **B2B lead generation**, **recruiting intelligence**, and **Pay-Per-Event** transparency.

- **Apify Store Profile:** [apify.com/crawlharbor](https://apify.com/crawlharbor?utm_source=github&utm_medium=readme&utm_campaign=crawlharbor_showcase)
- **Hosted MCP Server (All 10 Live Public Actors):**
  `https://mcp.apify.com/?tools=actors,docs,crawlharbor/sec-edgar-form-d-scraper,crawlharbor/multi-ats-career-sites-jobs-api,crawlharbor/uk-companies-house-registry-scraper,crawlharbor/apple-app-store-reviews-scraper,crawlharbor/remote-tech-jobs-aggregator,crawlharbor/b2b-domain-contact-tech-enrichment,crawlharbor/substack-newsletter-archive-scraper,crawlharbor/google-play-store-apps-reviews,crawlharbor/luma-events-organizers-scraper,crawlharbor/chrome-web-store-extensions-leads`
- **LLM Catalog Discovery:** [`llms.txt`](llms.txt)

---

## Live Public Actors on Apify Store (`10 / 10` Live)

All Actors below run on `256 MB` pure HTTP with `onlyNew` delta Key-Value Store deduplication built in:

| Actor | Best For | Pricing (PPE) | Live Apify Store | Ready n8n / Quickstart |
|---|---|---|---|---|
| **SEC EDGAR Form D & Startup Funding Scraper** | Newly funded US startups, offering totals, SAFE valuation notes, executive contacts & phones | `$0.01` start + `$0.004`/filing | [Open Actor](https://apify.com/crawlharbor/sec-edgar-form-d-scraper?utm_source=github&utm_medium=readme&utm_campaign=crawlharbor_showcase) | [SEC Form D -> Slack](integrations/n8n/01_sec_form_d_startup_funding_alerts.json) |
| **Multi-ATS Career Sites Jobs Scraper (7 Platforms)** | Hiring signals from Greenhouse, Lever, Ashby, Workable, SmartRecruiters, Recruitee, Personio + 35 built-in tech boards | `$0.01` start + `$0.004`/job | [Open Actor](https://apify.com/crawlharbor/multi-ats-career-sites-jobs-api?utm_source=github&utm_medium=readme&utm_campaign=crawlharbor_showcase) | [ATS Jobs -> Google Sheets](integrations/n8n/04_multi_ats_live_hiring_signals_to_sheets.json) |
| **B2B Domain Contact, DNS/MX & Tech Stack Enricher** | Domain emails, phones, LinkedIn/GitHub URLs, Google Workspace / M365 MX detection & tech stack | `$0.01` start + `$0.005`/domain | [Open Actor](https://apify.com/crawlharbor/b2b-domain-contact-tech-enrichment?utm_source=github&utm_medium=readme&utm_campaign=crawlharbor_showcase) | [ATS -> B2B Domain Sheets](integrations/n8n/02_multi_ats_hiring_to_b2b_domain_enrichment.json) |
| **UK Companies House Registry & Officers Scraper** | UK company status, SIC codes, active/resigned directors, PSCs & registered mortgages without an API key | `$0.01` start + `$0.003`/company | [Open Actor](https://apify.com/crawlharbor/uk-companies-house-registry-scraper?utm_source=github&utm_medium=readme&utm_campaign=crawlharbor_showcase) | [UK KYB -> Google Sheets](integrations/n8n/06_uk_companies_house_due_diligence_sheets.json) |
| **Apple App Store Metadata & Reviews Scraper** | Multi-country iOS/macOS app details + `mostRecent` / `mostHelpful` reviews (breaks the 500 RSS cap) | `$0.005` start + `$0.00009`/item (`$0.09/1K`) | [Open Actor](https://apify.com/crawlharbor/apple-app-store-reviews-scraper?utm_source=github&utm_medium=readme&utm_campaign=crawlharbor_showcase) | [1–2★ Reviews -> Slack](integrations/n8n/05_app_store_negative_review_alerts.json) |
| **Google Play Store Metadata & Deep Reviews Scraper** | Paginated Android reviews (`batchexecute` RPC up to 2,000/run), install brackets & `developerEmail` | `$0.005` start + `$0.0008`/item | [Open Actor](https://apify.com/crawlharbor/google-play-store-apps-reviews?utm_source=github&utm_medium=readme&utm_campaign=crawlharbor_showcase) | [Sample JSON/CSV](examples/samples/google_play_reviews_sample.csv) |
| **Substack Newsletters & Full-Text RAG Scraper** | Clean full-text newsletter issues, reader comments & engagement stats from custom Substack domains | `$0.005` start + `$0.003`/post | [Open Actor](https://apify.com/crawlharbor/substack-newsletter-archive-scraper?utm_source=github&utm_medium=readme&utm_campaign=crawlharbor_showcase) | [Substack AI Digest -> Slack](integrations/n8n/03_substack_daily_ai_digest.json) |
| **Luma (`lu.ma`) Events & Organizers Scraper** | Public Luma events by topic/city with guest counts, ticket flags, organizer socials & host LinkedIn | `$0.01` start + `$0.003`/event | [Open Actor](https://apify.com/crawlharbor/luma-events-organizers-scraper?utm_source=github&utm_medium=readme&utm_campaign=crawlharbor_showcase) | [MCP Tool Ready](integrations/mcp/README.md) |
| **Chrome Web Store Extensions & Developer Leads Scraper** | Active user counts, ratings, developer websites, support emails & EU trader contacts | `$0.005` start + `$0.003`/extension | [Open Actor](https://apify.com/crawlharbor/chrome-web-store-extensions-leads?utm_source=github&utm_medium=readme&utm_campaign=crawlharbor_showcase) | [Sample JSON/CSV](examples/samples/chrome_web_store_leads_sample.csv) |
| **Remote Tech Jobs Aggregator** | Deduplicated remote engineering, AI & design listings across Remotive, RemoteOK, Himalayas & Arbeitnow | `$0.005` start + `$0.002`/job | [Open Actor](https://apify.com/crawlharbor/remote-tech-jobs-aggregator?utm_source=github&utm_medium=readme&utm_campaign=crawlharbor_showcase) | [Remote Jobs -> Slack](integrations/n8n/07_remote_tech_jobs_daily_slack_digest.json) |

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
