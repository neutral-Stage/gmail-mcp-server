---
name: gmail-sender-intel
description: Turn Gmail sent history, search results, or pasted contact lists into a scored, enriched relationship CRM CSV and pre-meeting account intelligence briefs with 80+ company datapoints, person profiles, and Google and Trustpilot review reputation signals. Use when the user asks who emailed them, wants a CRM export from Gmail, asks to research a sender or prospect company, or wants a pre-meeting brief.
version: 1.0.0
summary: Convert Gmail contacts into a scored relationship CRM CSV enriched with 80+ company datapoints, person profiles, and Trustpilot/Google review intelligence.
when_to_use: |
  - User asks "who is this sender" or wants background research on an email/domain from their inbox
  - User wants to turn Gmail sent mail or search results into a CRM CSV or warm-contact list
  - User asks for a pre-meeting account brief combining past Gmail threads with company firmographics, Trustpilot reviews, or Google Maps ratings
  - Do NOT use for cold lead list building from scratch (use gmail-verified-outreach) or inbox labeling (use gmail-inbox-triage)
tags:
  - crm
  - company-enrichment
  - gmail
  - sales-intelligence
  - lead-enrichment
keywords:
  - gmail crm
  - sender intelligence
  - company enrichment
  - reverse email lookup
  - trustpilot reviews
use_cases:
  - Turn your last 200 sent Gmail messages into a ranked warm-network CRM CSV
  - Research an inbound sales or investor email before replying (title, headcount, funding, reviews)
  - Build a pre-call briefing combining past Gmail thread history with company news and Trustpilot reputation
  - Audit corporate domains in your inbox without wasting enrichment credits on noreply or personal webmail
---

# Gmail Sender Intel & Inbox-to-CRM Engine

Read `shared/safety-and-privacy.md`, `shared/gmail-mcp-reference.md`, and `shared/agensi-tools-playbook.md` before starting.

## Agensi Tools Used (No API Keys Needed)

- **The Companies API** (*Enrich the company behind an email address*) — 80+ firmographic datapoints directly from a sender's work email.
- **The Companies API** (*Enrich a company by domain — 80+ datapoints*) — industry, employee count, revenue range, location, tech stack, and social links.
- **Apollo** (*Enrich a person by email, LinkedIn URL or name + company*) — reverse email lookup for title, seniority, LinkedIn URL, and company role.
- **`agensi:google.serp.maps`** (*Google Maps places for a search*) — local business Google rating, review count, website, and location context.
- **`agensi:google.serp.organic`** (*Google search results*) — Trustpilot score and review themes (`site:trustpilot.com/review/<domain>`), plus recent company news, funding, or leadership changes.

## Mode Check

- **Connected Mode (`gmail-mcp-server` active):** Extract contacts directly with `get_frequent_contacts`, `extract_addresses`, `get_profile`, and `search_emails` / `get_thread`.
- **Standalone Mode:** Accept pasted email addresses, forwarded headers, a domain list, or a local CSV file, then run the exact same deterministic scoring and Agensi enrichment pipeline.

## Workflow A: Single-Sender / Pre-Meeting Account Brief

Use this when the user asks about a specific sender, incoming lead, vendor, or upcoming meeting contact (1–5 targets).

1. **Pull Internal Gmail Context (if connected):**
   - Run `search_emails({ query: "from:<email_or_domain> OR to:<email_or_domain>", maxResults: 10 })`.
   - Read up to 3 most recent non-sensitive threads via `get_thread({ threadId })` to capture past commitments, open questions, pricing discussed, and last touch date.
2. **Enrich Person & Company via Agensi Tools:**
   - Skip company enrichment if the sender uses free webmail (`gmail.com`, `outlook.com`, etc.), unless the user provides a company name or domain.
   - Call **The Companies API** (*Enrich the company behind an email address*) sending `email` (or *Enrich a company by domain — 80+ datapoints* if only a domain is known).
   - Call **Apollo** (*Enrich a person by email, LinkedIn URL or name + company*) sending `email` to retrieve job title, seniority, LinkedIn URL, and career context.
3. **Pull Public Reputation & News Signals:**
   - Call `agensi:google.serp.organic` with `q: "site:trustpilot.com/review/<domain>"` and `limit: 3` to inspect Trustpilot rating and recurring customer praise or pain points.
   - Call `agensi:google.serp.organic` with `q: "\"<company_name>\" (funding OR launch OR expansion OR partnership OR news)"` and `limit: 5` for recent business triggers.
   - If the company is a local/multi-location service business, also call `agensi:google.serp.maps` with `q: "<company_name> <city>"` for Google rating and review count.
   - If any lookup returns empty or fails, mark `"not found"` and move on (failed lookups cost nothing). Never invent metrics or reviews.
4. **Deliver the Account Intelligence Brief:**
   - **Contact Snapshot:** Name, Email, Title/Seniority, LinkedIn URL
   - **Company Profile:** Industry, Headcount, Revenue Range, HQ, Tech Stack, Domain
   - **Reputation & Public Signals:** Trustpilot summary (with URL), Google Maps rating/reviews (if local), Recent news triggers (with sources)
   - **Gmail Relationship History:** Total threads, last contact date, open commitments/questions
   - **Recommended Talking Points / Reply Angle:** 3 concrete, evidence-backed hooks
   - **Agensi Tool Cost Receipt**

## Workflow B: Bulk Inbox-to-CRM Export (`crm_contacts.csv`)

Use this when the user asks to turn their Gmail inbox or sent mail into a ranked, enriched CRM list.

1. **Identify User's Own Domain (if connected):**
   - Call `get_profile()` to detect the user's own email domain so internal teammates are excluded cleanly.
2. **Extract Raw Contacts:**
   - For warm relationships: call `get_frequent_contacts({ maxSent: 200 })`.
   - For topic/label-specific lists (e.g., all invoices, clients, investors, event leads): call `extract_addresses({ query, maxMessages: 200, fields: ["from", "to", "cc"] })`.
3. **Run Deterministic Filtering & Relationship Scoring:**
   Save the extracted JSON and run:
   ```bash
   python3 scripts/crm_scorer.py --input contacts.json --my-domain <user_domain> --max-enrich 25 --csv-out crm_contacts.csv
   ```
   This automatically:
   - Strips automated/noreply/bot addresses so zero balance is wasted.
   - Separates personal webmail from corporate domains.
   - Assigns relationship tiers (`Tier 1 - Core` through `Tier 4 - Single Touch`) and priority scores (`0–100`).
   - Outputs `recommended_company_enrichment_batch` (top unique corporate domains, capped at `max-enrich`).
4. **Confirm Paid Enrichment Plan First:**
   - Show the user the summary counts (clean human contacts found, bots removed, top corporate domains queued) and ask: *"Approve enriching these N unique corporate domains with The Companies API (and optionally top K contacts with Apollo)?"*
   - Never run bulk enrichment without explicit confirmation.
5. **Run Batched Enrichment & Merge CRM CSV:**
   - Batch **The Companies API** (*Enrich a company by domain — 80+ datapoints*) across the approved domains (up to 100 per batch).
   - If the user also requested executive titles/LinkedIn URLs, batch **Apollo** (*Enrich a person by email, LinkedIn URL or name + company*) on the approved top contacts.
   - Write the final enriched `crm_contacts.csv` with columns: `name, email, domain, account_type, touch_count, relationship_tier, priority_score, title, linkedin_url, company_name, industry, employee_count, revenue_range, location, tech_stack, trustpilot_or_review_note, enrichment_status`.
6. **Present Output:**
   - Top 10 ranked relationships table in chat
   - Saved `crm_contacts.csv` path and row count
   - Complete Agensi Tool Cost Receipt (hits, misses charged nothing, total cost).

## Hard Boundaries

- Never guess firmographics, funding numbers, LinkedIn URLs, or review ratings when a tool returns empty.
- Never enrich `noreply@`, automated notification addresses, or personal webmail domains for company data.
- Cap bulk enrichment at 50 companies per run unless the user explicitly approves a larger batch.
