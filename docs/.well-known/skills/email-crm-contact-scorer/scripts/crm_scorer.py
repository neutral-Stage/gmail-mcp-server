#!/usr/bin/env python3
"""Deterministic Gmail inbox-to-CRM contact deduplicator, scorer, and CSV exporter.

Zero external dependencies. Makes no network calls and reads no environment variables.
Processes output from extract_addresses / get_frequent_contacts into ranked CRM records.
"""

from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from collections import defaultdict
from pathlib import Path
from typing import Any

AUTOMATED_LOCAL_PARTS = {
    "noreply", "no-reply", "donotreply", "do-not-reply", "mailer-daemon", "postmaster",
    "notifications", "notification", "notify", "alerts", "alert", "updates", "update",
    "newsletter", "news", "digest", "marketing", "promo", "promotions", "bounce",
    "bounces", "automated", "auto", "robot", "bot", "calendar-notification", "daemon",
    "receipts", "billing", "invoices", "support-noreply", "hello-noreply",
}

AUTOMATED_SUBSTRINGS = (
    "noreply", "no-reply", "donotreply", "mailer-daemon", "unsubscribe",
    "bounce", "notifications@", "calendar-notification", "amazonses",
)

FREE_WEBMAIL_DOMAINS = {
    "gmail.com", "googlemail.com", "yahoo.com", "ymail.com", "outlook.com",
    "hotmail.com", "live.com", "msn.com", "icloud.com", "me.com", "mac.com",
    "aol.com", "proton.me", "protonmail.com", "fastmail.com", "zoho.com",
}

EMAIL_RE = re.compile(r"^[A-Za-z0-9._%+\-]+@([A-Za-z0-9.\-]+\.[A-Za-z]{2,})$")
FORMULA_PREFIXES = ("=", "+", "-", "@", "\t", "\r")


def is_automated(email: str) -> bool:
    """Return True when an email address belongs to an automated bot or system sender."""
    lower = email.lower()
    local = lower.split("@")[0]
    if local in AUTOMATED_LOCAL_PARTS:
        return True
    if any(sub in lower for sub in AUTOMATED_SUBSTRINGS):
        return True
    if "+" in local and any(tag in local for tag in ("unsubscribe", "bounce", "reply")):
        return True
    return False


def classify_tier(count: int) -> tuple[str, int]:
    """Map total touch frequency to a relationship tier label and base priority score."""
    if count >= 10:
        return ("Tier 1 - Core", 95)
    if count >= 4:
        return ("Tier 2 - Active", 80)
    if count >= 2:
        return ("Tier 3 - Warm", 60)
    return ("Tier 4 - Single Touch", 35)


def clean_name(raw_name: str, email: str) -> str:
    """Sanitize a contact display name or infer one from the local part of an email."""
    cleaned = re.sub(r'["\'<>]', "", raw_name or "").strip()
    if cleaned and "@" not in cleaned:
        return cleaned
    local = email.split("@")[0]
    parts = [p for p in re.split(r"[._\-+]+", local) if p and not p.isdigit()]
    return " ".join(p.capitalize() for p in parts[:3]) if parts else ""


def sanitize_csv_cell(value: Any) -> Any:
    """Prefix leading spreadsheet formula characters with an apostrophe to neutralize formula injection."""
    if isinstance(value, str) and value.startswith(FORMULA_PREFIXES):
        return "'" + value
    return value


def load_records(data: Any) -> list[dict[str, Any]]:
    """Extract a list of contact records from JSON list or wrapper object shapes."""
    if isinstance(data, dict):
        for key in ("contacts", "addresses", "items", "records"):
            if key in data and isinstance(data[key], list):
                return data[key]
    if isinstance(data, list):
        return data
    raise SystemExit("Input JSON must be a list or contain 'contacts'/'addresses'.")


def score_contacts(
    records: list[dict[str, Any]],
    my_domain: str = "",
    max_enrich: int = 25,
) -> dict[str, Any]:
    """Deduplicate raw contact entries, filter noise/internal domains, and rank human leads."""
    merged: dict[str, dict[str, Any]] = {}
    excluded_automated = 0
    excluded_internal = 0
    excluded_invalid = 0
    my_domain_norm = my_domain.strip().lower().lstrip("@")

    for rec in records:
        if not isinstance(rec, dict):
            continue
        email = str(rec.get("email", "")).strip().lower()
        match = EMAIL_RE.match(email)
        if not match:
            excluded_invalid += 1
            continue
        domain = match.group(1).lower()

        if my_domain_norm and domain == my_domain_norm:
            excluded_internal += 1
            continue
        if is_automated(email):
            excluded_automated += 1
            continue

        count = int(rec.get("count", 1) or 1)
        name = clean_name(str(rec.get("name", "")), email)
        if email in merged:
            merged[email]["touch_count"] += count
            if not merged[email]["name"] and name:
                merged[email]["name"] = name
        else:
            merged[email] = {
                "email": email,
                "name": name,
                "domain": domain,
                "touch_count": count,
                "is_corporate": domain not in FREE_WEBMAIL_DOMAINS,
            }

    domain_counts: dict[str, int] = defaultdict(int)
    for item in merged.values():
        if item["is_corporate"]:
            domain_counts[item["domain"]] += item["touch_count"]

    ranked: list[dict[str, Any]] = []
    for item in merged.values():
        tier, base_score = classify_tier(item["touch_count"])
        corp_bonus = 5 if item["is_corporate"] else 0
        domain_bonus = min(5, domain_counts.get(item["domain"], 0) // 5) if item["is_corporate"] else 0
        score = min(100, base_score + corp_bonus + domain_bonus)
        ranked.append({
            "email": item["email"],
            "name": item["name"],
            "domain": item["domain"],
            "account_type": "corporate" if item["is_corporate"] else "personal_webmail",
            "touch_count": item["touch_count"],
            "relationship_tier": tier,
            "priority_score": score,
            "enrich_company_eligible": item["is_corporate"],
        })

    ranked.sort(key=lambda r: (-r["priority_score"], -r["touch_count"], r["email"]))

    seen_domains: set[str] = set()
    enrichment_domains: list[str] = []
    for r in ranked:
        if r["enrich_company_eligible"] and r["domain"] not in seen_domains:
            seen_domains.add(r["domain"])
            enrichment_domains.append(r["domain"])
            if len(enrichment_domains) >= max_enrich:
                break

    return {
        "summary": {
            "raw_input_count": len(records),
            "clean_human_contacts": len(ranked),
            "corporate_contacts": sum(1 for r in ranked if r["account_type"] == "corporate"),
            "personal_webmail_contacts": sum(1 for r in ranked if r["account_type"] == "personal_webmail"),
            "unique_corporate_domains": len(domain_counts),
            "excluded_automated": excluded_automated,
            "excluded_internal": excluded_internal,
            "excluded_invalid": excluded_invalid,
        },
        "recommended_company_enrichment_batch": enrichment_domains,
        "contacts": ranked,
    }


def write_csv(contacts: list[dict[str, Any]], path: Path) -> None:
    """Export ranked CRM contacts to an RFC 4180 formula-safe CSV file."""
    fields = [
        "email", "name", "domain", "account_type",
        "touch_count", "relationship_tier", "priority_score", "enrich_company_eligible",
    ]
    safe_rows = [{k: sanitize_csv_cell(row.get(k, "")) for k in fields} for row in contacts]
    with path.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=fields)
        writer.writeheader()
        writer.writerows(safe_rows)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Deduplicate and score Gmail contacts into a CRM dataset and enrichment batch."
    )
    parser.add_argument("--input", "-i", help="Path to JSON output from extract_addresses or get_frequent_contacts.")
    parser.add_argument("--my-domain", default="", help="Exclude your own internal company domain (e.g. mycompany.example).")
    parser.add_argument("--max-enrich", type=int, default=25, help="Max corporate domains to queue for enrichment (default: 25).")
    parser.add_argument("--csv-out", help="Optional path to export ranked contacts CSV.")
    args = parser.parse_args()

    raw = Path(args.input).read_text(encoding="utf-8") if args.input else sys.stdin.read()
    records = load_records(json.loads(raw))
    result = score_contacts(records, my_domain=args.my_domain, max_enrich=args.max_enrich)

    if args.csv_out:
        write_csv(result["contacts"], Path(args.csv_out))
        result["csv_exported_to"] = args.csv_out

    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
