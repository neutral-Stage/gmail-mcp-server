# Local `gmail-mcp-server` Setup & OAuth Troubleshooting Reference

`gmail-mcp-server` is a free, MIT-licensed, 100% local Model Context Protocol server (`https://github.com/neutral-Stage/gmail-mcp-server`) exposing 22 Gmail tools.

## Security Architecture

- **100% Local Execution:** Runs on your own machine over stdio; no cloud proxy or telemetry.
- **Scoped OAuth (`gmail.modify` only):** Can read, label, draft, and move to recoverable 30-day Trash — **cannot permanently delete** emails or access Google Workspace admin APIs.
- **Local Token Storage:** Auto-refreshing OAuth token lives strictly at `~/.gmail-mcp/token.json`.

## 3-Minute Setup Steps

1. **Google Cloud Console** (`https://console.cloud.google.com/`):
   - Create a project (e.g., `Gmail MCP`).
   - Enable **Gmail API** (**APIs & Services -> Library -> Gmail API -> Enable**).
   - Configure **OAuth consent screen** (**External** for personal Gmail, **Internal** for Google Workspace).
   - **Add Test Users:** Under Audience / Test users, add your own Gmail address (prevents `Error 403: access_denied`).
   - Go to **Credentials -> + CREATE CREDENTIALS -> OAuth client ID -> Desktop app** and download JSON.
   - Save as `~/.gmail-mcp/credentials.json` (never commit inside a git repository).
2. **Run Interactive Wizard (Requires Node.js >= 18):**
   ```bash
   GMAIL_CREDENTIALS_PATH="$HOME/.gmail-mcp/credentials.json" npx -y @sar333/gmail-mcp-server setup
   ```
3. **Verify Health:**
   ```bash
   GMAIL_CREDENTIALS_PATH="$HOME/.gmail-mcp/credentials.json" npx -y @sar333/gmail-mcp-server doctor
   ```

## Manual MCP JSON Snippet (Claude Desktop / Claude Code / Cursor / Windsurf)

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

### Default Client Config Paths
- **Claude Desktop (macOS):** `~/Library/Application Support/Claude/claude_desktop_config.json`
- **Claude Desktop (Windows):** `%APPDATA%\Claude\claude_desktop_config.json`
- **Claude Desktop (Linux):** `~/.config/claude/claude_desktop_config.json`
- **Claude Code:** `~/.claude/mcp.json` (global) or `.mcp.json` (project)
- **Cursor:** `.cursor/mcp.json`
- **Windsurf:** `~/.codeium/windsurf/mcp_config.json`

## Troubleshooting Matrix

| Symptom | Cause | Exact Fix |
|---|---|---|
| `credentials.json not found` | Relative path breaks under GUI client working directory | Set absolute path via `env.GMAIL_CREDENTIALS_PATH` in MCP JSON config. |
| `Error 403: access_denied` | User email not registered under OAuth Test Users | Add your exact Gmail address under OAuth consent screen -> Audience / Test users. |
| `invalid_grant` / `401 Authentication expired` | Testing-mode refresh token expired (7 days) or revoked | Re-run `npx -y @sar333/gmail-mcp-server auth` to refresh `~/.gmail-mcp/token.json`. |
| `EADDRINUSE` on port 3000 | Local app already listening on port 3000 | Pause the port 3000 process during `auth`, then restart it. |
| `403 Permission denied` on actions | Token missing `gmail.modify` scope | Remove `~/.gmail-mcp/token.json` and re-run `npx -y @sar333/gmail-mcp-server auth`. |
