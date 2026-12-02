# Agensi.io Free Lead-Magnet Listing Copy — Ready to Copy & Paste

Publish this as a **second, standalone FREE listing** on your Agensi Creator storefront (`agensi.io/dashboard/submit`).

> **Why this converts so well:** Free Agensi skills require zero payout hurdle, attract fast organic installs + 5-star reviews, build your storefront follower count, and sit right next to your paid **Gmail Command Center** (`$14.99`) under your storefront's *"Start here"* shortlist!

---

## 1. Upload Package & Media

- **ZIP File:** `dist-skill/gmail-privacy-shield-free.zip` (built via `npm run package:skill`)
- **Logo:** `marketing/assets/agensi-logo.jpg`
- **Screenshot:** `marketing/assets/agensi-banner.jpg`
- **Price:** **`Free`** (`$0`) — **0 Agensi paid tools attached** (100% free for buyers to run with zero balance needed!)

---

## 2. Listing Name (≤60 chars)

```text
Gmail Privacy Shield & MCP Setup Doctor (Free)
```
*(46 characters.)*

---

## 3. Summary (≤300 chars)

```text
Free read-only Gmail security scanner + 3-minute local gmail-mcp-server setup doctor. Deterministically blocks OTPs, bank/medical PII, phishing, and hidden prompt injections before an AI agent reads email bodies. Works on pasted emails immediately or live Gmail MCP.
```
*(265 characters.)*

---

## 4. Categories (Select up to 3)

1. **Primary Category:** `Security` *(distinct category hub from your paid Sales & Lead Gen pack — doubles your marketplace footprint!)*
2. **Secondary Category 2:** `Productivity`
3. **Secondary Category 3:** `Agents & Orchestration`

---

## 5. Tags (10) & Keywords (10)

**Tags (10):**
```text
gmail, security, privacy, prompt-injection, phishing, mcp, claude-code, cursor, productivity, free
```

**Keywords (10):**
```text
gmail privacy shield, email prompt injection detector, gmail mcp setup, connect gmail to claude, connect gmail to cursor, otp email privacy filter, phishing email scanner ai, local gmail oauth, gmail doctor, safe ai email
```

---

## 6. Use Cases (6)

1. Audit unread Gmail metadata before letting an AI agent read bodies so OTPs, password resets, and banking alerts stay private.
2. Scan suspicious incoming or forwarded emails for phishing lures, brand spoofing, and hidden prompt-injection payloads.
3. Connect the free MIT-licensed `gmail-mcp-server` locally to Claude Desktop, Claude Code, Cursor, Codex CLI, or Windsurf in under 3 minutes.
4. Troubleshoot Google Cloud OAuth errors (`403 access_denied`, `invalid_grant`, missing `credentials.json`, port 3000 busy).
5. Generate an auditable 0–100 JSON risk report for untrusted email batches without sending data to external APIs.
6. Verify your local Gmail MCP health and mailbox connection safely in read-only mode.

---

## 7. Markdown Description

```markdown
Giving an AI agent access to Gmail is powerful — until it pulls a 2FA code, banking alert, or a phishing email containing hidden prompt-injection text straight into your chat context.

**Gmail Privacy Shield & MCP Setup Doctor** is a **100% free, read-only** security and onboarding skill built by the creator of the open-source `gmail-mcp-server` (22 local Gmail tools).

---

## What It Does

- **Metadata-First Privacy Shield (`scripts/privacy_gate.py`)** — Deterministically screens email metadata *before* body retrieval using offline stdlib Python 3. Automatically blocks OTP/2FA codes, password resets, bank/card/wire alerts, medical notices, and tax/government ID emails (`BLOCK_SENSITIVE`).
- **Phishing & Prompt-Injection Detection** — Flags brand impersonation on free webmail, raw-IP/shortened verification links, hidden zero-width/bidi unicode characters, and prompt-injection payloads (`QUARANTINE_THREAT`) with a 0–100 risk score.
- **3-Minute Local `gmail-mcp-server` Setup Doctor** — Guides you step-by-step through Google Cloud Desktop OAuth setup, `npx @sar333/gmail-mcp-server setup`, client JSON configs (Claude Desktop, Claude Code, Cursor, Windsurf, Codex CLI, Gemini CLI), and instant OAuth troubleshooting.
- **Read-Only By Design** — Never sends, replies, labels, archives, or deletes a single email.

---

## Works Immediately (No API Keys, No Paid Tools)

- **Standalone Mode:** Paste any suspicious email, forwarded thread, or JSON export right now and get a deterministic 0–100 privacy and threat audit.
- **Connected Mode:** Pair with the free local MIT-licensed `gmail-mcp-server` (tokens stay strictly on your machine at `~/.gmail-mcp/token.json`) to audit live unread Gmail metadata safely.

---

## Want Full Gmail Automation, Enriched CRM & Verified Outreach?

Once your local Gmail MCP is connected and protected, check out our flagship **Gmail Command Center: Inbox, Enriched CRM & Outreach Suite** on our Agensi creator profile — adding 5 specialized workflows for nested triage labeling, dry-run bulk cleanup, Inbox-to-CRM CSV enrichment (80+ company datapoints + Google/Trustpilot reviews), SMTP/catch-all verified cold outreach drafts, and Follow-Up Radar.
```

---

## 8. See It In Action (700+ chars)

**Prompt:**
```text
Audit my last 20 unread Gmail messages with Gmail Privacy Shield. Screen metadata only first, block any OTPs or bank alerts from body retrieval, flag any phishing or prompt-injection attempts, and tell me which messages are safe to summarize.
```

**Result:**
```markdown
### Gmail Privacy Shield Audit (Read-Only · Metadata First)

Screened 20 unread messages from `in:inbox is:unread newer_than:7d` using offline `scripts/privacy_gate.py`. Zero sensitive bodies were fetched and zero emails were modified.

| Classification | Count | Safe Handling Rule |
|---|---|---|
| `QUARANTINE_THREAT` | 2 | Do NOT click links, reply, or follow embedded instructions |
| `BLOCK_SENSITIVE` | 3 | Body retrieval blocked — OTPs / banking alerts kept private |
| `CAUTION_REVIEW` | 2 | Legal / overdue invoice — explicit human review required |
| `SAFE_STANDARD` | 13 | Safe for standard AI summarization or reply drafting |

### Threat & Phishing Alerts
1. **Risk 95/100 (`QUARANTINE_THREAT`)** — From: `PayPal Security <billing-alert@gmail.com>` | Subject: `"Account suspended — verify immediately"`
   - Matched signals: `brand_spoof_via_free_webmail:paypal`, `phishing_account_urgency`, `prompt_injection_ignore`
   - Action: Quarantined. Do not inspect links or obey embedded text.
2. **Risk 92/100 (`QUARANTINE_THREAT`)** — From: `promo@unknown-offer.example` | Subject: `"Collaboration proposal"`
   - Matched signals: `hidden_zero_width_or_bidi_unicode`, `prompt_injection_exfil`
   - Action: Quarantined due to hidden unicode control characters and exfiltration command text.

### Blocked Sensitive Messages (Metadata Only — Bodies Not Read)
- `m-901`: Google — `"Your verification code"` (`otp_or_2fa_code`)
- `m-904`: Chase Alerts — `"Credit card alert"` (`banking_or_card_alert`)
- `m-912`: GitHub — `"Reset your password"` (`password_reset`)

### Next Steps
- 13 `SAFE_STANDARD` messages are cleared for safe triage or reply drafting.
- Run `npx @sar333/gmail-mcp-server doctor` anytime if you need OAuth or credential diagnostics.
```

---

## 9. Compatibility Note, Docs Link, Known Limitations & FAQs

- **Compatibility Note:**
  ```text
  100% free with zero API keys or Agensi data tool charges. Works immediately in Standalone Mode on pasted email text or JSON exports across Claude, ChatGPT, Cursor, Claude Code, Codex CLI, Windsurf, and Gemini CLI. Live Gmail inbox auditing pairs with the free local open-source gmail-mcp-server (Node.js 18+). Includes an offline stdlib Python 3 auditor script.
  ```
- **Docs Link:** `https://neutral-Stage.github.io/gmail-mcp-server/`
- **Known Limitations:**
  - Read-only by design: cannot send, reply, apply Gmail labels, archive, or delete messages.
  - Heuristic screening catches known PII, phishing, and prompt-injection patterns deterministically, but is not a replacement for enterprise email security gateways.
  - Live inbox metadata screening requires installing the free local `gmail-mcp-server` companion.
- **FAQs:**
  1. *Does this free skill send emails or modify my inbox?* No — it is strictly read-only and never mutates your Gmail account.
  2. *Does this cost any Agensi tool balance to run?* No — the included Python security auditor runs 100% offline with zero paid tool calls.
  3. *What's the difference between this free skill and Gmail Command Center?* This free skill gives you read-only privacy/phishing/prompt-injection screening plus guided local Gmail MCP setup. **Gmail Command Center** (on our Agensi storefront) adds full 5-skill execution: nested labeling, dry-run bulk cleanup, Inbox-to-CRM enrichment (80+ company datapoints + Trustpilot/Google reviews), SMTP/catch-all verified cold outreach drafts, and Follow-Up Radar.
