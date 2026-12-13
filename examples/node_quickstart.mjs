/**
 * Minimal Node.js (>=18) quickstart using native fetch against Apify synchronous dataset endpoint.
 * Usage: APIFY_TOKEN=apify_api_... node examples/node_quickstart.mjs
 */

const token = process.env.APIFY_TOKEN;
if (!token) {
  console.error("Set APIFY_TOKEN environment variable first.");
  process.exit(1);
}

async function runActor(actorSlug, input) {
  const url = `https://api.apify.com/v2/acts/${encodeURIComponent(actorSlug)}/run-sync-get-dataset-items?token=${token}`;
  const res = await fetch(url, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(input),
  });
  if (!res.ok) {
    throw new Error(`Apify API error ${res.status}: ${await res.text()}`);
  }
  return res.json();
}

const filings = await runActor("crawlharbor~sec-edgar-form-d-scraper", {
  stateFilter: "CA",
  minOfferingUsd: 500000,
  fetchXmlDetails: true,
  maxItems: 3,
});
console.log("Latest SEC Form D filings:", filings.map((x) => ({ entity: x.entityName, usd: x.totalOfferingUsd, exec: x.primaryContactName })));

const reviews = await runActor("crawlharbor~apple-app-store-reviews-scraper", {
  appIds: ["1232780281"],
  countries: ["us"],
  sortBy: "mostHelpful",
  maxItems: 3,
});
console.log("Apple App Store reviews:", reviews.map((r) => ({ rating: r.rating, title: r.title })));
