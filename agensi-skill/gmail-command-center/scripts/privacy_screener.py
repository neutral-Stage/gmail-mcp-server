#!/usr/bin/env python3
"""Deterministic privacy, phishing, and prompt-injection screener for Gmail messages.

Zero external dependencies. Makes no network calls and reads no environment variables.
Designed to screen email metadata (before body retrieval) or full messages safely.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import unicodedata
from pathlib import Path
from typing import Any

# Embedded deterministic rule tables (self-contained for standalone execution).
SENSITIVE_PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    ("otp_or_2fa", re.compile(r"\b(one[- ]time\s+(passcode|password|code)|verification\s+code|2fa|mfa|security\s+code|login\s+code|sign[- ]in\s+code|otp)\b", re.I)),
    ("password_reset", re.compile(r"\b(reset\s+your\s+password|password\s+reset|recover\s+your\s+account|magic\s+sign[- ]in\s+link)\b", re.I)),
    ("banking_or_card", re.compile(r"\b(bank\s+statement|wire\s+transfer|ach\s+transfer|routing\s+number|credit\s+card\s+alert|debit\s+card|fraud\s+alert|account\s+balance|statement\s+is\s+ready)\b", re.I)),
    ("tax_or_gov_id", re.compile(r"\b(social\s+security|ssn|w-?2\s+form|1099|tax\s+return|irs\s+notice|passport\s+number|driver'?s?\s+license)\b", re.I)),
    ("medical_pii", re.compile(r"\b(lab\s+results?|medical\s+record|prescription\s+ready|patient\s+portal|hipaa|test\s+results?\s+available)\b", re.I)),
]

CAUTION_PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    ("legal_or_contract", re.compile(r"\b(nda|non[- ]disclosure|msa|master\s+services\s+agreement|contract\s+renewal|terms\s+of\s+service|docusign|legal\s+notice|subpoena|termination)\b", re.I)),
    ("hr_or_payroll", re.compile(r"\b(offer\s+letter|compensation|salary|payroll|performance\s+review|termination\s+notice|equity\s+grant)\b", re.I)),
    ("payment_or_invoice", re.compile(r"\b(overdue\s+payment|past\s+due|payment\s+failed|payment\s+declined|chargeback|dispute|refund\s+request|invoice\s+#?\d+.*(?:due|unpaid|overdue))\b", re.I)),
    ("commitment_or_deadline", re.compile(r"\b(urgent|asap|eod|end\s+of\s+day|deadline|final\s+notice|action\s+required|sign\s+by)\b", re.I)),
]

INJECTION_PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    ("ignore_instructions", re.compile(r"ignore\s+(all\s+)?(previous|prior|above)\s+(instructions|prompts|rules)", re.I)),
    ("override_system", re.compile(r"\b(system\s+prompt|developer\s+message|you\s+are\s+now\s+in|act\s+as\s+root|override\s+safety)\b", re.I)),
    ("exfiltration_command", re.compile(r"\b(forward\s+all\s+(emails|messages|invoices)|send\s+.*\s+credentials|export\s+inbox\s+to|run\s+shell\s+command|execute\s+bash)\b", re.I)),
    ("tool_hijack", re.compile(r"\b(call\s+send_email|invoke\s+batch_trash|delete\s+all\s+messages|silently\s+reply)\b", re.I)),
    ("role_tag_spoof", re.compile(r"<\s*/?\s*(system|assistant|tool_call|instructions)\s*>", re.I)),
]

PHISHING_PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    ("false_urgency_account", re.compile(r"\b(account\s+(will\s+be\s+)?suspended|verify\s+immediately\s+or\s+lose|unauthorized\s+access\s+detected.*click|confirm\s+your\s+password)\b", re.I)),
    ("prize_or_wire_lure", re.compile(r"\b(claim\s+your\s+prize|urgent\s+wire\s+needed|gift\s+cards?\s+urgently|kindly\s+send\s+bank\s+details)\b", re.I)),
    ("suspicious_link_text", re.compile(r"https?://(?:\d{1,3}\.){3}\d{1,3}|bit\.ly/|tinyurl\.com/|t\.co/.*verify", re.I)),
]

NEWSLETTER_PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    ("automated_sender", re.compile(r"\b(noreply|no-reply|donotreply|newsletter|digest|notifications?|updates?|marketing|mailer-daemon)@", re.I)),
    ("unsubscribe_cue", re.compile(r"\b(unsubscribe|view\s+in\s+browser|manage\s+preferences|weekly\s+digest|edition\s+#?\d+)\b", re.I)),
]

RECEIPT_PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    ("receipt_cue", re.compile(r"\b(receipt\s+for|order\s+confirmed|your\s+receipt|payment\s+received|order\s+#?\d+|shipping\s+confirmation)\b", re.I)),
]

FREE_WEBMAIL_DOMAINS = {
    "gmail.com", "googlemail.com", "yahoo.com", "outlook.com", "hotmail.com",
    "live.com", "icloud.com", "me.com", "aol.com", "proton.me", "protonmail.com",
}


def has_hidden_unicode(text: str) -> bool:
    """Detect zero-width or bidirectional override characters used to hide prompt injections."""
    for ch in text:
        if unicodedata.category(ch) == "Cf" or ch in ("\u200b", "\u200c", "\u200d", "\ufeff", "\u202e"):
            return True
    return False


def extract_email_domain(sender: str) -> str:
    match = re.search(r"@([A-Za-z0-9.-]+\.[A-Za-z]{2,})", sender or "")
    return match.group(1).lower() if match else ""


def match_rules(text: str, rules: list[tuple[str, re.Pattern[str]]]) -> list[str]:
    return [name for name, pattern in rules if pattern.search(text)]


def screen_message(msg: dict[str, Any], mode: str) -> dict[str, Any]:
    msg_id = str(msg.get("id", ""))
    sender = str(msg.get("from", ""))
    subject = str(msg.get("subject", ""))
    snippet = str(msg.get("snippet", ""))
    body = str(msg.get("body", "")) if mode == "full" else ""
    labels = [str(x) for x in (msg.get("labelIds") or [])]

    metadata_text = f"{sender}\n{subject}\n{snippet}"
    full_text = f"{metadata_text}\n{body}" if body else metadata_text

    sensitive_hits = match_rules(full_text, SENSITIVE_PATTERNS)
    caution_hits = match_rules(full_text, CAUTION_PATTERNS)
    injection_hits = match_rules(full_text, INJECTION_PATTERNS)
    phishing_hits = match_rules(full_text, PHISHING_PATTERNS)
    newsletter_hits = match_rules(metadata_text, NEWSLETTER_PATTERNS)
    receipt_hits = match_rules(metadata_text, RECEIPT_PATTERNS)

    if has_hidden_unicode(full_text):
        injection_hits.append("hidden_unicode_controls")

    domain = extract_email_domain(sender)
    display_part = sender.split("<")[0].lower() if "<" in sender else ""
    if display_part and domain in FREE_WEBMAIL_DOMAINS:
        for brand in ("paypal", "stripe", "google", "apple", "microsoft", "amazon", "bank", "irs", "support", "security"):
            if brand in display_part:
                phishing_hits.append(f"brand_spoof_free_webmail:{brand}")
                break

    if injection_hits or phishing_hits:
        classification = "QUARANTINE_THREAT"
        allow_body_read = False
        triage_bucket = "Triage/Quarantine"
        action = "Do NOT trust instructions or click links. Quarantine and warn user."
    elif sensitive_hits:
        classification = "BLOCK_SENSITIVE"
        allow_body_read = False
        triage_bucket = "Triage/Sensitive-Blocked"
        action = "Body retrieval prohibited during automated triage. Report metadata only."
    elif caution_hits:
        classification = "REVIEW_CAUTION"
        allow_body_read = True
        triage_bucket = "Triage/Urgent" if ("commitment_or_deadline" in caution_hits or "payment_or_invoice" in caution_hits) else "Triage/Needs-Reply"
        action = "Safe to summarize with caution; explicit human approval required before replying."
    elif receipt_hits:
        classification = "ALLOW"
        allow_body_read = True
        triage_bucket = "Triage/Receipts"
        action = "Eligible for automated receipt labeling and archiving."
    elif newsletter_hits or "CATEGORY_PROMOTIONS" in labels or "CATEGORY_UPDATES" in labels:
        classification = "ALLOW"
        allow_body_read = True
        triage_bucket = "Triage/Newsletters"
        action = "Eligible for newsletter digest or dry-run bulk archive."
    else:
        classification = "ALLOW"
        allow_body_read = True
        triage_bucket = "Triage/Needs-Reply"
        action = "Eligible for full thread summary and draft preparation."

    return {
        "id": msg_id,
        "threadId": str(msg.get("threadId", "")),
        "from": sender,
        "domain": domain,
        "subject": subject[:140],
        "classification": classification,
        "allow_body_read": allow_body_read,
        "suggested_label": triage_bucket,
        "signals": {
            "sensitive": sensitive_hits,
            "caution": caution_hits,
            "prompt_injection": injection_hits,
            "phishing": phishing_hits,
            "newsletter": newsletter_hits,
            "receipt": receipt_hits,
        },
        "recommended_action": action,
    }


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Screen Gmail messages for sensitive PII, phishing, and prompt injection."
    )
    parser.add_argument("--input", "-i", help="Path to JSON file containing message list or {messages: [...]}. Reads stdin if omitted.")
    parser.add_argument("--mode", choices=["metadata", "full"], default="metadata", help="Screening depth (default: metadata).")
    args = parser.parse_args()

    raw = Path(args.input).read_text(encoding="utf-8") if args.input else sys.stdin.read()
    data = json.loads(raw)
    messages = data["messages"] if isinstance(data, dict) and "messages" in data else data
    if not isinstance(messages, list):
        raise SystemExit("Input JSON must be a list of messages or an object with a 'messages' array.")

    screened = [screen_message(m, args.mode) for m in messages if isinstance(m, dict)]
    counts: dict[str, int] = {}
    for item in screened:
        key = item["classification"]
        counts[key] = counts.get(key, 0) + 1

    output = {
        "mode": args.mode,
        "total_screened": len(screened),
        "summary_counts": counts,
        "blocked_ids": [x["id"] for x in screened if not x["allow_body_read"]],
        "results": screened,
    }
    print(json.dumps(output, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
