#!/usr/bin/env node
/**
 * Validates all human & bot discoverability manifests across the repository:
 *   - server.json (Official MCP Registry 2025-12-11 schema rules)
 *   - package.json mcpName ownership match
 *   - glama.json & smithery.yaml presence and structure
 *   - llms.txt, llms-full.txt, docs/llms.txt, docs/llms-full.txt
 *   - docs/.well-known/mcp.json (all 22 tools declared)
 *   - docs/index.html JSON-LD validity
 *   - Community health files (SECURITY.md, CODE_OF_CONDUCT.md, CHANGELOG.md, CITATION.cff)
 */

import { existsSync, readFileSync } from "fs";
import { join } from "path";

const ROOT = process.cwd();
const errors = [];

function mustExist(rel) {
  const full = join(ROOT, rel);
  if (!existsSync(full)) {
    errors.push(`Missing required discovery file: ${rel}`);
    return null;
  }
  return readFileSync(full, "utf8");
}

const pkgRaw = mustExist("package.json");
const serverRaw = mustExist("server.json");
const glamaRaw = mustExist("glama.json");
const smitheryRaw = mustExist("smithery.yaml");
const wellKnownRaw = mustExist("docs/.well-known/mcp.json");
const wellKnownSkillsRaw = mustExist("docs/.well-known/skills/index.json");
const indexHtml = mustExist("docs/index.html");

for (const f of [
  "skills/gmail-privacy-shield/SKILL.md",
  "llms.txt",
  "llms-full.txt",
  "docs/llms.txt",
  "docs/llms-full.txt",
  "docs/robots.txt",
  "docs/sitemap.xml",
  "SECURITY.md",
  "CODE_OF_CONDUCT.md",
  "CHANGELOG.md",
  "CITATION.cff",
  ".github/PULL_REQUEST_TEMPLATE.md",
]) {
  mustExist(f);
}

if (pkgRaw && serverRaw) {
  const pkg = JSON.parse(pkgRaw);
  const srv = JSON.parse(serverRaw);

  if (!pkg.mcpName) errors.push("package.json is missing required 'mcpName' for Official MCP Registry verification.");
  if (pkg.mcpName !== srv.name) {
    errors.push(`package.json mcpName ('${pkg.mcpName}') must match server.json name ('${srv.name}').`);
  }
  if (!srv.description || srv.description.length > 100) {
    errors.push(`server.json description must be <= 100 chars (got ${srv.description?.length ?? 0}).`);
  }
  if (pkg.name.startsWith("@") && pkg.publishConfig?.access !== "public") {
    errors.push(`Scoped package '${pkg.name}' should set publishConfig.access = "public" in package.json.`);
  }
  if (!Array.isArray(srv.packages) || srv.packages.length === 0) {
    errors.push("server.json must declare at least one package entry.");
  } else {
    const first = srv.packages[0];
    if (first.registryType !== "npm" || first.identifier !== pkg.name) {
      errors.push(`server.json packages[0] must reference npm package '${pkg.name}'.`);
    }
    if (first.transport?.type !== "stdio") {
      errors.push("server.json packages[0].transport.type must be 'stdio'.");
    }
  }
}

if (glamaRaw) {
  const glama = JSON.parse(glamaRaw);
  if (!Array.isArray(glama.maintainers) || glama.maintainers.length === 0) {
    errors.push("glama.json must list at least one GitHub maintainer.");
  }
}

if (smitheryRaw) {
  if (!smitheryRaw.includes("type: stdio") || !smitheryRaw.includes("commandFunction:")) {
    errors.push("smithery.yaml must define startCommand.type: stdio and commandFunction.");
  }
}

if (wellKnownRaw) {
  const card = JSON.parse(wellKnownRaw);
  if (!Array.isArray(card.tools) || card.tools.length !== 22) {
    errors.push(`docs/.well-known/mcp.json expected 22 tools, found ${card.tools?.length ?? 0}.`);
  }
}

if (wellKnownSkillsRaw) {
  const skillsIdx = JSON.parse(wellKnownSkillsRaw);
  if (!Array.isArray(skillsIdx.skills) || skillsIdx.skills.length === 0) {
    errors.push("docs/.well-known/skills/index.json must declare at least one skill.");
  } else {
    for (const s of skillsIdx.skills) {
      if (!s.name || !s.description || !Array.isArray(s.files) || !s.files.includes("SKILL.md")) {
        errors.push(`Invalid skill entry in docs/.well-known/skills/index.json: ${JSON.stringify(s)}`);
        continue;
      }
      for (const f of s.files) {
        const synced = join(ROOT, "docs", ".well-known", "skills", s.name, f);
        if (!existsSync(synced)) {
          errors.push(`Missing well-known skill asset: docs/.well-known/skills/${s.name}/${f}`);
        }
      }
    }
  }
}

if (indexHtml) {
  const match = indexHtml.match(/<script type="application\/ld\+json">([\s\S]*?)<\/script>/);
  if (!match) {
    errors.push("docs/index.html is missing JSON-LD structured data.");
  } else {
    try {
      const ld = JSON.parse(match[1]);
      if (!Array.isArray(ld["@graph"]) || ld["@graph"].length < 4) {
        errors.push("docs/index.html JSON-LD @graph expected at least 4 schema entries.");
      }
    } catch (err) {
      errors.push(`docs/index.html JSON-LD invalid JSON: ${err.message}`);
    }
  }
}

if (errors.length > 0) {
  console.error("Discovery validation FAILED:\n" + errors.map((e) => `  - ${e}`).join("\n"));
  process.exit(1);
}

console.log("✓ All MCP registry, skills.sh, well-known, AI bot, SEO/GEO/AEO, and community discovery manifests validated cleanly!");
