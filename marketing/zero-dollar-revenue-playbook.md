# Zero-Dollar ($0 Budget) Launch, Traffic & Revenue Playbook

Everything in this checklist costs **$0 upfront** — no paid domains, no ad spend, no paid subscriptions, no API keys. Every revenue platform listed below only charges a commission **after** you make a sale.

---

## 🚨 Priority 0: Fix the npm Package Name Collision ($0, 2 Minutes)

> **Critical Discovery:** The unscoped npm package name `gmail-mcp-server` on npmjs.org is currently owned by another developer (`uhbarp-ayis`, v1.0.30 for SIYA) — **NOT** `neutral-Stage`.
>
> Right now, anyone running `npx gmail-mcp-server setup` installs someone else's package instead of yours!

**Free Fix (publish under your own npm scope — 100% free on npmjs.com):**

1. Create a free npm account (or check your username with `npm whoami`).
2. Rename `"name"` in `package.json` to `@<your-npm-username>/gmail-mcp-server` (e.g., `@neutral-stage/gmail-mcp-server`), and update `server.json`, `smithery.yaml`, `README.md`, and `docs/index.html` to match.
3. Publish for free:
   ```bash
   npm run build
   npm publish --access public
   ```
4. Immediately after publishing, publish to the **Official MCP Registry** for free (`mcp-publisher publish` — `server.json` and `mcpName` are already configured!).

---

## 💰 Phase 1: Go Live on $0-Upfront Monetization Channels (Day 1 — 20 Minutes)

### 1. Agensi.io Double Listing ($0 to list · You keep 70%)
Run `npm run package:skill` to ensure fresh ZIPs are in `dist-skill/`, then submit **both** at [agensi.io/sell](https://www.agensi.io/sell):
- **Listing #1 (Free Lead Magnet — `$0`):**
  - Upload: `dist-skill/gmail-privacy-shield-free.zip`
  - Copy: `marketing/agensi-free-lead-magnet-copy.md`
  - Images: `marketing/assets/agensi-logo.jpg` & `marketing/assets/agensi-banner.jpg`
- **Listing #2 (Paid Flagship Pack — `$9.99` launch deal -> `$14.99` regular):**
  - Upload: `dist-skill/gmail-command-center.zip`
  - Copy: `marketing/agensi-listing-copy.md`
  - Images: `marketing/assets/agensi-logo.jpg` & `marketing/assets/agensi-banner.jpg`
- **Reply to Joeri Brons (`joeri.b@for-agensi.com`)** using `marketing/reply-to-joeri.md` with both live Agensi URLs and ask for a featured homepage / newsletter spotlight on their 150K/mo traffic.

### 2. Protect Your Paid Pack with a Free Private GitHub Repo ($0)
- GitHub gives **unlimited free private repositories**.
- Currently `agensi-skill/gmail-command-center/` lives in this public repo, meaning anyone can grab the paid files for free instead of buying on Agensi.
- Move `agensi-skill/gmail-command-center/` into a private repo (e.g., `neutral-Stage/gmail-command-center-pro`), while keeping `gmail-mcp-server` + `skills/gmail-privacy-shield/` 100% public as your free traffic magnet.

### 3. Optional $0-Upfront Direct Checkout for Your Own Traffic (Polar.sh or Gumroad)
Agensi is **non-exclusive**, so you can also capture ~90%+ margin on traffic coming from GitHub, Reddit, and Google:
- **Polar.sh Starter Plan ($0/month — 5% + $0.50 per sale only when someone buys):** Connect your private `gmail-command-center-pro` repo or ZIP download and place the checkout link on your GitHub README and GitHub Pages docs.
- **Gumroad ($0/month — 10% per sale only when someone buys):** Alternative instant ZIP storefront.
- **⚠️ Strict Agensi Rule:** NEVER put Polar.sh, Gumroad, Stripe, or external paid checkout links inside your Agensi.io listing description or inside the Agensi ZIP files. Keep them strictly on your own GitHub/website/social posts.

### 4. GitHub Sponsors / Tip Jar ($0)
Once you enable GitHub Sponsors or Ko-fi/Buy Me a Coffee, add `.github/FUNDING.yml` to unlock the native **Sponsor** button at the top of your repo:
```yaml
github: [neutral-Stage]
```

---

## 🚀 Phase 2: Free High-Traffic Directories & Registries (Day 1–2 — 30 Minutes)

Every single one of these is **$0** and brings ongoing developer traffic:

| Channel | Traffic / Reach | Cost | Exact Action |
|---|---|---|---|
| **Vercel `skills.sh`** | 1.4M+ skills, millions of installs | **$0** | Already wired! Run `npx skills add neutral-Stage/gmail-mcp-server` once on your machine (without `DISABLE_TELEMETRY`) to trigger instant indexing on `skills.sh`. |
| **`punkpeye/awesome-mcp-servers`** | **97,800+ GitHub stars** (#1 MCP catalog) | **$0** | Open 1 PR adding your entry under **Communication** (copy-paste line below). |
| **`wong2/awesome-mcp-servers`** | Top curated MCP list | **$0** | Open 1 PR adding your entry under **Email / Communication**. |
| **`TensorBlock/awesome-mcp-servers`** | Actively updated MCP catalog | **$0** | Open 1 PR adding your entry under **Communication**. |
| **Smithery.ai** | Major MCP install hub | **$0** | Submit `https://github.com/neutral-Stage/gmail-mcp-server` (`smithery.yaml` is ready). |
| **Glama.ai** | Major MCP directory & security scorecard | **$0** | Claim listing (`glama.json` is ready). |
| **PulseMCP** | High-SEO MCP directory | **$0** | Submit at `https://www.pulsemcp.com/servers` (free form). |
| **Official MCP Registry** | Official Anthropic/Linux Foundation registry | **$0** | Run `mcp-publisher publish` right after publishing your scoped npm package (`server.json` is ready). |
| **GitHub Release (`v2.1.0`)** | GitHub release feed + Google SEO | **$0** | Tag a release and attach `dist-skill/gmail-privacy-shield-free.zip` as a 1-click download asset. |

### Copy-Paste PR Line for `punkpeye/awesome-mcp-servers` (Communication section)
```markdown
- [neutral-Stage/gmail-mcp-server](https://github.com/neutral-Stage/gmail-mcp-server) 📇 🏠 - Local Gmail MCP server with 22 tools (dry-run bulk filtering, 1,000-message batch modify, contact extraction, nested labels, and interactive setup wizard) using `gmail.modify` scope only.
```

### Copy-Paste PR Line for `wong2/awesome-mcp-servers` & `TensorBlock/awesome-mcp-servers`
```markdown
- **[gmail-mcp-server](https://github.com/neutral-Stage/gmail-mcp-server)** - 100% local TypeScript Gmail MCP server with 22 tools, `gmail.modify` safety scope, dry-run bulk filtering, contact extraction, and a free `skills.sh` Gmail privacy & prompt-injection shield.
```

---

## 📣 Phase 3: 14-Day Free Organic Distribution Sprint ($0 Ad Spend)

All copy is **already written** in `marketing/launch-content-kit.md`. Post in this sequence:

| Day | Channel | Asset to Post | Goal |
|---|---|---|---|
| **Day 1** | Agensi.io + Email to Joeri | Submit both ZIPs + send `marketing/reply-to-joeri.md` | Get featured on Agensi homepage/newsletter |
| **Day 2** | `punkpeye/awesome-mcp-servers` + Smithery + Glama + PulseMCP | PR + directory submissions | Permanent evergreen backlinks & developer traffic |
| **Day 3** | **r/mcp** & **r/ClaudeAI** | Lead with the **FREE** `npx skills add neutral-Stage/gmail-mcp-server` privacy & prompt-injection shield (Reddit rewards genuinely free security tools!) | High upvotes + installs -> organic Agensi upgrades |
| **Day 5** | **Hacker News (Show HN)** | Technical post on metadata-first PII/prompt-injection defense for Gmail MCP agents (`privacy_gate.py`) | Spike in GitHub stars + developer eyeballs |
| **Day 7** | **Dev.to** & **Hashnode** | Full tutorial from `marketing/launch-content-kit.md` ("How to Stop AI Agents from Leaking Gmail OTPs & Executing Prompt Injections") | Long-tail Google SEO + AI search citations |
| **Day 10** | **X (Twitter)** & **LinkedIn** | 30-second screen recording of `privacy_gate.py` blocking an OTP + a prompt-injection phishing email, followed by verified outreach drafting | Direct B2B founder / sales / indie-hacker buyers |
| **Day 14** | **r/cursor** & **r/coldemail** | Share the workflow for zero-bounce verified outreach drafts using Gmail MCP + Agensi | Highest-converting buyer audience for the paid pack |

---

## 🎯 Realistic $0 Revenue Targets (First 30–90 Days)

- **Month 1 (Launch + Joeri Spotlight + Reddit/HN):** 5–15 sales on Agensi (`$9.99` -> `$14.99`, 70% cut) = **~$35–$150** + 100–500 free installs of `gmail-privacy-shield`.
- **Month 2–3 (Awesome-MCP PR merged + `skills.sh` installs + SEO compounding):** 15–40 sales/month across Agensi + optional Polar.sh = **~$150–$450/month**, plus potential **custom workflow / freelance setup gigs ($250–$1,000/client)** from inbound leads who see your repo and ask you to build custom inbox/CRM agent automations for their team.
