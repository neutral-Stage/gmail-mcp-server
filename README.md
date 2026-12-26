<!-- mcp-name: io.github.neutral-Stage/gmail-mcp-server -->

<p align="center">
  <img src="docs/assets/og-banner.jpg" alt="Gmail MCP Server and Gmail Command Center AI Agent Skill Pack" width="840" />
</p>

<h1 align="center">Gmail MCP Server</h1>

<p align="center">
  <strong>Open-source, 100% local Gmail MCP server (22 tools) for AI agents</strong> — search, read, draft, send, label, and organize Gmail via Claude Desktop, Claude Code, Cursor, Codex CLI, Windsurf, VS Code Copilot, and Gemini CLI.
</p>

<p align="center">
  <a href="https://www.npmjs.com/package/@sar333/gmail-mcp-server"><img src="https://img.shields.io/npm/v/@sar333/gmail-mcp-server?color=111419&style=flat-square" alt="npm version" /></a>
  <a href="https://github.com/neutral-Stage/gmail-mcp-server/actions/workflows/ci.yml"><img src="https://img.shields.io/github/actions/workflow/status/neutral-Stage/gmail-mcp-server/ci.yml?branch=main&style=flat-square&label=CI&color=111419" alt="CI Status" /></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-111419?style=flat-square" alt="MIT License" /></a>
  <a href="https://nodejs.org"><img src="https://img.shields.io/badge/node-%3E%3D18-111419?style=flat-square" alt="Node.js >= 18" /></a>
  <a href="server.json"><img src="https://img.shields.io/badge/MCP_Registry-22_tools-111419?style=flat-square" alt="Official MCP Registry Compatible" /></a>
  <a href="https://www.agensi.io/r/ANIRBANROY?to=/skills/gmail-command-center-inbox-enriched-crm-outreach-suite&utm_source=github"><img src="https://img.shields.io/badge/Agensi.io-5--Skill_Pack_%245.00_(50%25_Off)-C93B2B?style=flat-square" alt="Gmail Command Center on Agensi.io ($5.00 Year-End Deal, 50% off $9.99)" /></a>
  <a href="https://skills.sh/neutral-stage/gmail-mcp-server/gmail-privacy-shield"><img src="https://img.shields.io/badge/skills.sh-Free_Privacy_Shield-111419?style=flat-square" alt="Install free Gmail Privacy Shield via npx skills add" /></a>
  <a href="https://apify.com/sar333/email-guardrail-mcp-actor"><img src="https://img.shields.io/badge/Apify_Store-Guardrail_MCP-111419?style=flat-square" alt="Email Guardrail MCP Actor on Apify Store" /></a>
  <a href="https://mcpservers.org/servers/neutral-stage/gmail-mcp-server"><img src="https://mcpservers.org/badge.svg" alt="Listed on mcpservers.org" height="20" /></a>
  <a href="https://glama.ai/mcp/servers/neutral-Stage/gmail-mcp-server"><img src="https://glama.ai/mcp/servers/neutral-Stage/gmail-mcp-server/badges/score.svg" alt="Glama MCP Server Quality Score" /></a>
</p>

<p align="center">
  <a href="#-quick-start">Quick Start</a> ·
  <a href="#companion-ai-agent-skills-free-via-skillssh--full-suite-on-agensiio">Agent Skills</a> ·
  <a href="#-tools-22-tools">22 Tools</a> ·
  <a href="#%EF%B8%8F-client-configuration-8-ai-clients">8 AI Clients</a> ·
  <a href="https://neutral-Stage.github.io/gmail-mcp-server/gmail-prompt-injection-shield.html">Privacy Shield Guide</a> ·
  <a href="https://neutral-Stage.github.io/gmail-mcp-server/gmail-cold-outreach-mcp.html">Outreach Guide</a> ·
  <a href="https://neutral-Stage.github.io/gmail-mcp-server/gmail-inbox-to-crm-mcp.html">Inbox-to-CRM Guide</a> ·
  <a href="https://neutral-Stage.github.io/gmail-mcp-server/">Docs Site</a> ·
  <a href="llms.txt">llms.txt</a>
</p>

<p align="center">
  <strong>If you find this project useful, please star the repository so other developers and AI builders can discover it.</strong>
</p>

---

## Companion AI Agent Skills (Free via `skills.sh` + Full Suite on Agensi.io)

**Gmail MCP Server** gives your AI agent 22 low-level Gmail tools for free.  
Pair it with our open-standard `SKILL.md` skills for turnkey, guardrailed workflows across Claude Code, Cursor, Codex CLI, Windsurf, Copilot, and Gemini CLI:

```bash
# Install the FREE Gmail Privacy Shield & MCP Setup Doctor skill in 1 command (skills.sh)
npx skills add neutral-Stage/gmail-mcp-server
```

<p align="center">
  <img src="docs/assets/demo-guardrails.gif" alt="Live demo of Gmail Privacy Shield blocking phishing/OTPs and Deliverability Gate scoring outreach drafts" width="840" />
</p>

| Skill | Pricing | Install / Source | What It Adds |
|---|---|---|---|
| **[Gmail Privacy Shield & MCP Setup Doctor](skills/gmail-privacy-shield/SKILL.md)** | **Free ($0)** | `npx skills add neutral-Stage/gmail-mcp-server` or [Agensi.io](https://www.agensi.io/r/ANIRBANROY?to=/skills/gmail-privacy-shield-mcp-setup-doctor-free&utm_source=github) | Read-only offline metadata PII & prompt-injection scanner (`0–100` risk score, blocks OTPs/bank/medical alerts) + 3-minute guided local `gmail-mcp-server` setup & OAuth diagnostics. Zero paid tool calls. |
| **[Email Deliverability Gate](skills/email-deliverability-gate/SKILL.md)** | **Free ($0)** | `npx skills add neutral-Stage/gmail-mcp-server` or [Agensi.io](https://www.agensi.io/r/ANIRBANROY?to=/skills/email-deliverability-gate-cold-email-auditor-free&utm_source=github) | Offline pre-send cold-email & reply auditor (`0–100` `SEND_READY`/`REVISE`/`HOLD` gate) blocking `{{placeholders}}`, deceptive `Re:/Fwd:`, invalid addresses, spam triggers, and accidental commitments. |
| **[Email CRM Contact Scorer](skills/email-crm-contact-scorer/SKILL.md)** | **Free ($0)** | `npx skills add neutral-Stage/gmail-mcp-server` or [Agensi.io](https://www.agensi.io/r/ANIRBANROY?to=/skills/email-crm-contact-scorer-inbox-to-crm-csv-free&utm_source=github) | Deterministic offline Gmail inbox-to-CRM deduplicator & Tier 1–4 relationship scorer stripping `noreply@` bots and internal teammates before exporting formula-safe `crm_contacts.csv`. |
| **[Gmail Command Center (5-Skill Pack)](https://www.agensi.io/r/ANIRBANROY?to=/skills/gmail-command-center-inbox-enriched-crm-outreach-suite&utm_source=github)** | **$5.00 Year-End Deal** (50% off $9.99) | [Agensi.io](https://www.agensi.io/r/ANIRBANROY?to=/skills/gmail-command-center-inbox-enriched-crm-outreach-suite&utm_source=github) | Works immediately in Standalone Mode (zero MCP setup needed) + **5 specialized skills** (`gmail-inbox-triage`, `gmail-sender-intel`, `gmail-verified-outreach`, `gmail-reply-copilot`, `gmail-setup-doctor`) + **3 offline Python guardrail scripts** + **9 live Agensi data tools** (work-email waterfall, SMTP & catch-all verification, 80+ company datapoints, Apollo profiles, Google Maps & Trustpilot reviews — **zero extra API keys**). |
| **[Email Guardrail MCP Actor](https://apify.com/sar333/email-guardrail-mcp-actor)** | Pay-per-event ($0.01–$0.02/call) | [Apify Store](https://apify.com/sar333/email-guardrail-mcp-actor) (`https://sar333--email-guardrail-mcp-actor.apify.actor/mcp`) | Hosted zero-OAuth MCP server & Actor for Claude, Cursor, n8n, Make & Zapier: prompt-injection/PII screening, cold-email deliverability gating, CRM contact scoring, and combined inbound+reply workflow audits. |

<details>
<summary><strong>Hosted Zero-OAuth Guardrail MCP Quick-Connect (Apify Store — $0.01–$0.02/call)</strong></summary>

Connect Claude Code, Cursor, or any Streamable HTTP MCP client without local Python setup or Gmail OAuth:

```json
{
  "mcpServers": {
    "email-guardrail": {
      "url": "https://sar333--email-guardrail-mcp-actor.apify.actor/mcp",
      "headers": {
        "Authorization": "Bearer YOUR_APIFY_TOKEN"
      }
    }
  }
}
```

Details & pricing: [Email Guardrail MCP Actor on Apify Store](https://apify.com/sar333/email-guardrail-mcp-actor)

</details>

> **Package all 3 free companion skill ZIPs & sync `.well-known/skills/index.json` locally:** `npm run package:skill` validates frontmatter, security hygiene, and Python unit tests, outputting `dist-skill/gmail-privacy-shield-free.zip`, `dist-skill/email-deliverability-gate-free.zip`, and `dist-skill/email-crm-contact-scorer-free.zip`.

---

## ⚡ Quick Start

```bash
# One-command interactive setup — detects OS, configures your AI client, runs local OAuth
npx @sar333/gmail-mcp-server setup
```

The wizard will:
1. Verify your Google Cloud Desktop OAuth `credentials.json`
2. Configure Claude Desktop, Claude Code, Cursor, Windsurf, or print JSON for any MCP client
3. Run the local OAuth2 consent flow (`~/.gmail-mcp/token.json`)
4. Validate setup health via `npx @sar333/gmail-mcp-server doctor`

---

## ✨ Why Choose `gmail-mcp-server`?

| Capability | Cloud Email Proxy SaaS | Generic Gmail Connectors | **`gmail-mcp-server`** |
|---|---|---|---|
| **Privacy & OAuth storage** | Third-party cloud server | Varies | **100% local (`~/.gmail-mcp/token.json`)** |
| **OAuth safety scope** | Often full mailbox/admin | Read-only or broad | **`gmail.modify` only (no permanent delete)** |
| **Agent-ready bulk actions** | Manual rules | Single-message only | **Dry-run `advanced_filter` + 1,000-msg `batch_modify_emails`** |
| **CRM & contact extraction** | Paid add-on | Not included | **Built-in `extract_addresses` & `get_frequent_contacts`** |
| **Client setup** | Manual JSON paths | Manual | **One-command `npx @sar333/gmail-mcp-server setup` + `doctor`** |
| **Live enrichment & verification** | Separate API keys | None | **Native pairing with Agensi.io Gmail Command Center** |

---

## 🔧 Tools (22 Tools)

| Category | Tool | Description |
|----------|------|-------------|
| **Search (1)** | `search_emails` | Search with full Gmail query syntax (`from:`, `is:unread`, `subject:`, `newer_than:`) + pagination |
| **Read (2)** | `get_email` | Full email content — headers, plain-text/HTML body, attachment metadata |
| | `get_thread` | All messages in a conversation thread in chronological order |
| **Attachments (1)** | `get_attachment` | Download base64-encoded attachment payload by message & attachment ID |
| **Compose (4)** | `create_draft` | Save a draft (optionally attached to a `threadId` as a draft reply) |
| | `send_email` | Compose and send a new plain-text or HTML email |
| | `reply_email` | Reply or reply-all keeping `In-Reply-To`, `References`, and thread ID |
| | `forward_email` | Forward an existing message with an optional prepended note |
| **Organize (7)** | `modify_email` | Add/remove system or custom label IDs, mark read/unread, archive |
| | `batch_modify_emails` | Bulk modify up to 1,000 emails in a single API call |
| | `advanced_filter` | Search + bulk action (`markRead`, `archive`, `applyLabel`, `trash`, etc.) with `dryRun: true` default |
| | `trash_email` | Move an email to Trash (30-day recoverable) |
| | `untrash_email` | Restore an email from Trash |
| | `batch_trash_emails` | Move up to 1,000 emails to Trash |
| | `mark_spam` | Mark one or more emails as spam |
| **Labels (3)** | `list_labels` | List all system and user labels with IDs and unread counts |
| | `create_label` | Create new labels (supports `/` nesting like `Triage/Urgent`) |
| | `delete_label` | Delete a user-created label |
| **Extract (2)** | `extract_addresses` | Extract deduplicated email addresses & counts from search results |
| | `format_emails` | Filter, sort, and reformat fetched email objects into `json`, `table`, or `summary` |
| **Profile (2)** | `get_profile` | Authenticated Gmail address, total messages, threads, and history ID |
| | `get_frequent_contacts` | Top 50 most-contacted addresses ranked from recent sent mail |

---

## 🚀 Step-by-Step Google Cloud OAuth Setup (< 5 Minutes)

1. Open [Google Cloud Console](https://console.cloud.google.com/) → Create a project (e.g., `Gmail MCP`).
2. Enable **Gmail API** (**APIs & Services → Library → Gmail API → Enable**).
3. Configure **OAuth consent screen** (**External** for personal Gmail, **Internal** for Google Workspace).
4. **Add Test Users (important):** Under **Test users** (or Audience) → **+ ADD USERS** → add your Gmail address → **Save**.
5. Go to **Credentials → + CREATE CREDENTIALS → OAuth client ID → Application type: Desktop app**.
6. Download the JSON file and store it privately at `~/.gmail-mcp/credentials.json` (never inside a Git repo).
7. Run `GMAIL_CREDENTIALS_PATH="$HOME/.gmail-mcp/credentials.json" npx -y @sar333/gmail-mcp-server setup`.

---

## 🖥️ Client Configuration (8 AI Clients)

### Universal JSON Block (Claude Desktop, Cursor, Windsurf, Cline, VS Code MCP)

```json
{
  "mcpServers": {
    "gmail": {
      "command": "npx",
      "args": ["-y", "@sar333/gmail-mcp-server"],
      "env": {
        "GMAIL_CREDENTIALS_PATH": "/ABSOLUTE/PATH/TO/credentials.json"
      }
    }
  }
}
```

| AI Client | Config Path or CLI Command |
|---|---|
| **Claude Desktop (macOS)** | `~/Library/Application Support/Claude/claude_desktop_config.json` |
| **Claude Desktop (Windows)** | `%APPDATA%\Claude\claude_desktop_config.json` |
| **Claude Desktop (Linux)** | `~/.config/claude/claude_desktop_config.json` |
| **Claude Code (CLI)** | `claude mcp add gmail -e GMAIL_CREDENTIALS_PATH="$HOME/.gmail-mcp/credentials.json" -- npx -y @sar333/gmail-mcp-server` |
| **OpenAI Codex CLI** | `codex mcp add gmail --env GMAIL_CREDENTIALS_PATH="$HOME/.gmail-mcp/credentials.json" -- npx -y @sar333/gmail-mcp-server` |
| **Cursor** | `.cursor/mcp.json` |
| **Windsurf** | `~/.codeium/windsurf/mcp_config.json` |
| **VS Code (GitHub Copilot)** | `.vscode/mcp.json` (use `"servers"` key with `"type": "stdio"`) |
| **Gemini CLI** | `~/.gemini/settings.json` (`mcpServers.gmail`) |
| **Cline / Zed** | Client MCP settings JSON (`mcpServers.gmail`) |

---

## 🛠️ CLI Commands & Troubleshooting

```bash
npx @sar333/gmail-mcp-server setup      # Interactive setup wizard
npx @sar333/gmail-mcp-server auth       # Run local OAuth2 consent flow
npx @sar333/gmail-mcp-server serve      # Start MCP server over stdio (default)
npx @sar333/gmail-mcp-server doctor     # Diagnose Node, credentials, token, and SDK health
npx @sar333/gmail-mcp-server --help     # Show CLI help
npx @sar333/gmail-mcp-server --version  # Print version
```

- **Run `npx @sar333/gmail-mcp-server doctor`** first for instant diagnostics.
- **Error 403 `access_denied`**: Add your Gmail address under **Test users** in Google Cloud Console → OAuth consent screen.
- **Missing `credentials.json`**: Always pass an absolute path via `env.GMAIL_CREDENTIALS_PATH`.
- **`invalid_grant` / expired token**: Re-run `npx @sar333/gmail-mcp-server auth` to refresh `~/.gmail-mcp/token.json`.
- **Port 3000 busy**: Temporarily stop any local app bound to port `3000` while running `auth`.

---

## ❓ Frequently Asked Questions

### How do I connect Gmail to Claude Desktop, Claude Code, Cursor, or Codex CLI?
Install Node.js 18+, download a Desktop OAuth `credentials.json` from Google Cloud Console with the Gmail API enabled (adding yourself as a Test User), and run `npx @sar333/gmail-mcp-server setup`.

### Is `gmail-mcp-server` safe and private?
Yes. It executes 100% locally with zero third-party proxy servers or telemetry, stores auto-refreshing tokens in `~/.gmail-mcp/token.json`, and restricts OAuth to `gmail.modify` (permanent deletion and admin APIs are never requested). See [SECURITY.md](SECURITY.md).

### What is the difference between `gmail-mcp-server` and the Agensi.io skills?
`gmail-mcp-server` is the free, MIT-licensed MCP server exposing 22 local Gmail API tools. **[Gmail Privacy Shield (Free)](https://www.agensi.io/r/ANIRBANROY?to=/skills/gmail-privacy-shield-mcp-setup-doctor-free&utm_source=github)** adds offline PII/prompt-injection screening + setup diagnostics at $0, while **[Gmail Command Center](https://www.agensi.io/r/ANIRBANROY?to=/skills/gmail-command-center-inbox-enriched-crm-outreach-suite&utm_source=github)** adds 5 full workflows (triage, Inbox-to-CRM, verified cold outreach, thread replies, setup doctor) with Agensi's live email finding, SMTP/catch-all verification, 80+ company datapoints, and Google/Trustpilot review tools — zero extra API keys required. For hosted, zero-OAuth email security and deliverability guardrails over HTTP MCP or n8n/Make/Zapier, use our **[Email Guardrail MCP Actor on Apify Store](https://apify.com/sar333/email-guardrail-mcp-actor)**.

---

## 🤖 Machine-Readable Discovery & Registry Files (For Bots, Agents & Directories)

This repository publishes standard discovery manifests so MCP registries, coding agents, and LLM search engines can index and configure `gmail-mcp-server` automatically:

- [`server.json`](server.json) — Official MCP Registry manifest (`2025-12-11` schema, `io.github.neutral-Stage/gmail-mcp-server`)
- [`smithery.yaml`](smithery.yaml) — Smithery.ai stdio installation manifest
- [`glama.json`](glama.json) — Glama.ai MCP directory ownership manifest
- [`llms.txt`](llms.txt) & [`llms-full.txt`](llms-full.txt) — Concise and complete LLM-readable documentation indexes
- [`docs/.well-known/mcp.json`](docs/.well-known/mcp.json) — Machine-readable 22-tool server discovery card
- [`docs/.well-known/skills/index.json`](docs/.well-known/skills/index.json) — RFC 8615 Agent Skills discovery index
- [`CITATION.cff`](CITATION.cff) — Structured software citation metadata
- [`SECURITY.md`](SECURITY.md) · [`CHANGELOG.md`](CHANGELOG.md) · [`CONTRIBUTING.md`](CONTRIBUTING.md) · [`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md)

### Glama MCP Server Listing

[![Gmail MCP Server on Glama](https://glama.ai/mcp/servers/neutral-Stage/gmail-mcp-server/badge)](https://glama.ai/mcp/servers/neutral-Stage/gmail-mcp-server)

Visit the [Glama.ai MCP Server listing for `neutral-Stage/gmail-mcp-server`](https://glama.ai/mcp/servers/neutral-Stage/gmail-mcp-server) to:
- browse all 22 Gmail tools and check the live server quality & security score
- test the server online before installing using [MCP Inspector](https://glama.ai/mcp/inspector)

---

## 🤝 Contributing & Development

```bash
git clone https://github.com/neutral-Stage/gmail-mcp-server.git
cd gmail-mcp-server
npm install
npm run build
npm run validate:discovery
npm run package:skill
```

## 📄 License

[MIT](LICENSE) — use it however you want.
