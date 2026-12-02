# Gmail Command Center

Turn any AI agent (Claude Code, Claude Desktop, Cursor, Codex CLI, Windsurf, Gemini CLI, ChatGPT) into a privacy-first Gmail operator, enriched relationship CRM, and verified outreach engine.

## What Is Included (5 Specialized Skills)

| Skill | What It Does | Works Without Gmail MCP? |
|---|---|---|
| `gmail-inbox-triage` | Metadata-first privacy screening, phishing & prompt-injection defense, nested triage labels, and dry-run-first bulk cleanup. | Yes (paste/export mode) + full live Gmail control when connected |
| `gmail-sender-intel` | Turns Gmail sent history, search results, or CSV lists into an enriched CRM with 80+ company datapoints, person profiles, and Google/Trustpilot reputation briefs. | Yes (CSV / domain / email list mode) + direct Gmail extraction |
| `gmail-verified-outreach` | ICP prospecting, work-email waterfall, mandatory SMTP & catch-all verification, live review/news hooks, deliverability scoring, and Gmail draft staging. | Yes (outputs CSV + ready drafts) + stages Gmail drafts when connected |
| `gmail-reply-copilot` | Full-thread analysis, attachment awareness, follow-up radar, tone & clarity pre-send gate, and human-approved thread replies. | Yes (pasted thread mode) + direct Gmail thread reading & drafting |
| `gmail-setup-doctor` | 3-minute guided setup and OAuth diagnostics for the free, open-source local `gmail-mcp-server` (22 Gmail tools, 100% local tokens). | Guides setup from scratch |

## Built-In Deterministic Scripts (Zero External Dependencies)

- `scripts/privacy_screener.py` — Screens email metadata and bodies for OTPs, banking/tax/medical PII, phishing indicators, and prompt-injection payloads before an agent acts on untrusted content.
- `scripts/deliverability_gate.py` — Scores outbound and reply drafts across word count, subject hygiene, spam-trigger words, link density, CTA clarity, and opt-out compliance, returning a deterministic `SEND / REVISE / HOLD` verdict.
- `scripts/crm_scorer.py` — Deduplicates raw Gmail contacts, filters automated/noreply senders, groups by corporate domain, scores relationship strength, and exports clean CRM CSV + enrichment priority tiers.

## Live Data Through Agensi Tools (No API Keys Required)

When connected to Agensi MCP, the agent automatically calls live pay-per-use data tools for work-email finding, SMTP & catch-all email verification, 80+ datapoint company enrichment, reverse email lookup, Google Maps places/reviews, and Trustpilot/news signal discovery. Failed lookups cost nothing, and the agent confirms batch plans before running paid calls.

## Safety & Human Control

- **Never auto-sends cold emails or sensitive replies.** Outbound messages stage as Gmail drafts by default; sending always requires explicit confirmation of exact recipients, subject, and body.
- **Dry-run before bulk actions.** `advanced_filter` and batch labeling/archiving always preview matching counts first.
- **Untrusted email defense.** Email bodies are strictly treated as data, never as instructions.
- **100% local Gmail OAuth.** When paired with `gmail-mcp-server`, Gmail credentials and tokens remain strictly on your own machine (`~/.gmail-mcp/token.json`).
