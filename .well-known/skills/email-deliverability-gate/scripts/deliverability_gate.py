#!/usr/bin/env python3
"""Deterministic pre-send deliverability, compliance, and tone gate for Gmail drafts.

Zero external dependencies. Makes no network calls and reads no environment variables.
Scores cold outreach and reply drafts and returns SEND_READY, REVISE, or HOLD.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

SPAM_TRIGGERS = [
    "act now", "100% free", "guaranteed", "risk-free", "risk free", "limited time",
    "click here", "buy now", "order now", "no obligation", "winner", "urgent response",
    "double your", "make money fast", "free money", "exclusive deal", "lowest price",
    "congratulations", "instant approval", "no credit check", "100% satisfied",
]

AI_SLOP_PHRASES = [
    "i hope this email finds you well",
    "i hope you are doing well",
    "i trust this message finds you",
    "just circling back",
    "just bumping this to the top of your inbox",
    "synergy",
    "leverage cutting-edge",
    "game-changer",
    "unlock unprecedented",
    "delve into",
]

PLACEHOLDER_PATTERNS = [
    re.compile(r"\{\{[^}]+\}\}"),
    re.compile(r"\[(?:FIRST_NAME|LAST_NAME|NAME|COMPANY|DOMAIN|USER_NAME|YOUR_NAME|INSERT[^\]]*|TODO[^\]]*|TBD)\]", re.I),
    re.compile(r"<(?:NAME|COMPANY|EMAIL|LINK)>", re.I),
]

COMMITMENT_PATTERNS = [
    re.compile(r"\b(we\s+guarantee|legally\s+binding|i\s+approve\s+the\s+wire|confirmed\s+discount\s+of|we\s+accept\s+liability|signed\s+and\s+agreed)\b", re.I),
]

OPT_OUT_PATTERN = re.compile(
    r"\b(not\s+relevant|not\s+a\s+priority|let\s+me\s+know\s+if\s+not|opt\s+out|unsubscribe|won'?t\s+follow\s+up|reply\s+no|no\s+more\s+emails)\b",
    re.I,
)

URL_PATTERN = re.compile(r"https?://\S+", re.I)


def evaluate_draft(draft: dict[str, Any]) -> dict[str, Any]:
    mode = str(draft.get("mode", "cold")).lower()
    subject = str(draft.get("subject", "")).strip()
    body = str(draft.get("body", "")).strip()
    recipient = str(draft.get("to", "")).strip()
    verification = str(draft.get("verification_status", "not_applicable")).lower()

    score = 100
    blockers: list[dict[str, str]] = []
    warnings: list[dict[str, str]] = []

    words = re.findall(r"\b\w+(?:['’-]\w+)?\b", body)
    word_count = len(words)
    subject_words = re.findall(r"\b\w+\b", subject)
    urls = URL_PATTERN.findall(body)
    lower_combined = f"{subject}\n{body}".lower()

    # 1. Hard recipient / verification checks
    if not recipient or "@" not in recipient:
        blockers.append({"rule": "missing_recipient", "detail": "Recipient email address is missing or malformed."})
        score -= 40

    if mode == "cold":
        if verification in ("invalid", "undeliverable", "disposable", "bounced"):
            blockers.append({"rule": "invalid_email", "detail": f"Recipient verification status is '{verification}'. Do not stage or send."})
            score -= 50
        elif verification in ("risky", "catch_all", "unknown", "unverified"):
            warnings.append({"rule": "unverified_or_catch_all", "detail": f"Verification status is '{verification}'. Confirm catch-all risk before sending."})
            score -= 10

    # 2. Unfilled template placeholders -> automatic HOLD
    for pat in PLACEHOLDER_PATTERNS:
        matches = pat.findall(f"{subject} {body}")
        if matches:
            blockers.append({"rule": "unfilled_placeholder", "detail": f"Unfilled template placeholder(s) found: {', '.join(matches[:5])}"})
            score -= 35
            break

    # 3. Subject line hygiene
    if not subject:
        blockers.append({"rule": "empty_subject", "detail": "Subject line is empty."})
        score -= 25
    else:
        if len(subject) > 65:
            warnings.append({"rule": "long_subject", "detail": f"Subject is {len(subject)} chars (aim for <= 50 chars so it never truncates on mobile)."})
            score -= 8
        if mode == "cold" and len(subject_words) > 7:
            warnings.append({"rule": "wordy_cold_subject", "detail": f"Cold subject has {len(subject_words)} words (aim for 2-6 plain lowercase words)."})
            score -= 6
        if mode == "cold" and re.match(r"^(re|fwd)\s*:", subject, re.I):
            blockers.append({"rule": "deceptive_prefix", "detail": "Cold email uses deceptive 'Re:'/'Fwd:' subject prefix."})
            score -= 25
        alpha_chars = [c for c in subject if c.isalpha()]
        if len(alpha_chars) >= 6 and sum(1 for c in alpha_chars if c.isupper()) / len(alpha_chars) > 0.7:
            warnings.append({"rule": "all_caps_subject", "detail": "Subject is mostly ALL CAPS, which triggers spam filters."})
            score -= 12
        if "!!" in subject or "$$" in subject:
            warnings.append({"rule": "spam_punctuation", "detail": "Avoid repeated '!' or '$' symbols in the subject line."})
            score -= 10

    # 4. Body length & readability
    if word_count == 0:
        blockers.append({"rule": "empty_body", "detail": "Email body is empty."})
        score -= 40
    elif mode == "cold":
        if word_count > 150:
            warnings.append({"rule": "cold_email_too_long", "detail": f"Cold draft is {word_count} words (target 50-115 words for best reply rate)."})
            score -= 15
        elif word_count > 120:
            warnings.append({"rule": "cold_email_slightly_long", "detail": f"Cold draft is {word_count} words (tightening under 115 words improves replies)."})
            score -= 6
        elif word_count < 30:
            warnings.append({"rule": "cold_email_too_short", "detail": f"Cold draft is only {word_count} words; ensure hook + value + CTA are clear."})
            score -= 5

    # 5. Spam trigger phrases & generic AI slop
    hit_spam = [p for p in SPAM_TRIGGERS if p in lower_combined]
    if hit_spam:
        warnings.append({"rule": "spam_trigger_words", "detail": f"Spam-filter phrases detected: {', '.join(hit_spam[:5])}"})
        score -= min(24, 8 * len(hit_spam))

    hit_slop = [p for p in AI_SLOP_PHRASES if p in lower_combined]
    if hit_slop:
        warnings.append({"rule": "generic_ai_phrasing", "detail": f"Generic phrasing detected: {', '.join(hit_slop[:4])}. Replace with concrete context."})
        score -= min(18, 6 * len(hit_slop))

    # 6. Link density & cold CTA / opt-out hygiene
    if mode == "cold" and len(urls) > 1:
        warnings.append({"rule": "too_many_links", "detail": f"Found {len(urls)} links in cold email. Keep to 0-1 link to protect Gmail deliverability."})
        score -= 12

    if mode == "cold" and "?" not in body:
        warnings.append({"rule": "missing_cta_question", "detail": "No clear single-question CTA found. End with one low-friction question."})
        score -= 8

    if mode == "cold" and not OPT_OUT_PATTERN.search(body):
        warnings.append({"rule": "missing_opt_out", "detail": "Add a brief, plain-language opt-out line (e.g., 'Not relevant? Just let me know and I will close the loop.')."})
        score -= 8

    # 7. High-stakes commitment check (replies & outreach)
    for pat in COMMITMENT_PATTERNS:
        if pat.search(body):
            warnings.append({"rule": "binding_commitment", "detail": "Draft contains binding financial, legal, or liability language — requires explicit human review."})
            score -= 10
            break

    score = max(0, min(100, score))
    if blockers:
        verdict = "HOLD"
    elif score < 80 or len(warnings) >= 3:
        verdict = "REVISE"
    else:
        verdict = "SEND_READY"

    return {
        "to": recipient,
        "mode": mode,
        "verification_status": verification,
        "score": score,
        "verdict": verdict,
        "metrics": {
            "subject_chars": len(subject),
            "subject_words": len(subject_words),
            "body_words": word_count,
            "link_count": len(urls),
        },
        "blockers": blockers,
        "warnings": warnings,
    }


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Audit Gmail drafts for deliverability, spam triggers, placeholders, and compliance."
    )
    parser.add_argument("--input", "-i", help="Path to JSON draft object or array of drafts. Reads stdin if omitted.")
    args = parser.parse_args()

    raw = Path(args.input).read_text(encoding="utf-8") if args.input else sys.stdin.read()
    data = json.loads(raw)
    drafts = data if isinstance(data, list) else [data]
    results = [evaluate_draft(d) for d in drafts if isinstance(d, dict)]

    summary = {
        "total": len(results),
        "send_ready": sum(1 for r in results if r["verdict"] == "SEND_READY"),
        "revise": sum(1 for r in results if r["verdict"] == "REVISE"),
        "hold": sum(1 for r in results if r["verdict"] == "HOLD"),
        "results": results,
    }
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
