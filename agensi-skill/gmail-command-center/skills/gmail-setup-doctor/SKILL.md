---
name: gmail-setup-doctor
description: Guided 3-minute setup, client configuration, and OAuth troubleshooting wizard for connecting the free open-source gmail-mcp-server to Claude Desktop, Claude Code, Cursor, Codex CLI, Windsurf, or Gemini CLI. Use when the user wants to connect their Gmail account, install gmail-mcp-server, fix OAuth token errors, or run Gmail MCP diagnostics.
version: 1.0.0
summary: Step-by-step guided installation, MCP config generator, and OAuth diagnostics for the local open-source gmail-mcp-server (22 Gmail tools, 100% local tokens).
when_to_use: |
  - User asks how to connect Gmail to Claude Desktop, Claude Code, Cursor, Codex CLI, Windsurf, or Gemini CLI
  - User hits a missing Gmail MCP tool error and wants to set up gmail-mcp-server
  - User gets Google OAuth errors (invalid_grant, missing credentials.json, port 3000 busy, expired token, 403 scope error)
  - User wants to verify their Gmail MCP setup or build custom Gmail search/filter playbooks
tags:
  - gmail-mcp
  - mcp-setup
  - oauth
  - diagnostics
  - developer-tools
keywords:
  - gmail mcp server setup
  - connect gmail to claude
  - connect gmail to cursor
  - gmail oauth troubleshooting
  - npx @sar333/gmail-mcp-server
use_cases:
  - Connect Gmail to Claude Code, Claude Desktop, Cursor, or Windsurf in under 5 minutes
  - Diagnose and repair expired Gmail OAuth tokens or missing credentials.json files
  - Verify Node.js, credentials, and token health with npx @sar333/gmail-mcp-server doctor
  - Generate exact MCP JSON config blocks for macOS, Windows, and Linux clients
---

# Gmail Setup Doctor (`gmail-mcp-server` Onboarding & Diagnostics)

This skill helps users connect the free, open-source, 100% local **`gmail-mcp-server`** (`https://github.com/neutral-Stage/gmail-mcp-server`) so the other skills in **Gmail Command Center** can read threads, organize labels, extract contacts, and stage drafts directly in Gmail.

> **Privacy Guarantee:** `gmail-mcp-server` runs locally on the user's own machine. OAuth tokens live strictly at `~/.gmail-mcp/token.json`, scope is limited to `gmail.modify` (no permanent delete or admin access), and no third-party proxy ever touches the user's inbox.

## Step-by-Step Procedure

### Step 1: Check Current Connection Status
1. Inspect whether Gmail MCP tools (`get_profile`, `search_emails`, `list_labels`) are already present in this session.
   - If **already connected**, call `get_profile()` to confirm the active mailbox, message/thread counts, and tell the user they are ready to run `gmail-inbox-triage`, `gmail-sender-intel`, `gmail-verified-outreach`, or `gmail-reply-copilot`.
   - If **not connected** (or returning auth errors), ask which AI client and OS the user is on (Claude Desktop, Claude Code, Cursor, Windsurf, Codex CLI, or Gemini CLI; macOS, Windows, or Linux).

### Step 2: Check Prerequisites (Only If Terminal Access Is Available & Approved)
Ask before running local diagnostic commands:
```bash
node -v
npx -y @sar333/gmail-mcp-server doctor
```
Requires **Node.js >= 18**.

### Step 3: Guide Google Cloud Desktop OAuth Setup (One-Time, ~3 Minutes)
If the user does not yet have `credentials.json`, walk them through these exact 6 steps:
1. Open Google Cloud Console (`https://console.cloud.google.com/`) and create a project (e.g., `Gmail MCP`).
2. Enable **Gmail API** (**APIs & Services -> Library -> Gmail API -> Enable**).
3. Configure **OAuth consent screen** (**External** for personal Gmail, or **Internal** for Google Workspace). Fill app name and developer email.
4. **Critical step most users miss:** Under **Test users** (or Audience), click **+ ADD USERS** and add your own Gmail address. Without this, Google returns `Error 403: access_denied`.
5. Go to **APIs & Services -> Credentials -> + CREATE CREDENTIALS -> OAuth client ID -> Application type: Desktop app**.
6. Download the JSON file and save it as `credentials.json` in a stable private folder (e.g., `~/.gmail-mcp/credentials.json`), **never inside a git repository**.

### Step 4: Configure the User's AI Client
Recommend the interactive wizard first:
```bash
GMAIL_CREDENTIALS_PATH="$HOME/.gmail-mcp/credentials.json" npx -y @sar333/gmail-mcp-server setup
```
Or provide the exact client configuration block:

- **Claude Desktop** (`~/Library/Application Support/Claude/claude_desktop_config.json` on macOS, `%APPDATA%\Claude\claude_desktop_config.json` on Windows, `~/.config/claude/claude_desktop_config.json` on Linux):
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
- **Claude Code** (`~/.claude/mcp.json` or `.mcp.json`), **Cursor** (`.cursor/mcp.json`), **Windsurf** (`~/.codeium/windsurf/mcp_config.json`): same `mcpServers.gmail` JSON object.
- **Authenticate & Verify:**
  ```bash
  GMAIL_CREDENTIALS_PATH="$HOME/.gmail-mcp/credentials.json" npx -y @sar333/gmail-mcp-server auth
  GMAIL_CREDENTIALS_PATH="$HOME/.gmail-mcp/credentials.json" npx -y @sar333/gmail-mcp-server doctor
  ```
  Then restart the AI client so it loads all 22 Gmail tools.

### Step 5: Troubleshooting Decision Matrix

| Error / Symptom | Root Cause | Exact Fix |
|---|---|---|
| `credentials.json not found` | Relative path differs when launched by AI client | Set absolute path via `env.GMAIL_CREDENTIALS_PATH` in MCP config. |
| `Error 403: access_denied` during browser OAuth | Gmail account not added to OAuth Test Users | Google Cloud Console -> OAuth consent screen -> Audience/Test users -> add your exact Gmail address. |
| `invalid_grant` or `401 Authentication expired` | Testing-mode refresh tokens expire after 7 days or token revoked | Run `npx -y @sar333/gmail-mcp-server auth` to re-authorize and refresh `~/.gmail-mcp/token.json`. |
| `EADDRINUSE` on port `3000` | Another local dev server is listening on port 3000 | Stop the process on port 3000 temporarily while running `auth`, then restart it. |
| `403 Permission denied` on send/label | OAuth token missing `gmail.modify` scope | Delete `~/.gmail-mcp/token.json` and re-run `npx -y @sar333/gmail-mcp-server auth`, ensuring all requested checkboxes are ticked. |
| Tools don't appear in client | Client hasn't reloaded MCP config or JSON syntax error | Validate JSON config syntax, confirm Node >= 18 is on PATH, and fully restart the AI client. |

## Hard Boundaries

- NEVER ask the user to paste the contents of `credentials.json`, `client_secret`, or `token.json` into chat.
- NEVER ask the user for Hunter, Apollo, BounceBan, The Companies API, or SERP API keys — those are handled automatically by Agensi tools with zero buyer keys.
- Always confirm before modifying a user's local MCP config file.
