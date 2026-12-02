# Changelog

All notable changes to `gmail-mcp-server` and its companion Agensi.io AI agent skill packs are documented here.

The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and [Semantic Versioning](https://semver.org/).

## [Unreleased]

### Added
- **Official MCP Registry, `skills.sh` & Directory Manifests:** Added `server.json` (`2025-12-11` schema), `package.json` `mcpName` ownership verification, `smithery.yaml`, `glama.json`, `CITATION.cff`, `docs/.well-known/mcp.json`, and `docs/.well-known/skills/index.json` (RFC 8615 Agent Skills discovery).
- **LLM & Bot Discovery Stack:** Added `llms.txt` and `llms-full.txt` at repo root and `docs/`, AI-crawler-friendly `docs/robots.txt`, `docs/sitemap.xml`, and JSON-LD structured data (`SoftwareApplication`, `Offer`, `HowTo`, `FAQPage`) on the documentation site.
- **Companion AI Agent Skills (`skills.sh` + Agensi.io):**
  - **Gmail Command Center** (`agensi-skill/gmail-command-center/`): 5 specialized `SKILL.md` skills (`gmail-inbox-triage`, `gmail-sender-intel`, `gmail-verified-outreach`, `gmail-reply-copilot`, `gmail-setup-doctor`), 3 shared protocol references, and 3 offline deterministic stdlib Python guardrail scripts (`privacy_screener.py`, `deliverability_gate.py`, `crm_scorer.py`).
  - **Gmail Privacy Shield & MCP Setup Doctor (Free)** (`skills/gmail-privacy-shield/`): Free read-only offline PII, phishing & prompt-injection auditor (`privacy_gate.py`) plus guided 3-minute local setup doctor — natively installable via `npx skills add neutral-Stage/gmail-mcp-server`.
- **Automated Skill Validation & Packaging:** Added `npm run package:skill` and `npm run test:skill` (`scripts/package-agensi-skill.mjs`, `scripts/test-agensi-skill.py`) plus repository manifest validation in CI.
- **Community & Trust Standards:** Added `SECURITY.md`, `CODE_OF_CONDUCT.md`, `CHANGELOG.md`, and `.github/PULL_REQUEST_TEMPLATE.md`.

### Fixed
- Renamed npm package from unscoped `gmail-mcp-server` to scoped `@sar333/gmail-mcp-server` (`publishConfig.access: "public"`) across CLI, setup wizard, MCP manifests, skills, and docs to avoid npm name collision.
- Updated outdated repository URL in `src/cli.ts` `--help` output to `https://github.com/neutral-Stage/gmail-mcp-server`.
- Corrected tool count across README and documentation from 20 to 22 (explicitly listing `extract_addresses` and `format_emails`).

## [2.0.0] - 2026-04-08

### Added
- Modular TypeScript architecture across `src/tools/` (22 MCP tools with Zod schema validation).
- Interactive CLI wizard (`npx @sar333/gmail-mcp-server setup`), local OAuth flow (`auth`), and diagnostic checks (`doctor`).
- Dry-run-first `advanced_filter`, 1,000-message `batch_modify_emails`, `extract_addresses`, `format_emails`, and `get_frequent_contacts`.
- GitHub Pages landing page (`docs/`) and automated GitHub Actions CI.
