# Agensi Live Data Tools Playbook

This pack pairs local Gmail actions with Agensi's live pay-per-use data tools. Buyers need **zero external API keys or third-party subscriptions** — every live data lookup runs through the buyer's Agensi connection, prices upfront before execution, and charges nothing when a lookup returns no match or fails.

> **Important:** Never quote hardcoded tool prices from memory because provider rates can change. Always let the Agensi connector price each call live and summarize actual total spend at the end of a run.

## Configured Agensi Tools (9 Tools)

| Purpose | Tool ID or Name | Primary Inputs | Key Output Fields to Keep |
|---|---|---|---|
| **1. Routed Work Email Finder** | `agensi:people.email.find` (*Find someone's work email*) | `full_name`, `domain` | `email`, confidence/verification status |
| **2. Fallback Work Email Finder** | `hunter.people.email.find` (*Find a person's work email by name and company domain*) | `domain`, `first_name`, `last_name` | `email`, `score`, `position`, `sources` |
| **3. Primary Email Verifier** | `orbisearch.people.email.verify` (*Verify an email address*) | `email` | `status` (`safe` / `valid` / `risky` / `catch_all` / `invalid`), reason |
| **4. Catch-All Second-Opinion Verifier** | **BounceBan** (*Verify email — catch-all, disposable and role flags*) | `email` | Catch-all deliverability status, `disposable`, `role` flags |
| **5. Company Enrichment from Email** | **The Companies API** (*Enrich the company behind an email address*) | `email` | Company name, domain, industry, employee count, revenue range, location, description, social URLs |
| **6. Company Enrichment by Domain** | **The Companies API** (*Enrich a company by domain — 80+ datapoints*) | `domain` | Firmographics, industry, headcount, revenue, technologies, LinkedIn URL, email pattern |
| **7. Person / Reverse Email Enrichment** | **Apollo** (*Enrich a person by email, LinkedIn URL or name + company*) | `email` OR `linkedin_url` OR (`name` + `domain`) | Full name, title, seniority, LinkedIn URL, company, location, employment history |
| **8. Google Maps & Local Reviews** | `agensi:google.serp.maps` (*Google Maps places for a search*) | `q` (e.g., `"dental clinics in Austin, TX"`) | `places`: name, rating, review count, website, phone, address, category |
| **9. Trustpilot, Reviews & Live Company News** | `agensi:google.serp.organic` (*Google search results*) | `q`, `limit` (default `5`) | `results`: Trustpilot rating/review snippets (`site:trustpilot.com/review/<domain>`), recent news, funding, hiring signals, founder/owner names |

## Cost-Smart Waterfall & Batching Rules

1. **Always Confirm Before Paid Batches (>5 Calls):**
   - Show the user a concise preview table of targets (names/domains/emails) and the exact number of calls planned (e.g., *"15 company enrichments + 15 email verifications"*).
   - Wait for the user to approve or trim the shortlist before executing.
2. **Batch Same-Tool Calls Together:**
   - Group lookups for the same tool (up to 100 items per batch) so Agensi prices them together cleanly and minimizes user approval prompts.
3. **Stop-on-First-Hit Email Waterfall:**
   - Try `agensi:people.email.find` first.
   - Only run `hunter.people.email.find` on the misses (failed lookups cost nothing).
   - If still not found, record `not_found` — NEVER fabricate or guess an email address.
4. **Two-Tier Email Verification (Zero-Bounce Discipline):**
   - Run `orbisearch.people.email.verify` on every discovered or cold-outreach email.
   - Keep `valid` / `safe` addresses for outreach.
   - Drop `invalid` addresses from outreach drafts (keep in the audit sheet marked `invalid`).
   - Only send `catch_all` / `unknown` addresses to **BounceBan** (*Verify email — catch-all, disposable and role flags*) for a second opinion. Mark unresolved catch-alls as `risky_catch_all` and let the user decide.
5. **Reputation & Review Verification (Google + Trustpilot):**
   - For local/service businesses: pull `agensi:google.serp.maps` for Google rating, review count, and website.
   - For SaaS, e-commerce, agencies, and B2B vendors: run `agensi:google.serp.organic` with `q: "site:trustpilot.com/review/<domain>"` (limit `3`) AND `q: "\"<company_name>\" (funding OR launch OR expansion OR review)"` (limit `5`).
   - Only cite facts, review counts, star ratings, or news items that explicitly appear in tool output, and include the source in the research table.
6. **Skip Free Webmail Domains for Company Enrichment:**
   - Never run company enrichment on `gmail.com`, `yahoo.com`, `outlook.com`, `hotmail.com`, `icloud.com`, `proton.me`, or `protonmail.com` — flag those as personal webmail and skip to save the buyer's balance.
7. **Always Print a Run Receipt:**
   - End every run that uses Agensi tools with a transparent receipt: records processed, hits vs. misses (noting misses cost nothing), verification breakdown, and total Agensi tool cost reported by the connector.
