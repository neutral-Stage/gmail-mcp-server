<p align="center">
  <h1 align="center">📧 Gmail MCP Server</h1>
  <p align="center">
    An open-source Gmail MCP server (22 tools) for AI agents — search, read, send, draft, and organize Gmail via Claude Desktop, Claude Code, Cursor, Codex CLI, Windsurf, and Gemini CLI.
  </p>
</p>

<p align="center">
  <a href="https://www.npmjs.com/package/gmail-mcp-server"><img src="https://img.shields.io/npm/v/gmail-mcp-server?color=%2300d4aa&style=flat-square" alt="npm version" /></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-blue?style=flat-square" alt="MIT License" /></a>
  <a href="https://nodejs.org"><img src="https://img.shields.io/badge/node-%3E%3D18-brightgreen?style=flat-square" alt="Node.js >= 18" /></a>
  <a href="https://modelcontextprotocol.io"><img src="https://img.shields.io/badge/MCP-22%20tools-purple?style=flat-square" alt="MCP Compatible" /></a>
  <a href="https://www.agensi.io/skills/gmail-command-center"><img src="https://img.shields.io/badge/Agensi.io-5--Skill%20Agent%20Pack-00d4aa?style=flat-square" alt="Agensi.io Skill Pack" /></a>
</p>

<p align="center">
  <strong>⭐ If you find this project useful, please consider giving it a star on GitHub! It helps others discover it. ⭐</strong>
</p>

---

## 🎯 Want Turnkey Inbox Triage, Enriched CRM & Verified Cold Outreach?

**Gmail MCP Server** gives your AI agent 22 low-level Gmail tools for free.  
Pair it with **[Gmail Command Center on Agensi.io](https://www.agensi.io/skills/gmail-command-center)** — a security-scanned **5-Skill AI Agent Pack** built by the author of `gmail-mcp-server` that combines your local Gmail inbox with live Agensi data tools (**zero extra API keys required**):

- **🛡️ `gmail-inbox-triage`** — Metadata-first privacy screening (blocks OTPs, bank & medical PII), phishing & prompt-injection detection, nested triage labels, and dry-run-first bulk cleanup.
- **🧠 `gmail-sender-intel`** — Turns Gmail sent mail or search results into a scored `crm_contacts.csv` enriched with **80+ company datapoints**, reverse email lookup, and **Google & Trustpilot review briefs**.
- **🚀 `gmail-verified-outreach`** — ICP prospecting → work-email waterfall → mandatory **SMTP & catch-all email verification** → live Google Maps, Trustpilot & news hooks → deterministic deliverability gate → **staged Gmail drafts** (never auto-sends blindly).
- **💬 `gmail-reply-copilot`** — Full-thread context replies, attachment awareness, "who hasn't replied?" follow-up radar, and a pre-send tone/clarity/commitment gate.
- **🩺 `gmail-setup-doctor`** — Guided 3-minute `gmail-mcp-server` setup and OAuth diagnostics across Claude, Cursor, Codex, Windsurf, and Gemini CLI.

> **Start Free on Agensi.io:** Want to try our security shield and 3-minute setup doctor at $0 first? Grab **[Gmail Privacy Shield & MCP Setup Doctor (Free)](https://www.agensi.io/skills/gmail-privacy-shield)** — read-only metadata PII & prompt-injection auditing with zero paid tool calls.
>
> **Build both Agensi Skill ZIPs locally:** `npm run package:skill` validates all skills, runs deterministic Python unit tests, and outputs both `dist-skill/gmail-command-center.zip` (Paid 5-Skill Pack) and `dist-skill/gmail-privacy-shield-free.zip` (Free Lead-Magnet).

---

## ⚡ Quick Start

```bash
# One-command setup — auto-configures your AI client
npx gmail-mcp-server setup
```

The setup wizard will:
1. Check your Google OAuth credentials (`credentials.json`)
2. Let you choose your AI client (Claude Desktop, Claude Code, Cursor, Windsurf, or manual JSON)
3. Auto-write the MCP config file
4. Run the local OAuth authentication flow

---

## ✨ Why Choose `gmail-mcp-server`?

While generic connectors only read recent emails, `gmail-mcp-server` is built specifically for **autonomous AI agents**:

- **Zero-Config Setup**: `npx gmail-mcp-server setup` detects your OS and AI client, automatically editing your local MCP config JSON.
- **22 Agent-First Tools**: Includes `advanced_filter` (search + bulk actions with dry-run defaults), `batch_modify_emails` (up to 1,000 messages per call), `extract_addresses`, `format_emails`, and `get_frequent_contacts` (turn sent mail into CRM context without extra Google Contacts scopes).
- **100% Local & Private**: Bring-your-own Google OAuth credentials. Tokens stay strictly on your machine (`~/.gmail-mcp/token.json`). No proxy servers, no telemetry, and `gmail.modify` scope only (no permanent delete or admin privileges).
- **Modular & Extensible**: Clean TypeScript domain architecture (`src/tools/*.ts`) with Zod runtime validation and structured JSON responses.

---

## 🔧 Tools (22 Tools)

| Category | Tool | Description |
|----------|------|-------------|
| **Search** | `search_emails` | Search with full Gmail query syntax (`from:`, `is:unread`, `subject:`, `newer_than:`) |
| **Read** | `get_email` | Full email content — headers, plain text/HTML body, attachment metadata |
| | `get_thread` | All messages in a conversation thread in chronological order |
| **Attachments** | `get_attachment` | Download base64-encoded attachment content by message & attachment ID |
| **Compose** | `send_email` | Compose and send a new email (plain text or HTML) |
| | `reply_email` | Reply or reply-all keeping `In-Reply-To`, `References`, and thread ID |
| | `forward_email` | Forward an existing message with an optional note |
| | `create_draft` | Save a draft (optionally attached to a `threadId` as a draft reply) |
| **Organize** | `modify_email` | Add/remove system or custom label IDs, mark read/unread, archive |
| | `batch_modify_emails` | Bulk modify up to 1,000 emails in one call |
| | `trash_email` | Move an email to Trash (30-day recoverable) |
| | `untrash_email` | Restore an email from Trash |
| | `batch_trash_emails` | Move up to 1,000 emails to Trash |
| | `mark_spam` | Mark one or more emails as spam |
| | `advanced_filter` | Search + bulk action (`markRead`, `archive`, `applyLabel`, `trash`, etc.) with `dryRun: true` default |
| **Labels** | `list_labels` | List all system and user labels with IDs and unread counts |
| | `create_label` | Create new labels (supports `/` nesting like `Triage/Urgent`) |
| | `delete_label` | Delete a user-created label |
| **Extract** | `extract_addresses` | Extract unique deduplicated email addresses from search results |
| | `format_emails` | Filter, sort, and reformat fetched email objects into `json`, `table`, or `summary` |
| **Profile** | `get_profile` | Authenticated Gmail address, total messages, threads, and history ID |
| | `get_frequent_contacts` | Most-contacted addresses ranked from recent sent mail |

---

## 🚀 Step-by-Step Setup Guide

Follow these steps to get your Gmail MCP server running in under 5 minutes.

### 1. Create Google Cloud Project & Enable Gmail API
1. Open the [Google Cloud Console](https://console.cloud.google.com/).
2. **Create a New Project**: Click the project dropdown (top left) → **New Project** → Name it `Gmail MCP` → **Create**.
3. **Enable Gmail API**: Search for **Gmail API** → Click it → Click **Enable**.

### 2. Configure OAuth Consent Screen
1. Go to **APIs & Services** → **OAuth consent screen**.
2. Select **User Type**: **External** (or **Internal** for Google Workspace) → **Create**.
3. Fill in **App name** (e.g., `Gmail MCP`), **User support email**, and **Developer contact**.
4. **Add Test Users**: Under **Test users** (or Audience) → **+ ADD USERS** → add your Gmail address → **Save**.

### 3. Generate Desktop OAuth Credentials
1. Go to **APIs & Services** → **Credentials** → **+ CREATE CREDENTIALS** → **OAuth client ID**.
2. Select **Application type: Desktop app** → **Create**.
3. Download the JSON file and save it as `credentials.json` (recommended: `~/.gmail-mcp/credentials.json`, never inside a git repository).

### 4. Run the Setup Wizard
```bash
npx gmail-mcp-server setup
```

---

## 🖥️ Client Configuration

### Claude Desktop (`~/Library/Application Support/Claude/claude_desktop_config.json`)
```json
{
  "mcpServers": {
    "gmail": {
      "command": "npx",
      "args": ["-y", "gmail-mcp-server"],
      "env": {
        "GMAIL_CREDENTIALS_PATH": "/absolute/path/to/credentials.json"
      }
    }
  }
}
```

### Claude Code (`~/.claude/mcp.json`) & Cursor (`.cursor/mcp.json`)
Use the exact same `mcpServers.gmail` JSON block above, or run `npx gmail-mcp-server setup` to write it automatically.

---

## 🛠️ CLI Commands

```bash
npx gmail-mcp-server setup      # Interactive setup wizard
npx gmail-mcp-server auth       # Run OAuth2 flow
npx gmail-mcp-server serve      # Start MCP server over stdio (default)
npx gmail-mcp-server doctor     # Diagnose Node, credentials, token, and SDK health
npx gmail-mcp-server --help     # Show help
npx gmail-mcp-server --version  # Show version
```

---

## 🩺 Troubleshooting

1. **Run the Doctor**: `npx gmail-mcp-server doctor` diagnoses credentials, token status, and dependencies in one command.
2. **Missing `credentials.json`**: Pass an absolute path via `GMAIL_CREDENTIALS_PATH` in your MCP client config `env` block.
3. **Error 403 `access_denied`**: Add your Gmail address under **Test users** on your Google Cloud OAuth consent screen.
4. **Invalid Grant / Expired Token**: Run `npx gmail-mcp-server auth` to refresh `~/.gmail-mcp/token.json`.
5. **Port 3000 Busy**: Temporarily stop any local service using port 3000 while running `auth`.

---

## ❓ Frequently Asked Questions

### How do I connect Gmail to Claude Desktop, Claude Code, or Cursor?
Install Node.js 18+, download a Desktop OAuth `credentials.json` from Google Cloud Console with the Gmail API enabled, and run `npx gmail-mcp-server setup`. The wizard writes the MCP configuration for Claude Desktop, Claude Code, Cursor, or Windsurf and completes OAuth locally.

### Is `gmail-mcp-server` safe and private?
Yes. It runs 100% locally on your computer with zero third-party proxy servers or telemetry. OAuth tokens are stored in `~/.gmail-mcp/token.json`, and the requested scope is restricted to `gmail.modify` (no permanent delete or account admin privileges).

### What is the difference between `gmail-mcp-server` and the Agensi.io Gmail Command Center skill pack?
`gmail-mcp-server` is the free, MIT-licensed MCP server providing 22 Gmail API tools. **Gmail Command Center** on Agensi.io is a 5-skill AI agent suite + deterministic Python safety/deliverability/CRM scripts that teaches AI agents expert workflows on top of `gmail-mcp-server` AND integrates Agensi's pay-per-use live data tools (work-email finder, SMTP/catch-all verification, 80+ company datapoints, Google & Trustpilot reviews) with zero external API keys needed.

---

## 🔒 Security & Environment Variables

| Variable | Default | Description |
|----------|---------|-------------|
| `GMAIL_CREDENTIALS_PATH` | `./credentials.json` | Absolute or relative path to your OAuth `credentials.json` |
| `GMAIL_MCP_DIR` | `process.cwd()` | Base directory used when `GMAIL_CREDENTIALS_PATH` is unset |

---

## 🤝 Contributing

We welcome contributions! See [CONTRIBUTING.md](CONTRIBUTING.md).

```bash
git clone https://github.com/neutral-Stage/gmail-mcp-server.git
cd gmail-mcp-server
npm install
npm run build
npm run package:skill
```

## 📄 License

[MIT](LICENSE) — use it however you want.
