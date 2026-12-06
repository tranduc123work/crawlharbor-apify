# n8n Ready-to-Import Workflow Templates (Creator Hub Standard)

Import any JSON file in this folder straight into **n8n** (`Workflows -> Import from File` or `Import from URL` via Raw GitHub), attach a clean **HTTP Header Auth** credential (`Name: Authorization`, `Value: Bearer YOUR_APIFY_TOKEN`), connect your Slack or Google Sheets output credential, and execute immediately.

All templates already include the top-left **yellow Overview & Setup Sticky Note (`### How it works` / `### Setup` / `### Customization`)**, section sticky notes, descriptive node titles, zero hardcoded tokens, and tracked `utm_source=n8n` links required for [creators.n8n.io](https://creators.n8n.io/) approval.

| Template | Actors Used | Ready Status | Automation Outcome |
|---|---|---|---|
| [01_sec_form_d_startup_funding_alerts.json](01_sec_form_d_startup_funding_alerts.json) | `#9 SEC EDGAR Form D` | **Live & Submittable Today** | Daily weekday Slack alerts for new US startups raising `$1M+` (with executive contacts & SAFE notes), deduplicated via `onlyNew: true`. |
| [04_multi_ats_live_hiring_signals_to_sheets.json](04_multi_ats_live_hiring_signals_to_sheets.json) | `#1 Multi-ATS Career Sites` | **Live & Submittable Today** | Daily weekday scan across 35 built-in top tech boards + 7 ATS APIs (Greenhouse, Lever, Ashby, Workable, etc.) logged into Google Sheets. |
| [05_app_store_negative_review_alerts.json](05_app_store_negative_review_alerts.json) | `#2 Apple App Store Reviews` | **Live & Submittable Today** | Daily monitor of 1–2★ iOS reviews (`mostRecent`, `onlyNew: true`) sending competitor/bug alerts directly to Slack from `$0.09/1K`. |
| [06_uk_companies_house_due_diligence_sheets.json](06_uk_companies_house_due_diligence_sheets.json) | `#10 UK Companies House` | **Live & Submittable Today** | On-demand KYB enrichment pulling company status, SIC codes, active directors, PSCs, and mortgages/charges without a GOV.UK API key. |
| [07_remote_tech_jobs_daily_slack_digest.json](07_remote_tech_jobs_daily_slack_digest.json) | `#3 Remote Tech Jobs` | **Live & Submittable Today** | Daily morning digest of deduplicated remote AI/engineering jobs across Remotive, RemoteOK, Himalayas & Arbeitnow sent to Slack. |
| [02_multi_ats_hiring_to_b2b_domain_enrichment.json](02_multi_ats_hiring_to_b2b_domain_enrichment.json) | `#1 Multi-ATS Jobs` → `#4 B2B Domain Enrichment` | **Live & Submittable Today** | Pulls open roles across 7 ATS platforms, extracts unique company domains, enriches emails/MX/tech stack, and appends clean rows to Google Sheets. |
| [03_substack_daily_ai_digest.json](03_substack_daily_ai_digest.json) | `#8 Substack Archive` | **Live & Submittable Today** | Daily morning fetch of new public Substack issues formatted as clean RAG/summary prompts and delivered to Slack. |
