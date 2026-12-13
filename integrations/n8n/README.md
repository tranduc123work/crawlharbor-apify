# n8n Production Workflow Templates (Creator Hub Standard)

Import any JSON file in this folder into **n8n** (`Workflows -> Import from File` or `Import from URL` via Raw GitHub), attach an **HTTP Header Auth** credential (`Name: Authorization`, `Value: Bearer YOUR_APIFY_TOKEN`), connect **Slack** and **Google Sheets**, review the central **Settings** node, and activate.

Every template meets full **n8n Creator Hub (`creators.n8n.io`)** production criteria:
- **Dual Triggers & Central Config:** Both `scheduleTrigger` and `manualTrigger` feed one central `Set` policy node (no hunting inside code/HTTP nodes).
- **Resilient Error Handling & Quiet Exits:** Apify HTTP calls set `alwaysOutputData: true` + `onError: "continueErrorOutput"` routed to explicit `Stop and Error` alerts or safe fallbacks, while empty runs exit cleanly via `noOp` (zero dangling `IF` outputs or empty-run Slack noise).
- **Dual Deduplication & Scoring + `Switch` Routing:** Combines Apify `onlyNew: true` delta state with `$getWorkflowStaticData('global')` memory, scores records (`0–100`), and routes high-priority tiers to instant Slack + Google Sheets while bundling standard items into Sheets + daily Slack digests.
- **No Dummy IDs or Hardcoded Secrets:** All `Google Sheets` nodes use dropdown Resource Locators (`mode: "list"`), and all Apify links carry tracked `utm_source=n8n` attribution.

| Template | Actors Chained | Complexity | Production Automation Outcome |
|---|---|---|---|
| [01_sec_form_d_startup_funding_alerts.json](01_sec_form_d_startup_funding_alerts.json) | `#9 SEC EDGAR Form D` -> Clearbit -> `#4 B2B Domain Enrichment` | `39` nodes (`33` actions) | Daily SEC Rule 506 deal-flow engine: excludes pooled funds, scores deals (`0–100`), strictly matches startup domains inside a `splitInBatches` loop, enriches emails/DMARC/LinkedIn/tech stack, and routes `VIP` vs `Standard` to Slack + Google Sheets. |
| [02_multi_ats_hiring_to_b2b_domain_enrichment.json](02_multi_ats_hiring_to_b2b_domain_enrichment.json) | `#1 Multi-ATS Career Sites` -> Clearbit -> `#4 B2B Domain Enrichment` | `35` nodes (`31` actions) | B2B buying-signal pipeline: groups open roles across 7 ATS APIs / 50 built-in boards by company, verifies domains strictly past ATS hosts, enriches contacts + `linkedinUrls` + MX, and routes `Hot Account` vs `Pipeline` to Slack + Sheets. |
| [03_substack_daily_ai_digest.json](03_substack_daily_ai_digest.json) | `#8 Substack Archive` | `25` nodes (`21` actions) | Newsletter intelligence pipeline: dedupes free Substack posts, scores engagement + keyword matches (`0–100`), prepares `aiSummaryPrompt` chunks, and routes `Featured` vs bundled `Digest` reads to Slack + Sheets. |
| [04_multi_ats_live_hiring_signals_to_sheets.json](04_multi_ats_live_hiring_signals_to_sheets.json) | `#1 Multi-ATS Career Sites` | `25` nodes (`21` actions) | Multi-ATS hiring radar across 50 built-in tech boards + 7 ATS APIs: normalizes USD comp + skills + seniority (`0–100`) and routes `Priority Role` vs bundled `Standard Role` digests to Slack + Sheets. |
| [05_app_store_negative_review_alerts.json](05_app_store_negative_review_alerts.json) | `#2 Apple App Store Reviews` | `25` nodes (`21` actions) | Churn & crash monitor across multiple storefronts: filters strictly on `recordType === 'review'`, classifies `Stability/Crash`, `Billing`, and `Auth/Account` themes, and routes `P1 Critical` vs `P2 Feedback` to Slack + Sheets. |
| [06_uk_companies_house_due_diligence_sheets.json](06_uk_companies_house_due_diligence_sheets.json) | `#10 UK Companies House` | `25` nodes (`21` actions) | Automated UK KYB risk monitor: pulls officers, PSCs, charges, and filings, tracks company state changes via static data, scores insolvency/overdue flags (`0–100`), and routes `High Risk` escalations vs `Compliant` audits to Slack + Sheets. |
| [07_remote_tech_jobs_daily_slack_digest.json](07_remote_tech_jobs_daily_slack_digest.json) | `#3 Remote Tech Jobs` | `25` nodes (`21` actions) | 7-board remote jobs aggregator (`Remotive`, `RemoteOK`, `Himalayas`, `Arbeitnow`, `Jobicy`, `WeWorkRemotely`, `WorkingNomads`): scores `Worldwide` scope + transparent USD salary and routes `Spotlight` vs daily `Digest` to Slack + Sheets. |

## Required Credentials (Per Workflow)
1. **Apify API (`HTTP Header Auth`):** `Name` = `Authorization`, `Value` = `Bearer <YOUR_APIFY_TOKEN>`. Enable each referenced CrawlHarbor Actor in Apify Store first.
2. **Slack (`Slack OAuth2 API`):** Grant `chat:write` and `channels:read`, then invite your bot to the target channels configured in the central **Settings** node.
3. **Google Sheets (`Google Sheets OAuth2 API`):** Pick your Spreadsheet and Sheet tab via the dropdown (`mode: "list"`), matching Row 1 headers listed in each template's yellow Overview sticky note.
