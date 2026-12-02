# Security Policy

## Local-First Privacy Architecture

`gmail-mcp-server` is intentionally built to keep your inbox data under your direct control:

- **100% Local Execution:** Runs locally over stdio on your machine with zero proxy servers, zero cloud relays, and zero telemetry.
- **Minimal OAuth Scope (`gmail.modify`):** Requests only `https://www.googleapis.com/auth/gmail.modify`. Permanent message deletion (`messages.delete`) and Google Workspace administrative actions are not requested or exposed.
- **Outside-Repo Token Storage:** Auto-refreshing OAuth tokens are stored at `~/.gmail-mcp/token.json`, outside any project working directory.
- **Safe Defaults:** Bulk filter operations (`advanced_filter`) default to `dryRun: true`. The companion Agensi skills enforce metadata-first PII screening (`BLOCK_SENSITIVE` for OTPs, banking, medical, and tax notices), prompt-injection quarantine, and draft-first outreach (`create_draft`).

## Never Commit Secrets

Never commit `credentials.json`, `token.json`, `.env`, or `*.pem` files to Git. Store your Google Desktop OAuth file in a private local folder such as `~/.gmail-mcp/credentials.json` and pass its absolute path via `GMAIL_CREDENTIALS_PATH`.

## Supported Versions

| Version | Supported |
|---|---|
| `2.x` | Yes |
| `< 2.0` | No (please upgrade via `npx @sar333/gmail-mcp-server@latest`) |

## Reporting a Vulnerability

If you discover a security vulnerability in `gmail-mcp-server` or its companion skill scripts:

1. **Do not** open a public GitHub issue with exploit details.
2. Report it privately using **GitHub Security Advisories** (**Security -> Advisories -> Report a vulnerability** on `neutral-Stage/gmail-mcp-server`) or contact the maintainer directly.
3. Include reproduction steps, affected version, and potential impact. We aim to acknowledge reports within 72 hours and ship fixes promptly.
