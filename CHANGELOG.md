# Changelog

All notable changes to `gmail-mcp-server` and its companion Agensi.io AI agent skill packs are documented here.

The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and [Semantic Versioning](https://semver.org/).

## [Unreleased]

## [2.0.1] - 2026-12-05

### Added
- **Refreshed npm & GitHub Launch Experience:** Published `@sar333/gmail-mcp-server@2.0.1` to npm with updated `README.md` featuring live guardrails demo media, companion skill links, and hosted Apify MCP Actor cross-links.
- **2nd Free Companion Skill (`skills.sh` / RFC 8615):** Added offline `email-deliverability-gate` (`skills/email-deliverability-gate/scripts/deliverability_gate.py`) alongside `gmail-privacy-shield` under `docs/.well-known/skills/index.json` (`npx skills add neutral-Stage/gmail-mcp-server`).
- **3 SEO/AEO Landing Guides & Unified GEO:** Shipped Swiss Architectural docs + sound-synced 24s demo video alongside `gmail-prompt-injection-shield.html`, `gmail-cold-outreach-mcp.html`, and `gmail-inbox-to-crm-mcp.html`, unified root/docs `llms.txt` and `llms-full.txt`, and enabled IndexNow verification.
- **Official MCP Registry Sync Workflow:** Added `publish-mcp-registry.yml` GitHub Actions OIDC publisher for `io.github.neutral-Stage/gmail-mcp-server` (`v2.0.1`).

### Changed
- Converted earlier unreleased `2.0.0`–`2.0.1` manifest, `server.json`, `.well-known/mcp.json`, and skill additions into the `2.0.1` release baseline:
- **Official MCP Registry, `skills.sh` & Directory Manifests:** Added `server.json` (`2025-12-11` schema), `package.json` `mcpName` ownership verification, `smithery.yaml`, `glama.json`, `CITATION.cff`, `docs/.well-known/mcp.json`, and `docs/.well-known/skills/index.json` (RFC 8615 Agent Skills discovery).
- **LLM & Bot Discovery Stack:** Added `llms.txt` and `llms-full.txt` at repo root and `docs/`, AI-crawler-friendly `docs/robots.txt`, `docs/sitemap.xml`, and JSON-LD structured data (`SoftwareApplication`, `Offer`, `HowTo`, `FAQPage`) on the documentation site.
- **Companion AI Agent Skills (`skills.sh` + Agensi.io):**
  - **Gmail Privacy Shield & MCP Setup Doctor (Free)** (`skills/gmail-privacy-shield/`): Free read-only offline PII, phishing & prompt-injection auditor (`privacy_gate.py`) plus guided 3-minute local setup doctor — natively installable via `npx skills add neutral-Stage/gmail-mcp-server`.
  - **Gmail Command Center (Commercial 5-Skill Pack on Agensi.io):** Companion paid 5-skill suite (`gmail-inbox-triage`, `gmail-sender-intel`, `gmail-verified-outreach`, `gmail-reply-copilot`, `gmail-setup-doctor`) maintained separately on Agensi.io.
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
