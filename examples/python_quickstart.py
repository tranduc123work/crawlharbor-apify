"""Minimal Python quickstart examples for CrawlHarbor Apify Actors.

Install prerequisite:
    pip install apify-client

Set your token before running:
    set APIFY_TOKEN=apify_api_...   (Windows cmd)
    $env:APIFY_TOKEN="apify_api_..."  (PowerShell)
"""

from __future__ import annotations

import os
from apify_client import ApifyClient


def fetch_recent_form_d_filings(client: ApifyClient, state: str = "CA", limit: int = 5) -> list[dict]:
    run = client.actor("crawlharbor/sec-edgar-form-d-scraper").call(
        run_input={
            "stateFilter": state,
            "includeAmendments": False,
            "minOfferingUsd": 500000,
            "fetchXmlDetails": True,
            "maxItems": limit,
            "onlyNew": False,
        }
    )
    return list(client.dataset(run["defaultDatasetId"]).iterate_items())


def fetch_ats_jobs(client: ApifyClient, targets: list[str], query: str = "", limit: int = 10) -> list[dict]:
    run = client.actor("crawlharbor/multi-ats-career-sites-jobs-api").call(
        run_input={
            "targets": targets,
            "searchQuery": query,
            "maxItems": limit,
        }
    )
    return list(client.dataset(run["defaultDatasetId"]).iterate_items())


if __name__ == "__main__":
    token = os.getenv("APIFY_TOKEN")
    if not token:
        raise SystemExit("Set APIFY_TOKEN environment variable first.")
    apify = ApifyClient(token)

    print("=== Latest SEC Form D Filings ===")
    for row in fetch_recent_form_d_filings(apify, state="CA", limit=3):
        print(row.get("filedDate"), "|", row.get("entityName"), "|", row.get("totalOfferingUsd"), "|", row.get("primaryContactName"))

    print("\n=== Live Multi-ATS Open Roles ===")
    for job in fetch_ats_jobs(apify, ["greenhouse:stripe", "ashby:linear"], query="Engineer", limit=3):
        print(job.get("companyName"), "|", job.get("title"), "|", job.get("location"))
