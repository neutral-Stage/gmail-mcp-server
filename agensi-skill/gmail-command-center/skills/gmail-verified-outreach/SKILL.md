---
name: gmail-verified-outreach
description: End-to-end verified B2B and local-business prospecting pipeline that finds target companies, waterfalls work emails, runs mandatory SMTP and catch-all verification, pulls live Google Maps, Trustpilot, or news hooks, scores drafts with a deliverability gate, and stages approved drafts directly in Gmail. Use when the user asks to find leads, verify work emails, research prospects, write personalized cold outreach, or stage outreach drafts in Gmail.
version: 1.0.0
summary: Find prospects, waterfall and SMTP-verify work emails, pull live company and Trustpilot/Google review hooks, score deliverability, and stage verified Gmail drafts.
when_to_use: |
  - User asks to find prospects or local businesses, look up work emails, verify email addresses, and write personalized outreach
  - User supplies a list of target companies/domains and wants verified decision-maker emails plus Gmail drafts
  - User asks to audit or verify an outbound email list before launching a Gmail campaign
  - Do NOT use for triaging incoming mail (use gmail-inbox-triage) or replying to existing threads (use gmail-reply-copilot)
tags:
  - cold-email
  - lead-generation
  - email-verification
  - email-finder
  - gmail
keywords:
  - verified cold outreach
  - email waterfall
  - smtp email verification
  - gmail draft automation
  - local business leads
use_cases:
  - Find 20 local service businesses on Google Maps, locate owner work emails, verify deliverability, and stage Gmail drafts
  - Enrich a CSV of B2B target domains with verified decision-maker emails and Trustpilot or news hooks
  - Clean and catch-all verify a prospect list before writing a single Gmail draft to protect domain reputation
  - Score cold email drafts deterministically for spam triggers, word count, and compliance before staging
---

# Gmail Verified Outreach (Prospect -> Verify -> Hook -> Gmail Draft)

Read `shared/safety-and-privacy.md`, `shared/gmail-mcp-reference.md`, and `shared/agensi-tools-playbook.md` before starting.

## Agensi Tools Used (No API Keys Needed)

1. **`agensi:google.serp.maps`** (*Google Maps places for a search*) — discover local businesses with rating, review count, website, and category.
2. **`agensi:google.serp.organic`** (*Google search results*) — locate decision-makers/owners, Trustpilot ratings (`site:trustpilot.com/review/<domain>`), and recent company news/triggers.
3. **The Companies API** (*Enrich a company by domain — 80+ datapoints*) — verify company size, industry, revenue, location, and tech stack for ICP fit.
4. **Apollo** (*Enrich a person by email, LinkedIn URL or name + company*) — enrich decision-maker titles and LinkedIn context.
5. **`agensi:people.email.find`** (*Find someone's work email*) — primary routed work-email lookup by `full_name` and `domain`.
6. **`hunter.people.email.find`** (*Find a person's work email by name and company domain*) — fallback work-email lookup for misses only.
7. **`orbisearch.people.email.verify`** (*Verify an email address*) — primary SMTP deliverability verification.
8. **BounceBan** (*Verify email — catch-all, disposable and role flags*) — second-opinion verification exclusively for `catch_all` / `unknown` addresses.

## Step-by-Step Procedure

### Step 1: Lock In ICP, Offer & Batch Cap
Before calling any paid tool, confirm 4 inputs (ask concisely if missing):
1. **Target audience / list:** Either a search target (e.g., `"SaaS agencies in Austin"`, `"dental clinics in Chicago"`) OR a user-provided list of company domains/contacts.
2. **Offer & proof point:** One concrete outcome you deliver (never fabricate case studies).
3. **Target count:** Default `15`, hard cap `50` prospects per run to maintain research quality and budget predictability.
4. **Delivery target:** Stage drafts directly in Gmail via `create_draft` (if `gmail-mcp-server` is connected) + export `outreach_prospects.csv`, OR export `outreach_prospects.csv` + ready-to-paste drafts in Standalone Mode.

### Step 2: Build & Confirm the Free/Low-Cost Shortlist
- **Local / service ICP:** Run `agensi:google.serp.maps` with `q` = `"<business type> in <city>"`. Keep businesses that have a `website` domain, `rating`, and `reviews` count.
- **B2B domain list / niche search:** If the user gave a domain list, normalize to bare domains (`acme.com`). Otherwise search with `agensi:google.serp.organic` (`limit: 20`) to assemble candidate companies.
- **Deduplicate against Gmail history (if `gmail-mcp-server` is connected):** For each candidate domain, optionally check `search_emails({ query: "to:@<domain> newer_than:60d", maxResults: 3 })` so you never cold-email an active client or someone already contacted in the last 60 days!
- **CONFIRMATION GATE:** Show the shortlist table (Company, Domain, Google Rating/Reviews if local, Already-Contacted flag) and the exact batch plan (e.g., *"15 company/owner lookups + email waterfall + SMTP verification"*). Wait for the user to approve or drop rows before spending balance on enrichment.

### Step 3: Enrich Company Fit & Identify Decision-Maker
For the approved shortlist (run each tool as one batch):
1. Call **The Companies API** (*Enrich a company by domain — 80+ datapoints*) for B2B ICP scoring (industry, headcount, tech stack).
2. Identify the target decision-maker's `full_name` and `title`:
   - For local businesses: batch `agensi:google.serp.organic` with `q: "\"<company_name>\" <city> (owner OR founder OR director)"` and `limit: 5`.
   - For B2B companies: use `agensi:google.serp.organic` (`q: "site:linkedin.com/in \"<company_name>\" \"<target_role>\""`, `limit: 5`) and enrich confirmed matches with **Apollo** (*Enrich a person by email, LinkedIn URL or name + company*).
   - If no clear decision-maker name is found, mark `"contact_not_found"` and skip Step 4 (never guess names).

### Step 4: Work-Email Waterfall & Mandatory Two-Tier Verification
1. **Primary finder batch:** Call `agensi:people.email.find` with `full_name` and `domain` for every identified contact.
2. **Fallback finder batch (misses only):** For contacts where the primary finder returned empty, call `hunter.people.email.find` with `domain`, `first_name`, `last_name`. Failed lookups cost nothing. Mark remaining misses `"not_found"`.
3. **Mandatory primary verification batch:** Call `orbisearch.people.email.verify` on every found email.
   - `safe` / `valid` -> `VERIFIED_SENDABLE`
   - `invalid` / `disposable` -> `DROPPED_INVALID` (keep in CSV for audit, NEVER draft an email!)
   - `catch_all` / `unknown` / `risky` -> queue for Step 4.4.
4. **Catch-all second opinion (only if needed):** Run **BounceBan** (*Verify email — catch-all, disposable and role flags*) on `catch_all` / `unknown` rows. Promote verified-deliverable rows to `VERIFIED_SENDABLE`; mark remaining uncertain rows `RISKY_CATCH_ALL` and exclude from Gmail drafts unless the user explicitly opts in.

### Step 5: Pull Real, Verifiable Personalization Signals
For each `VERIFIED_SENDABLE` prospect, gather ONE specific, factual signal (never invent news or compliments):
- **Review signal:** Google Maps rating/review count/themes (from Step 2) OR Trustpilot rating/review snapshot via `agensi:google.serp.organic` (`q: "site:trustpilot.com/review/<domain>"`, `limit: 3`).
- **Growth/news signal:** Recent launch, hiring, or expansion via `agensi:google.serp.organic` (`q: "\"<company_name>\" (launch OR funding OR hiring OR expansion)"`, `limit: 3`).
- Record the exact source URL/fact in the prospect table. If no fresh signal exists, anchor personalization strictly to verifiable company facts (industry, tech stack, or site observation).

### Step 6: Draft Short, Human Emails & Run Deterministic Deliverability Gate
Write one tailored plain-text email per `VERIFIED_SENDABLE` prospect following strict deliverability craft:
- **Subject:** 2–6 natural lowercase words (e.g., `quick note on <company> reviews`, `<company> onboarding idea`). Never use fake `Re:` prefixes, ALL CAPS, or hype punctuation.
- **Length:** 55–110 words total, 3 short paragraphs max.
- **Line 1:** Cite the exact verified signal (review insight, tech stack, or news item — zero generic "Hope this email finds you well").
- **Line 2:** Connect the signal to one crisp business outcome from the user's offer.
- **Line 3:** Single low-friction question CTA + plain-language opt-out line (e.g., *"Not a priority right now? Just let me know and I won't follow up."*).
- **Links:** 0–1 link max.

Save all drafts to `drafts.json` (including `mode: "cold"`, `to`, `subject`, `body`, `verification_status`) and run the deterministic gate:

```bash
python3 scripts/deliverability_gate.py --input drafts.json
```

- Any draft returning `HOLD` or `REVISE` MUST be rewritten and re-checked until it scores `SEND_READY` (score >= 80, zero blockers, zero unfilled placeholders).

### Step 7: Stage Gmail Drafts & Export CSV (Never Auto-Send!)
1. Export `outreach_prospects.csv` with all researched prospects (`name, title, company, domain, email, verification_status, signal_source, gate_score, draft_status`).
2. **If `gmail-mcp-server` is connected:**
   - Show the user the verified drafts summary table and confirm: *"Stage these N `SEND_READY` emails as Gmail drafts now?"*
   - On confirmation, call `create_draft({ to, subject, body, isHtml: false })` for each approved `VERIFIED_SENDABLE` + `SEND_READY` contact.
   - NEVER call `send_email` for cold outreach batches automatically — the user reviews and sends from their Gmail Drafts folder at a healthy daily cadence.
3. **If Standalone Mode:** Present the complete verified drafts in chat alongside `outreach_prospects.csv`, and mention `gmail-setup-doctor` to enable 1-click Gmail draft staging next time.

## Required Output Format

1. **Verified Prospect & Signal Table**: Name | Title | Company | Verified Email | Status | Evidence Hook (Source) | Gate Score
2. **Staged Drafts Summary** (with Gmail `draftId`s when connected, or clean copy-ready drafts)
3. **Excluded / Skipped Audit**: Counts of `DROPPED_INVALID`, `RISKY_CATCH_ALL`, `already_contacted_in_gmail`, and `not_found`
4. **Transparent Agensi Tool Receipt**: Lookups attempted, hits, misses (charged nothing), and exact total spend reported by the connector.

## Hard Boundaries

- NEVER call `send_email` on cold outreach without explicit per-email confirmation; always default to `create_draft`.
- NEVER stage a draft for an `invalid` or `unverified` email address.
- NEVER fabricate news, metrics, reviews, or case studies.
- Work emails for relevant B2B outreach only; respect GDPR, CAN-SPAM, and opt-outs.
