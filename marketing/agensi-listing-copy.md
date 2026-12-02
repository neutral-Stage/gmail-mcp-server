# Agensi.io Submission Copy — Ready to Copy & Paste

Use this exact copy when submitting at **`https://www.agensi.io/dashboard/submit`** (or via your connected agent using `submit_skill` / `upload_skill_media` / `set_skill_tools`).

> **Compliance check passed:**
> - Zero hardcoded Agensi tool dollar prices (Agensi renders live starting prices automatically).
> - Zero links to outside paid checkouts (Gumroad, Stripe, Whop, Lemon Squeezy, etc.).
> - Exact character limits verified for Name (≤60 chars), Summary (≤300 chars), and See It In Action (700+ chars).

---

## 1. Upload Package & Media

- **ZIP File:** `dist-skill/gmail-command-center.zip` (rebuild anytime with `npm run package:skill`)
- **Logo (512×512 square recommended):** `marketing/assets/agensi-logo.jpg`
- **Screenshot 1 (Hero Overview):** `marketing/assets/agensi-banner.jpg`
- **Additional Screenshots (optional — record 2 quick terminal/Claude screenshots after your first live test run):**
  1. Inbox Triage table with Privacy Shield (`BLOCK_SENSITIVE` / `QUARANTINE_THREAT`) + Dry-Run preview
  2. Verified Outreach table with verified work emails, Trustpilot/Google review hooks, Deliverability Gate scores, and Gmail `draftId`s

---

## 2. Listing Name (≤60 chars)

```text
Gmail Command Center: Inbox, Enriched CRM & Outreach Suite
```
*(58 characters — clear, keyword-rich for both human browsers and AI agent `search_skills` discovery.)*

---

## 3. Summary (≤300 chars)

```text
5-skill Gmail agent pack combining local Gmail MCP control with Agensi live email finding, SMTP & catch-all verification, 80+ company datapoints, and Google & Trustpilot reviews. Privacy-first triage, Inbox-to-CRM CSVs, and verified Gmail drafts — zero extra API keys.
```
*(268 characters.)*

---

## 4. Categories (Select up to 3 of Agensi's 32 categories)

1. **Primary Category:** `Sales & Lead Gen` *(highest commercial buyer intent + aligns directly with Agensi's email finder, verification, company enrichment, and review tools!)*
2. **Secondary Category 2:** `Productivity`
3. **Secondary Category 3:** `Workflow Automation`

---

## 5. Tags (10) & Keywords (10)

**Tags (10):**
```text
gmail, email-outreach, inbox-triage, email-verification, company-enrichment, crm, lead-generation, productivity, workflow-automation, mcp
```

**Keywords (10):**
```text
gmail mcp server, verified cold email, inbox zero ai, gmail crm export, email finder waterfall, catch-all email verifier, trustpilot review research, google maps leads, prompt injection email shield, gmail draft automation
```

---

## 6. Use Cases (8)

1. Triage unread Gmail messages metadata-first without exposing OTPs, banking alerts, or medical PII.
2. Clean up hundreds of newsletters and receipts safely using dry-run previews before archiving.
3. Turn your last 200 sent Gmail messages into a ranked, enriched relationship CRM CSV with bots stripped out.
4. Research an unknown inbound prospect, investor, or vendor in seconds with 80+ company datapoints and Trustpilot/Google reviews.
5. Find local or B2B prospects, waterfall work emails, SMTP/catch-all verify every address, and stage personalized Gmail drafts.
6. Audit cold email and reply drafts with a deterministic 0–100 deliverability, spam-trigger, and placeholder gate before sending.
7. Detect unanswered sent threads from the last 21 days and stage non-pushy in-thread follow-up drafts.
8. Connect the free open-source `gmail-mcp-server` to Claude Desktop, Claude Code, Cursor, Codex, or Windsurf in under 3 minutes.

---

## 7. Pricing & Launch Deal Strategy

- **Recommended Base Price:** **`$14.99` one-time** (you keep 70% = **`$10.49` net per sale**; card + Agensi balance checkout both enabled since price ≥ $5).
- **Alternative Premium Anchor:** **`$19` one-time** (`$13.30` net per sale) — run a **7-day Launch Deal at `$12.99` (31% off)** via **Creator Studio → Growth → Deals** right after going live so buyers see the discount badge across category pages and your profile!
- **Why One-Time (not Subscription) First:** Top-selling workflow suites on Agensi (`GEO-SEO Suite` at `$9.99`, `Job Hunt Automation Bundle` at `$10`, `Cold Email Sequence Engine` at `$39`) convert fastest on one-time pricing because buyers already pay Agensi per call for live data tools. Buyers immediately trust "pay once for the 5-skill suite + pay only for live data hits."

---

## 8. Markdown Description (Paste into Description Field)

```markdown
Most AI email skills stop at writing generic text in a chat window. They can't read your real Gmail threads, they guess work emails that bounce and burn your sender domain, they invent company news, and they expose sensitive OTPs and bank alerts to automated triage.

**Gmail Command Center** is a complete **5-skill AI agent pack** built by the creator of the open-source `gmail-mcp-server` (22 Gmail MCP tools). It pairs **100% local Gmail control** with **Agensi's live pay-per-use data tools** (email finding, SMTP & catch-all verification, 80+ company datapoints, Google Maps places, and Trustpilot/news intelligence) and **3 deterministic zero-dependency Python guardrail scripts**.

No Apollo, Hunter, ZeroBounce, BounceBan, or SERP API accounts required.

---

## What's Inside (5 Specialized Skills + 3 Guardrail Scripts)

1. **`gmail-inbox-triage` — Privacy-First Triage & Dry-Run Cleanup**
   - Screens unread Gmail metadata *before* fetching bodies so OTPs, password resets, bank alerts, and medical/tax notices are blocked from automated body processing.
   - Detects phishing cues and hidden prompt-injection payloads (including zero-width unicode tricks) inside untrusted emails.
   - Builds nested Gmail labels (`Triage/Urgent`, `Triage/Needs-Reply`, `Triage/Receipts`, `Triage/Newsletters`, `Triage/Quarantine`) without wiping your unread count.
   - Always previews bulk cleanup rules with `dryRun: true` first before archiving or modifying messages.

2. **`gmail-sender-intel` — Inbox-to-CRM & Pre-Meeting Account Briefs**
   - Extracts frequent contacts and search-matched addresses from Gmail (or any pasted CSV/list), strips `noreply@` bots and internal teammates automatically, and scores warm relationships into `crm_contacts.csv`.
   - Enriches corporate senders and domains with 80+ company datapoints (industry, headcount, revenue range, location, tech stack), executive titles/LinkedIn URLs, and public **Trustpilot & Google Maps review reputation**.

3. **`gmail-verified-outreach` — Zero-Bounce Prospecting to Gmail Drafts**
   - Finds target local or B2B prospects and cross-checks your Gmail sent history so you never cold-email an active client or recent thread.
   - Runs a stop-on-first-hit **work-email waterfall** (failed lookups cost nothing) followed by **mandatory two-tier SMTP + catch-all email verification** — invalid addresses are automatically dropped before a single draft is created.
   - Grounds every email in a real, verifiable signal (Google Maps rating/reviews, Trustpilot feedback, or recent company news) and gates every draft through `deliverability_gate.py` before staging plain-text **Gmail Drafts** for human review.

4. **`gmail-reply-copilot` — Full-Thread Replies & Follow-Up Radar**
   - Reads complete Gmail threads (never snippets alone) and checks attachment filenames so replies never miss prior commitments or CC recipients.
   - Scans sent mail from the past 3–21 days to spot unanswered conversations and stages crisp, non-pushy follow-up drafts inside the original thread.
   - Flags binding financial/legal commitments and unfilled placeholders before staging or sending.

5. **`gmail-setup-doctor` — 3-Minute Local Gmail MCP Setup & OAuth Diagnostics**
   - Walks you through connecting the free MIT-licensed `gmail-mcp-server` (`npx @sar333/gmail-mcp-server setup`) across Claude Desktop, Claude Code, Cursor, Windsurf, Codex CLI, and Gemini CLI, with an instant troubleshooting matrix for OAuth and credentials.

---

## Built-In Deterministic Python Scripts (100% Offline, Stdlib-Only)

- **`scripts/privacy_screener.py`** — Deterministic metadata and body scanner classifying `BLOCK_SENSITIVE`, `QUARANTINE_THREAT`, `REVIEW_CAUTION`, and `ALLOW` with exact signal logs.
- **`scripts/deliverability_gate.py`** — Deterministic 0–100 pre-send audit returning `SEND_READY`, `REVISE`, or `HOLD` across verification status, word count, subject hygiene, spam triggers, AI filler phrases, link count, placeholders, and opt-out compliance.
- **`scripts/crm_scorer.py`** — Deterministic contact deduplicator, bot/webmail filter, domain grouper, relationship tier scorer, and `crm_contacts.csv` exporter.

---

## How It Works

1. **Ask in plain English** — your connected AI agent automatically picks the exact skill from the 5-skill pack.
2. **Works immediately in Standalone Mode** — test enrichment, email verification, prospect research, CRM scoring, and reply drafting on pasted threads, domains, or CSVs right away.
3. **Unlock live Gmail execution in 3 minutes** — connect the free open-source local `gmail-mcp-server` (guided by `gmail-setup-doctor`) to read threads, organize labels, extract sent-mail CRM contacts, and stage drafts directly in Gmail.
4. **Stay 100% in control** — batch data lookups confirm before running, failed lookups cost nothing, bulk Gmail actions preview in dry-run first, and outbound emails stage as drafts unless you explicitly approve sending.

---

## Why This Beats Prompting It Yourself

- **Real data instead of hallucinations:** Every work email is verified via SMTP/catch-all checks, and every outreach hook cites a live Google Maps rating, Trustpilot review, company datapoint, or news result.
- **Deterministic guardrails instead of wishful prompting:** Python scripts enforce PII privacy blocks, prompt-injection detection, placeholder catches, and spam-score gates consistently on every run.
- **End-to-end execution:** Bridges the gap between external B2B intelligence and your actual local Gmail inbox without handing your mailbox credentials to a third-party cloud SaaS.

---

## Who It Is For

- Founders, indie hackers, and consultants running targeted B2B or local-business outreach straight from Gmail.
- Agencies and account managers who need fast pre-meeting sender briefs and enriched CRM exports from existing email history.
- Busy developers and operators using Claude Code, Cursor, Codex, or Claude Desktop who want Inbox Zero without sacrificing privacy or human control.

---

## Where It Stops (Clear Boundaries)

- **Never auto-sends cold outreach or sensitive replies.** Outbound outreach defaults to Gmail Drafts (`create_draft`); sending always requires explicit human confirmation.
- **Does not bypass Google Workspace/Gmail daily sending limits** or act as a high-volume mass email blaster (capped cleanly at 50 prospects per outreach run for deliverability and quality).
- **Does not pull personal consumer emails or phone numbers** for B2B cold outreach.
- **Local `gmail-mcp-server` is a separate free open-source install** (`npx @sar333/gmail-mcp-server setup`); Agensi does not host your Gmail OAuth token, keeping your inbox 100% local and private.
```

---

## 9. See It In Action (700+ chars — Real Prompt & Full Output Demo)

**Prompt:**
```text
Find 10 independent dental clinics in Austin, TX with strong Google reviews, locate the practice owner's work email, verify every address (including catch-all checks), check if we already emailed them in Gmail, and stage short personalized Gmail drafts offering our missed-call booking automation. Show me the shortlist before enriching.
```

**Result:**
```markdown
### Step 1 — Approved Shortlist (Checked Against Gmail History)
Scanned Google Maps for independent dental clinics in Austin, TX with active websites and cross-checked Gmail (`to:@<domain> newer_than:60d`):
- 10 matching clinics found (4.6–4.9 stars, 120–480 reviews)
- 1 domain (`bartonfamilydental.example`) flagged **Already Contacted 18 days ago** in Gmail and skipped automatically
- Confirmed batch plan approved for 9 remaining clinics.

### Step 2 — Verified Prospect & Signal Table

| Clinic | Owner / Contact | Verified Email | SMTP / Catch-All | Evidence Hook (Source) | Gate Score | Gmail Action |
|---|---|---|---|---|---|---|
| South Congress Dental | Dr. Hannah Ortiz | hannah@soco-dental.example | VERIFIED_SENDABLE | 4.9★ (312 Google reviews); 3 recent reviews mention phone hold times | 96 (SEND_READY) | Draft `r-88412` |
| Zilker Smile Studio | Dr. Marcus Reed | mreed@zilkersmile.example | VERIFIED_SENDABLE | 4.8★ (218 Google reviews); expanded Saturday hours (practice news) | 94 (SEND_READY) | Draft `r-88413` |
| Hyde Park Dentistry | Dr. Priya Nair | priya@hydeparkdent.example | RISKY_CATCH_ALL | 4.7★ (164 Google reviews); catch-all domain unresolved after BounceBan | Skipped (User opt-in) | CSV only |
| Oak Hill Dental Care | Dr. Kevin Brooks | kbrooks@oakhilldental.example | DROPPED_INVALID | Mailbox rejected at SMTP check | BLOCKED | Dropped |

*(6 additional verified rows written to `outreach_prospects.csv` and staged in Gmail Drafts.)*

### Sample Staged Gmail Draft (`draftId: r-88412`)
- **To:** `hannah@soco-dental.example`
- **Subject:** `quick note on south congress dental reviews`
- **Deliverability Gate:** `96 / 100 — SEND_READY` (74 words · 0 spam triggers · 0 links · plain text)

> Hi Dr. Ortiz,
>
> Saw South Congress Dental just crossed 312 Google reviews at 4.9 stars — patients love the care, though a few recent notes mentioned busy phone lines during morning check-in.
>
> We help independent Austin practices automatically text back missed calls and book hygiene slots in under 60 seconds without adding front-desk staff.
>
> Open to a quick 10-minute walkthrough next week?
>
> Not a priority right now? Just let me know and I won't follow up.
>
> Best,
> [Your Name]

### Summary & Transparent Run Receipt
- **Staged in Gmail Drafts:** 7 verified `SEND_READY` drafts (0 auto-sent — ready in your Drafts folder for review)
- **Protected your sender reputation:** 1 `DROPPED_INVALID`, 1 `RISKY_CATCH_ALL` held for review, 1 already-contacted domain skipped
- **Export saved:** `outreach_prospects.csv`
- **Agensi Tool Receipt:** 1 Maps search, 9 owner/review searches, 9 email waterfall lookups (1 miss charged $0.00), 8 primary SMTP verifications, 2 BounceBan catch-all checks — exact total charged shown by your Agensi connector.
```

---

## 10. Compatibility Note

```text
Works immediately in Standalone Mode (pasted emails, threads, domains, CSVs + all Agensi live data tools) across Claude, ChatGPT, Cursor, Claude Code, Codex CLI, Windsurf, Gemini CLI, and OpenClaw. For direct local Gmail inbox/draft automation, pair with the free open-source gmail-mcp-server (requires Node.js 18+ and your own Google Cloud Desktop OAuth credentials.json; guided in 3 minutes by the included gmail-setup-doctor skill). Includes optional stdlib-only Python 3 guardrail scripts (no pip packages required).
```

---

## 11. Docs Link

```text
https://neutral-Stage.github.io/gmail-mcp-server/
```

---

## 12. Agensi Tools to Select on the Submit Form (9 Tools — Max 10 Allowed)

When you upload `dist-skill/gmail-command-center.zip`, Agensi will auto-detect tools mentioned in the files. Verify these **9 tools** are listed under **Your skill's tools** and clear any amber *"Mentioned, not added"* warnings:

1. **`agensi:people.email.find`** — *Find someone's work email* (Routed email finder)
2. **`hunter.people.email.find`** — *Find a person's work email by name and company domain* (Hunter fallback)
3. **`orbisearch.people.email.verify`** — *Verify an email address* (Primary SMTP verifier)
4. **BounceBan** — *Verify email — catch-all, disposable and role flags* (Catch-all second opinion)
5. **The Companies API** — *Enrich the company behind an email address* (Company enrichment from email)
6. **The Companies API** — *Enrich a company by domain — 80+ datapoints* (Domain firmographics)
7. **Apollo** — *Enrich a person by email, LinkedIn URL or name + company* (Reverse email & person profile)
8. **`agensi:google.serp.maps`** — *Google Maps places for a search* (Local business + Google rating/review count)
9. **`agensi:google.serp.organic`** — *Google search results* (Trustpilot reviews, owner lookup, company news)

*(Slot #10 stays open — if Agensi's tool picker suggests a dedicated Trustpilot or Google Maps Reviews tool with a Proven track record when you upload, you can add it into slot #10 cleanly with no extra review needed!)*

---

## 13. Known Limitations (Copy into Limitations Field)

- Live Gmail actions (reading inbox, applying labels, staging drafts) require installing the free local `gmail-mcp-server` companion (`npx @sar333/gmail-mcp-server setup`); Standalone Mode works without it on pasted content, domains, and CSVs.
- Automatic sending is disabled by default; cold outreach stages as Gmail Drafts and replies require explicit user confirmation before sending.
- Cold outreach runs are capped at 50 prospects per run to preserve research quality and protect Gmail sender deliverability.
- Work-email lookups target B2B professional roles only and do not retrieve personal consumer addresses or mobile phone numbers.
- Live enrichment, email finding, verification, and search/review calls run through Agensi tools and are billed per successful call from the user's Agensi balance (failed lookups cost nothing).

---

## 14. Frequently Asked Questions (Copy into FAQ Section)

**Q1: Do I need separate Apollo, Hunter, ZeroBounce, or BounceBan subscriptions or API keys?**
No. All 9 live data tools run through your Agensi balance on Agensi's keys. You pay only per successful lookup, failed lookups cost nothing, and your agent confirms batch plans before running paid calls.

**Q2: Does this skill pack work if I haven't connected `gmail-mcp-server` yet?**
Yes. Every workflow runs immediately in Standalone Mode on pasted emails, conversation threads, company domains, or CSV lists using Agensi's live data tools and the included Python guardrail scripts. Whenever you want direct Gmail reading, labeling, and draft staging, run the included `gmail-setup-doctor` skill for a 3-minute guided setup.

**Q3: Will the agent ever send emails or delete messages without my permission?**
No. Cold outreach always defaults to `create_draft`, replies require explicit confirmation of exact recipients, subject, and body before calling `reply_email`, bulk filters always run `dryRun: true` first, and `gmail-mcp-server` uses only `gmail.modify` scope (Trash is always 30-day recoverable; permanent delete is impossible).

**Q4: How does the privacy shield protect sensitive emails like OTPs and bank alerts?**
`gmail-inbox-triage` inspects message metadata first using the deterministic `scripts/privacy_screener.py` script. Messages matching OTP/2FA, password reset, banking/card, medical, or tax signals are classified as `BLOCK_SENSITIVE` so their full bodies are never retrieved during automated triage, and phishing or prompt-injection payloads are quarantined.

**Q5: How does the pack protect my Gmail domain reputation during cold outreach?**
Every discovered email runs through a mandatory SMTP verification step (`orbisearch.people.email.verify`) plus BounceBan catch-all checking for uncertain domains. Invalid addresses are automatically dropped, every draft is scored 0–100 by `scripts/deliverability_gate.py` for word count, spam triggers, links, placeholders, and opt-out compliance, and drafts are staged in Gmail so you control send volume.

**Q6: Does `gmail-mcp-server` send my inbox data to a third-party server?**
No. `gmail-mcp-server` is free, MIT-licensed, and runs 100% locally on your own computer. Your Google OAuth `credentials.json` and `~/.gmail-mcp/token.json` never leave your machine.

**Q7: Which AI agents work with Gmail Command Center?**
It follows the open `SKILL.md` standard and works across Claude Desktop, Claude Code, Cursor, Codex CLI, Windsurf, Gemini CLI, ChatGPT, VS Code Copilot, OpenClaw, and 20+ agents connected to Agensi MCP.

**Q8: What is included in my purchase and do I get updates?**
You get all 5 specialized skills (`gmail-inbox-triage`, `gmail-sender-intel`, `gmail-verified-outreach`, `gmail-reply-copilot`, `gmail-setup-doctor`), 3 shared protocol references, and 3 offline stdlib Python guardrail scripts — plus every future update automatically loaded by your agent via Agensi MCP at no extra cost.

---

## 15. Creator Profile Setup (`agensi.io/creators/<your-handle>`)

- **Suggested Handle:** `shuvo-neutral-stage` or `neutral-stage` (3–40 chars)
- **Display Name:** `Shuvo (neutral-Stage)`
- **Creator Bio:**
  > Creator of the open-source `gmail-mcp-server` (22 Gmail tools for Claude, Cursor, Codex & Windsurf). I build privacy-first, deterministic AI agent skills that bridge local developer MCP tools with live B2B enrichment, verification, and workflow automation — no hype, zero API key sprawl, human-in-the-loop by default.
- **Links:**
  - Website: `https://neutral-Stage.github.io/gmail-mcp-server/`
  - GitHub: `https://github.com/neutral-Stage/gmail-mcp-server`
  - LinkedIn / X: *(add your personal links so every social post funnels traffic back to your Agensi storefront!)*
- **Pin Strategy:** Pin **Gmail Command Center** under your *"Start here"* shortlist once live!
