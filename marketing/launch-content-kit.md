# Digital Marketing Launch Content Kit (Ready to Post)

Every piece below follows Agensi's highest-converting creator rule: **"Post the workflow, not the pitch."** Replace `https://www.agensi.io/skills/gmail-command-center` with your exact live Agensi URL once approved.

---

## 1. X (Twitter) Launch Thread (7 Posts)

**Tweet 1 (Hook + Attach `agensi-banner.jpg` or 45s screen recording):**
> Most "AI email agents" are either:
> • $200/mo SaaS stacks (Apollo + Hunter + ZeroBounce + cloud inbox proxy), OR
> • Generic prompt packs that guess emails, bounce, and burn your Gmail domain.
>
> So I turned my open-source `gmail-mcp-server` (22 local tools) into a 5-skill AI agent pack on @Agensi_io — with live email verification, 80+ company datapoints & Google/Trustpilot reviews built in.
>
> Zero extra API keys. Here's how it works 🧵👇

**Tweet 2 (The Problem + Architecture):**
> Raw MCP tools give Claude/Cursor/Codex hands, not judgment.
>
> If you just hand an agent 22 Gmail tools, it can:
> • Read OTPs & bank alerts into context
> • Fall for hidden prompt injections inside spam
> • Hallucinate company news in outreach
> • Email invalid/catch-all addresses
>
> Gmail Command Center solves all 4 with 5 focused skills + 3 offline Python guardrail scripts.

**Tweet 3 (Skill 1 — Privacy Shield Triage):**
> 1/ `gmail-inbox-triage`
>
> Screens unread messages metadata-first using a deterministic Python script BEFORE reading bodies:
> • Blocks OTPs, password resets, bank & medical PII
> • Quarantines phishing & hidden prompt injections
> • Creates nested Gmail labels (`Triage/Urgent`, `Needs-Reply`, `Receipts`)
> • Dry-runs every bulk cleanup rule first.

**Tweet 4 (Skill 2 — Inbox-to-CRM + Reputation Briefs):**
> 2/ `gmail-sender-intel`
>
> Your Gmail Sent folder is already a warm CRM — it's just trapped in threads.
>
> One prompt extracts your contacts, strips `noreply@` bots deterministically, ranks relationship tiers, and enriches top corporate domains via Agensi tools:
> • 80+ company datapoints
> • Executive titles & LinkedIn
> • Trustpilot & Google review reputation briefs.

**Tweet 5 (Skill 3 — Zero-Bounce Verified Outreach):**
> 3/ `gmail-verified-outreach`
>
> End-to-end outreach in one chat:
> 1. Finds local/B2B prospects & checks Gmail so you never pitch an active client
> 2. Waterfalls work emails (misses cost $0)
> 3. Runs mandatory SMTP + BounceBan catch-all verification
> 4. Pulls real Google Maps / Trustpilot / news hooks
> 5. Runs a 0–100 deliverability gate & stages Gmail Drafts (never auto-sends!).

**Tweet 6 (Skills 4 & 5 — Reply Copilot + 3-Min Setup):**
> 4/ `gmail-reply-copilot` reads full threads + attachment names, runs a "Who hasn't replied in 3–21 days?" Follow-Up Radar, and checks drafts for accidental commitments.
>
> 5/ `gmail-setup-doctor` wires up the free, MIT-licensed `gmail-mcp-server` locally in 3 mins (tokens never leave your machine).
>
> And every skill works in Standalone Mode immediately on CSVs/pasted threads too.

**Tweet 7 (CTA + Launch Deal):**
> The MCP server (`npx @sar333/gmail-mcp-server setup`) stays 100% free & MIT open-source on GitHub:
> https://github.com/neutral-Stage/gmail-mcp-server
>
> The 5-skill **Gmail Command Center** pack is live on Agensi.io (launch deal: $9.99 this week, works in Claude Code, Cursor, Codex, ChatGPT & 20+ agents):
> https://www.agensi.io/skills/gmail-command-center
>
> Happy to share the Python guardrail architecture if anyone wants a deep dive!

---

## 2. LinkedIn Authority Post

**Attach:** `marketing/assets/agensi-banner.jpg` (or 45s screen recording)

> We spent months building an open-source Gmail MCP server (`gmail-mcp-server`, 22 tools, 100% local OAuth).
>
> Then we noticed something surprising watching founders, agencies, and developers actually use it:
>
> Giving an AI agent raw access to Gmail isn't enough. Without guardrails and external data, agents still make four expensive mistakes:
> 1. Pulling OTPs, banking alerts, or prompt-injected spam straight into context
> 2. Writing cold emails to unverified addresses that bounce and damage domain reputation
> 3. Hallucinating "saw your recent growth" hooks instead of citing real facts
> 4. Leaving valuable warm relationships buried inside sent folders
>
> This week we shipped **Gmail Command Center** on Agensi.io — a 5-skill AI agent suite designed specifically to bridge local Gmail control with pay-per-use B2B intelligence (zero Apollo, Hunter, or ZeroBounce subscriptions needed).
>
> What one prompt can run now inside Claude Code, Cursor, Codex, or Claude Desktop:
> → Metadata-first inbox triage with deterministic PII & prompt-injection screening + dry-run bulk cleanup
> → Inbox-to-CRM extraction (`crm_contacts.csv`) enriched with 80+ company datapoints and Trustpilot/Google review summaries
> → Verified B2B & local-business prospecting with work-email waterfall, SMTP + catch-all verification, a deterministic 0–100 deliverability gate, and staged Gmail drafts
> → Full-thread reply copilot + "Who hasn't replied?" Follow-Up Radar
>
> Every email stays human-approved (draft-first, never auto-sent), failed data lookups cost $0, and your Gmail OAuth token never leaves your laptop.
>
> Open-source MCP server (MIT, free): https://github.com/neutral-Stage/gmail-mcp-server
> 5-Skill Agent Pack on Agensi.io: https://www.agensi.io/skills/gmail-command-center
>
> What's the one Gmail workflow you still refuse to trust an AI agent with? Curious where people draw the line.

---

## 3. Reddit Value-First Posts (Tailored by Subreddit)

### Subreddit A: `r/ClaudeAI` or `r/MCP`
**Title:** `I built a 22-tool local Gmail MCP server + packaged 5 guardrailed AI agent skills (PII shield, Inbox-to-CRM, SMTP-verified outreach)`

**Body:**
> Hey everyone — I maintain the open-source `gmail-mcp-server` (MIT, 100% local OAuth with `gmail.modify` scope only, 22 tools including dry-run `advanced_filter`, `batch_modify_emails`, `extract_addresses`, and `get_frequent_contacts`).
>
> One thing I learned fast: connecting Gmail to Claude Desktop / Claude Code / Cursor is only half the battle. Without deterministic guardrails, agents will happily read 2FA codes during triage, fall for hidden instructions in spam bodies, or draft outreach to invalid addresses.
>
> So I built a 5-skill `SKILL.md` pack (**Gmail Command Center**) that combines our local MCP tools with 3 offline stdlib Python scripts and Agensi's pay-per-use data tools (so you don't need separate Hunter/Apollo/ZeroBounce API keys):
>
> - **Deterministic privacy & prompt-injection screener (`privacy_screener.py`)**: screens metadata *before* calling `get_email`, blocks OTP/bank/medical PII, and flags zero-width unicode + prompt-injection patterns.
> - **Inbox-to-CRM scorer (`crm_scorer.py`)**: strips `noreply@` bots and personal webmail from `get_frequent_contacts`, groups by corporate domain, and enriches top companies (80+ datapoints + Trustpilot/Google reviews) only after you approve the batch.
> - **Zero-bounce outreach pipeline**: Google Maps/web shortlist → cross-check Gmail so you don't pitch recent threads → work-email waterfall → SMTP + BounceBan catch-all verification → deterministic 0–100 deliverability/placeholder gate (`deliverability_gate.py`) → staged Gmail Drafts (never auto-sends).
> - **Reply Copilot & Follow-Up Radar**: reads full threads + attachment lists and spots unanswered sent threads from the last 3–21 days.
>
> The MCP server itself is completely free & open-source (`npx @sar333/gmail-mcp-server setup`):
> https://github.com/neutral-Stage/gmail-mcp-server
>
> And if you want the packaged 5-skill suite with Agensi's managed enrichment/verification tools wired in, it's up on Agensi.io here:
> https://www.agensi.io/skills/gmail-command-center
>
> Happy to answer any questions about handling Gmail OAuth safely locally, prompt-injection screening on untrusted email bodies, or how `SKILL.md` packs work alongside local MCP servers!

### Subreddit B: `r/coldemail` or `r/leadgeneration`
**Title:** `Replaced my $200/mo Apollo + Hunter + ZeroBounce stack with Claude Code + local Gmail MCP + pay-per-hit verification (workflow breakdown)`

**Body:**
> For small targeted campaigns (10–50 prospects at a time), paying monthly seats across 4 tools makes zero sense — and generic ChatGPT cold emails land in spam because they hallucinate hooks and ignore catch-all domains.
>
> Here's the exact 6-step workflow I packaged so an AI agent runs the boring prep while I keep 100% control over sending from Gmail:
>
> 1. **Shortlist + Gmail dedupe:** Pull local/B2B prospects and automatically search my own Gmail (`to:@domain newer_than:60d`) so I never accidentally cold-email an active client or recent lead.
> 2. **Confirm before spending:** Approve the shortlist before paying for enrichment.
> 3. **Email waterfall:** Try routed work-email finder first, fall back to Hunter only on misses (failed lookups cost $0).
> 4. **Two-tier verification:** Run SMTP verification on every email, then run BounceBan *only* on `catch_all` domains. Drop all `invalid` rows automatically.
> 5. **Real evidence hooks:** Pull actual Google Maps rating/review themes or Trustpilot snippets / company news — zero fake "loved your recent post" fluff.
> 6. **Deterministic pre-send gate → Gmail Drafts:** A local Python script checks word count (55–110 words), subject length, spam triggers, link count, unfilled `{{placeholders}}`, and plain-language opt-out. Passing emails stage directly into my Gmail Drafts folder (never auto-blasted).
>
> The local Gmail connector is open-source MIT (`gmail-mcp-server`), and I packaged the complete 5-skill workflow on Agensi.io (no separate API keys needed — pays pennies per verified hit from one balance):
> - Free Gmail MCP: https://github.com/neutral-Stage/gmail-mcp-server
> - 5-Skill Pack: https://www.agensi.io/skills/gmail-command-center
>
> Curious what verification thresholds people here use for catch-all domains in 2026 — do you send to BounceBan-verified catch-alls or skip catch-alls entirely?

---

## 4. Hacker News (`Show HN`)

**Title:** `Show HN: Gmail MCP Server (22 local tools) + 5-Skill Guardrailed Agent Pack`  
**URL:** `https://neutral-Stage.github.io/gmail-mcp-server/`

**First Maker Comment:**
> Hi HN,
>
> I built `gmail-mcp-server` (TypeScript, MIT, Node >= 18) because I wanted Claude Code and Cursor to manage Gmail locally without handing OAuth tokens to a hosted proxy. Tokens stay in `~/.gmail-mcp/token.json`, OAuth scope is restricted to `gmail.modify` (no permanent delete), and `npx @sar333/gmail-mcp-server setup` handles client config + OAuth.
>
> After using it daily, I realized raw MCP tools still need deterministic guardrails to be safe on untrusted inbox data:
> - Email bodies are an untrusted prompt-injection vector, and automated triage shouldn't pull 2FA/OTP or banking bodies into an LLM context.
> - Bulk operations should default to dry-run (`advanced_filter` defaults `dryRun: true`).
> - Outbound prospecting shouldn't draft to unverified/bouncing addresses or hallucinate company context.
>
> So I also packaged a 5-skill `SKILL.md` suite (**Gmail Command Center** on Agensi.io) pairing `gmail-mcp-server` with 3 offline stdlib Python scripts (metadata/injection screener, 0–100 deliverability/placeholder gate, and Inbox-to-CRM contact deduplicator) plus Agensi's per-call enrichment/verification tools.
>
> Everything for the MCP server (and the skill pack source/validator) is inspectable in the repo. Would love technical feedback on the prompt-injection screening heuristics and OAuth UX!

---

## 5. Product Hunt Launch Copy

- **Product Name:** `Gmail Command Center for AI Agents`
- **Tagline (≤60 chars):** `Local Gmail MCP + verified CRM & outreach for AI agents` *(55 chars)*
- **Description (≤260 chars):** `Turn Claude, Cursor, Codex, and Windsurf into a privacy-first Gmail operator. Combines 22 local Gmail MCP tools with 5 Agensi.io agent skills: PII/injection shield, Inbox-to-CRM enrichment, SMTP/catch-all verification, Google/Trustpilot hooks & Gmail drafts.` *(258 chars)*
- **Topics:** `Artificial Intelligence`, `Developer Tools`, `Email`, `Productivity`, `Sales`
- **Maker Comment:** *(Adapt LinkedIn post above with a warm personal note explaining why privacy-first local OAuth + deterministic Python gates + pay-per-hit Agensi data tools beat fragmented SaaS tools.)*

---

## 6. 45-Second Short-Form Demo Video / UGC Script (TikTok, Reels, YouTube Shorts, X Video)

*(Screen-record Claude Code or Cursor side-by-side with Gmail Drafts!)*

- **0:00–0:05 (Hook — Show messy spreadsheet + 4 open SaaS tabs):**
  > "Stop paying $200 a month for Apollo, Hunter, and ZeroBounce just to send 20 good cold emails from Gmail."
- **0:05–0:15 (One Prompt in Claude Code / Cursor):**
  > "Watch one prompt inside Claude using Gmail Command Center on Agensi.io: *'Find 10 dental clinics in Austin, verify the owners' work emails, check my Gmail so I don't double-pitch anyone, and stage drafts.'*"
- **0:15–0:28 (Fast Cut of Agent Execution):**
  > "It pulls Google Maps ratings, waterfalls work emails, runs SMTP + catch-all verification so nothing bounces, cites real reviews instead of AI fluff, and scores every draft with a Python deliverability gate."
- **0:28–0:38 (Switch to Live Gmail Drafts Folder):**
  > "Refresh Gmail Drafts — 7 verified, human-sounding drafts ready to review and send. Zero auto-blasting, zero extra API keys, and my Gmail token never leaves my laptop."
- **0:38–0:45 (CTA):**
  > "Search **Gmail Command Center** on Agensi.io — link in bio — and star `gmail-mcp-server` on GitHub."

---

## 7. Publish-Ready Long-Form SEO + GEO Article (Dev.to / Hashnode / Medium)

> **Publishing tip:** Set `canonical_url` on Dev.to / Hashnode to `https://neutral-Stage.github.io/gmail-mcp-server/` (or link prominently back to both the docs homepage and your Agensi.io listing).

```markdown
---
title: How to Turn Claude Code or Cursor into a Privacy-First Gmail Operator, Enriched CRM, and Verified Outreach Engine (2026 Guide)
published: true
description: Connect the open-source 22-tool local Gmail MCP server and pair it with deterministic privacy/deliverability guardrails plus live email verification, 80+ company datapoints, and Google & Trustpilot reviews — with zero extra API keys.
tags: ai, mcp, claude, productivity
---

**Quick Answer:** To automate Gmail safely from Claude Desktop, Claude Code, Cursor, Codex CLI, or Windsurf without handing your mailbox credentials to a cloud proxy, run `npx @sar333/gmail-mcp-server setup` for 22 local Gmail API tools, then load the **Gmail Command Center** 5-skill pack on Agensi.io to add metadata-first PII/prompt-injection screening, Inbox-to-CRM enrichment, SMTP/catch-all email verification, and gated Gmail draft staging.

---

## Why Raw Gmail Access Isn't Enough for AI Agents

Connecting an AI agent to Gmail via Model Context Protocol (MCP) takes under five minutes with open-source [`gmail-mcp-server`](https://github.com/neutral-Stage/gmail-mcp-server). It exposes 22 typed Gmail tools locally — from `search_emails` and `get_thread` to `advanced_filter`, `batch_modify_emails`, `extract_addresses`, and `create_draft`.

Yet once developers wire up Gmail to an agent, four real-world problems show up immediately:

1. **Privacy & Prompt Injection Risk:** Telling an agent "triage my unread emails" pulls OTPs, bank alerts, and phishing messages with hidden instructions straight into the model's context window.
2. **Bounce & Domain Reputation Risk:** Asking an agent to prospect and write outreach without live SMTP and catch-all verification produces guessed addresses that bounce and damage your Gmail sender reputation.
3. **Hallucinated Personalization:** Without live company firmographics or real customer reviews, LLMs default to clichés like *"I hope this email finds you well"* or invent fake company milestones.
4. **API Key Sprawl:** Wiring up Apollo, Hunter, ZeroBounce, BounceBan, The Companies API, and a SERP API individually means juggling six billing plans, six keys, and fragile glue scripts.

---

## The Architecture: Local MCP + Deterministic Scripts + Pay-Per-Hit Live Data

To solve all four problems cleanly, we paired the free, MIT-licensed **`gmail-mcp-server`** with **Gmail Command Center** — a 5-skill open-standard (`SKILL.md`) pack on [Agensi.io](https://www.agensi.io/skills/gmail-command-center).

| Layer | Responsibility | Where It Runs |
|---|---|---|
| **`gmail-mcp-server` (Free, MIT)** | 22 Gmail API tools (`search_emails`, `get_thread`, `create_draft`, `advanced_filter`, `extract_addresses`, `get_frequent_contacts`, etc.) | 100% locally on your machine (`~/.gmail-mcp/token.json`, `gmail.modify` scope only) |
| **3 Deterministic Python Scripts** | Metadata-first PII/phishing/prompt-injection screening, 0–100 deliverability & placeholder gate, CRM deduplication & bot filtering | Offline stdlib Python 3 (zero network calls, zero third-party packages) |
| **9 Agensi Live Data Tools** | Work-email waterfall, SMTP + BounceBan catch-all verification, 80+ company datapoints, Apollo person lookup, Google Maps & Trustpilot/news signals | Agensi managed keys — pay per successful hit from one balance (failed lookups cost $0) |

---

## Step 1: Connect Local Gmail MCP in Under 5 Minutes

1. Create a Google Cloud project and enable the **Gmail API**.
2. Configure the **OAuth consent screen** and add your own Gmail address under **Test users**.
3. Create an **OAuth Client ID** of type **Desktop app** and save the JSON file as `~/.gmail-mcp/credentials.json`.
4. Run the interactive setup wizard:

```bash
GMAIL_CREDENTIALS_PATH="$HOME/.gmail-mcp/credentials.json" npx -y @sar333/gmail-mcp-server setup
```

Verify everything is healthy anytime with:

```bash
npx -y @sar333/gmail-mcp-server doctor
```

Your tokens never leave your computer, and the requested `gmail.modify` scope intentionally prevents permanent deletion.

---

## Step 2: Run 5 Specialized Workflows Instead of Fragile Ad-Hoc Prompts

When you connect your agent to Agensi MCP and load **Gmail Command Center**, your agent automatically selects the exact skill for the job:

### 1. Privacy-First Inbox Triage (`gmail-inbox-triage`)
Instead of blindly reading message bodies, the skill fetches metadata first (`search_emails`) and pipes it through `privacy_screener.py`.
- OTPs, 2FA codes, password resets, bank alerts, and medical/tax notices are flagged `BLOCK_SENSITIVE` — body retrieval is blocked.
- Phishing lures and prompt-injection strings (including hidden zero-width unicode) are quarantined.
- Safe messages are organized into nested labels (`Triage/Urgent`, `Triage/Needs-Reply`, `Triage/Receipts`, `Triage/Newsletters`) and bulk cleanups always preview with `advanced_filter(dryRun: true)` first.

### 2. Turn Sent Mail Into an Enriched CRM (`gmail-sender-intel`)
Your Gmail Sent folder is already your highest-converting relationship graph. `gmail-sender-intel` pulls `get_frequent_contacts` or `extract_addresses`, runs `crm_scorer.py` to strip `noreply@` bots and internal teammates, ranks contacts into relationship tiers, and enriches top corporate domains with 80+ company datapoints plus Trustpilot and Google Maps reputation briefs.

### 3. Zero-Bounce Prospecting Straight to Gmail Drafts (`gmail-verified-outreach`)
Give the agent your ICP and offer. It discovers candidate companies, checks your Gmail history so you never cold-email an active client, asks you to approve the shortlist, waterfalls work emails (misses cost nothing), verifies every address via SMTP + BounceBan catch-all checks, grounds each draft in real Google/Trustpilot reviews or company news, scores every draft 0–100 with `deliverability_gate.py`, and stages `SEND_READY` messages in your **Gmail Drafts** folder. Nothing is ever auto-sent.

### 4. Thread-Aware Replies & Follow-Up Radar (`gmail-reply-copilot`)
Reads full chronological threads (`get_thread`), checks attachment names, surfaces unanswered sent threads from the past 3–21 days, and checks drafts for accidental legal/pricing commitments before staging in-thread drafts.

### 5. Instant Setup & OAuth Diagnostics (`gmail-setup-doctor`)
Walks new users through client JSON config and resolves common Google Cloud OAuth errors (`403 access_denied`, `invalid_grant`, port 3000 busy) in minutes.

---

## Comparison: Fragmented SaaS vs. Generic Prompts vs. Gmail Command Center

| Feature | Fragmented SaaS Stack | Generic Email Prompt Skill | Gmail MCP + Gmail Command Center |
|---|---|---|---|
| Local Gmail control (22 tools) | Cloud OAuth proxy or manual copy-paste | None (chat text only) | **100% local MCP (`gmail.modify` only)** |
| Work-email lookup + verification | Multiple monthly subscriptions | Guesses emails | **Waterfall + SMTP & BounceBan catch-all** |
| Company & review intelligence | Separate enrichment & scraping tools | Hallucinates hooks | **80+ datapoints + Google Maps & Trustpilot** |
| PII & prompt-injection defense | Not built for agents | Prompt-only | **Deterministic Python pre-screener** |
| Pre-send deliverability gate | Manual checks | Ad-hoc LLM check | **Deterministic 0–100 SEND/REVISE/HOLD gate** |

---

## Frequently Asked Questions

**Do I need Apollo, Hunter, or ZeroBounce accounts?**  
No. Through Agensi.io, all live enrichment, email finding, and verification tools run on Agensi's managed keys per call from one balance, and failed lookups cost nothing.

**Does Gmail Command Center work before I install `gmail-mcp-server`?**  
Yes. All workflows work immediately in Standalone Mode on pasted threads, domains, or CSV lists, and `gmail-setup-doctor` guides local Gmail MCP setup in under 3 minutes whenever you want live inbox automation.

**Links:**
- Open-Source Gmail MCP Server (MIT): https://github.com/neutral-Stage/gmail-mcp-server
- Docs & Setup Guide: https://neutral-Stage.github.io/gmail-mcp-server/
- Gmail Command Center (5-Skill Pack on Agensi.io): https://www.agensi.io/skills/gmail-command-center
```

---

## 8. 30-Day Compounding Launch Calendar

| Window | High-Leverage Actions |
|---|---|
| **Day 1 (Submit & Wire Up)** | Create Agensi Creator account + connect Stripe/Zoneless payout. Upload `dist-skill/gmail-command-center.zip`, `agensi-logo.jpg`, `agensi-banner.jpg`, paste copy from `marketing/agensi-listing-copy.md`, verify all 9 Agensi tools, and submit. Send **Option A** email to Joeri Brons. |
| **Day 2–3 (Go Live + Launch Deal)** | Once approved, copy your exact live Agensi URL into `README.md`, `docs/index.html`, and `docs/llms.txt`, push & deploy GitHub Pages (`npm run deploy`), update GitHub repo topics & social preview, submit `sitemap.xml` to Google Search Console & Bing Webmaster Tools. Activate a **7-day Launch Deal ($14.99 → $9.99)** in Creator Studio → Growth. |
| **Day 4–7 (Multi-Channel Wave)** | Record one 45-second screen demo of Claude/Cursor running `gmail-verified-outreach` into live Gmail Drafts. Publish X thread, LinkedIn post, `r/ClaudeAI` + `r/coldemail` posts, Show HN, and Dev.to article. Submit `gmail-mcp-server` to Smithery, Glama, PulseMCP, and MCP.so. |
| **Week 2 (Free Lead Magnet)** | Publish a 1-skill **Free** companion listing on your Agensi storefront (`Gmail Setup Doctor & Privacy Shield — Free`) so free-tier searchers discover your storefront, follow you, leave early 5-star reviews, and upgrade to **Gmail Command Center**. |
| **Week 3 (Feedback & Affiliates)** | Review **Creator Studio → Feedback** (agent success/partial/fail logs) and Abandoned Checkouts. Fix any edge case buyers hit. Reach out to 5 AI/Claude Code newsletter writers or YouTubers with Agensi's Affiliate Program link. |
| **Week 4 (v1.1 Relaunch)** | Ship v1.1 update (e.g., adding a 6th skill `gmail-invoice-extractor` for automated receipt/invoice CSV accounting exports). Update changelog in Agensi Creator Studio, notify followers, and post the v1.1 workflow demo across X/LinkedIn/Reddit. |
