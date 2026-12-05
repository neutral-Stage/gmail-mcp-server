#!/usr/bin/env node
/**
 * Validates and packages the free companion skills into:
 *   dist-skill/gmail-privacy-shield-free.zip
 *   dist-skill/email-deliverability-gate-free.zip
 *   dist-skill/email-crm-contact-scorer-free.zip
 * and syncs docs/.well-known/skills/index.json for RFC 8615 agent skill discovery.
 *
 * Enforces Agensi packaging rules, YAML frontmatter checks, script size limits (<20 KB),
 * offline security hygiene, no hardcoded Agensi tool prices, and unit tests.
 */

import {
  readdirSync,
  readFileSync,
  statSync,
  mkdirSync,
  rmSync,
  chmodSync,
  existsSync,
  writeFileSync,
  copyFileSync,
} from "fs";
import { join, relative, extname, basename, dirname } from "path";
import { execFileSync } from "child_process";

const ROOT = process.cwd();
const OUT_DIR = join(ROOT, "dist-skill");
const WELL_KNOWN_SKILLS_DIR = join(ROOT, "docs", ".well-known", "skills");

const PACKAGES = [
  {
    label: "Free Lead-Magnet Skill (Gmail Privacy Shield)",
    srcDir: join(ROOT, "skills", "gmail-privacy-shield"),
    zipName: "gmail-privacy-shield-free.zip",
    minSkills: 1,
    maxSkills: 1,
    publishWellKnown: true,
  },
  {
    label: "Free Deliverability Skill (Email Deliverability Gate)",
    srcDir: join(ROOT, "skills", "email-deliverability-gate"),
    zipName: "email-deliverability-gate-free.zip",
    minSkills: 1,
    maxSkills: 1,
    publishWellKnown: true,
  },
  {
    label: "Free CRM Scorer Skill (Email CRM Contact Scorer)",
    srcDir: join(ROOT, "skills", "email-crm-contact-scorer"),
    zipName: "email-crm-contact-scorer-free.zip",
    minSkills: 1,
    maxSkills: 1,
    publishWellKnown: true,
  },
];

const FORBIDDEN_EXTENSIONS = new Set([
  ".exe", ".dll", ".so", ".dylib", ".bin", ".app", ".dmg",
  ".msi", ".deb", ".rpm", ".wasm", ".class", ".jar", ".war",
]);

const FORBIDDEN_SCRIPT_PATTERNS = [
  { name: "subprocess", regex: /\bsubprocess\b/ },
  { name: "os.system", regex: /\bos\.system\b/ },
  { name: "os.environ", regex: /\bos\.environ\b/ },
  { name: "eval/exec", regex: /\b(?:eval|exec)\s*\(/ },
  { name: "urllib/requests/socket", regex: /\b(?:urllib|requests|httpx|http\.client|socket)\b/ },
];

const PRICE_PATTERN = /\$\d+(?:\.\d+)?\s*(?:per\s+(?:call|record|result|10|100|page|row)|\/\s*(?:call|record|result))/i;

function walk(dir) {
  const files = [];
  for (const entry of readdirSync(dir, { withFileTypes: true })) {
    if (entry.name === ".DS_Store" || entry.name === "__pycache__" || entry.name === ".git") continue;
    const full = join(dir, entry.name);
    if (entry.isDirectory()) files.push(...walk(full));
    else files.push(full);
  }
  return files;
}

function parseFrontmatter(content) {
  const match = content.match(/^---\r?\n([\s\S]*?)\r?\n---/);
  if (!match) return null;
  const fm = {};
  for (const line of match[1].split(/\r?\n/)) {
    const kv = line.match(/^([a-zA-Z0-9_-]+):\s*(.*)$/);
    if (kv) fm[kv[1]] = kv[2].trim();
  }
  return fm;
}

const errors = [];
const validated = [];

for (const pkg of PACKAGES) {
  const files = walk(pkg.srcDir);
  const skillFiles = [];
  const pyFiles = [];

  for (const file of files) {
    const rel = relative(pkg.srcDir, file);
    const ext = extname(file).toLowerCase();

    if (FORBIDDEN_EXTENSIONS.has(ext)) {
      errors.push(`[${pkg.zipName}] Forbidden binary/executable file type: ${rel}`);
    }

    const content = readFileSync(file, "utf8");

    if (basename(file) === "SKILL.md") {
      skillFiles.push(file);
      const fm = parseFrontmatter(content);
      const parentName = basename(dirname(file));
      if (!fm) {
        errors.push(`[${pkg.zipName}] Missing YAML frontmatter in ${rel}`);
      } else {
        if (!fm.name) errors.push(`[${pkg.zipName}] Missing required frontmatter 'name' in ${rel}`);
        if (!fm.description) errors.push(`[${pkg.zipName}] Missing required frontmatter 'description' in ${rel}`);
        if (fm.name && fm.name !== parentName) {
          errors.push(`[${pkg.zipName}] Frontmatter name '${fm.name}' does not match folder '${parentName}' in ${rel}`);
        }
        if (fm.name && !/^[a-z0-9-]+$/.test(fm.name)) {
          errors.push(`[${pkg.zipName}] Invalid skill name '${fm.name}' in ${rel}`);
        }
      }
      if (PRICE_PATTERN.test(content)) {
        errors.push(`[${pkg.zipName}] Hardcoded Agensi tool price detected in ${rel}`);
      }
    }

    if (ext === ".py") {
      pyFiles.push(file);
      const bytes = statSync(file).size;
      if (bytes > 20 * 1024) {
        errors.push(`[${pkg.zipName}] Script ${rel} exceeds Agensi 20 KB guideline (${bytes} bytes)`);
      }
      for (const rule of FORBIDDEN_SCRIPT_PATTERNS) {
        if (rule.regex.test(content)) {
          errors.push(`[${pkg.zipName}] Security check failed in ${rel}: forbidden pattern '${rule.name}'`);
        }
      }
      chmodSync(file, 0o755);
      try {
        execFileSync(
          "python3",
          ["-B", "-c", "import ast, pathlib, sys; ast.parse(pathlib.Path(sys.argv[1]).read_text(encoding='utf-8'))", file],
          { stdio: "pipe" }
        );
      } catch (err) {
        errors.push(`[${pkg.zipName}] Python syntax error in ${rel}: ${err.message}`);
      }
    }
  }

  if (skillFiles.length < pkg.minSkills) {
    errors.push(`[${pkg.zipName}] Expected >= ${pkg.minSkills} SKILL.md file(s), found ${skillFiles.length}`);
  }
  if (pkg.maxSkills && skillFiles.length > pkg.maxSkills) {
    errors.push(`[${pkg.zipName}] Expected <= ${pkg.maxSkills} SKILL.md file(s), found ${skillFiles.length}`);
  }

  validated.push({ pkg, files, skillFiles, pyFiles });
}

if (errors.length > 0) {
  console.error("Agensi skill validation FAILED:\n" + errors.map((e) => `  - ${e}`).join("\n"));
  process.exit(1);
}

// Run automated Python unit tests without writing .pyc caches
execFileSync("python3", ["-B", join(ROOT, "scripts", "test-agensi-skill.py")], { stdio: "inherit" });

mkdirSync(OUT_DIR, { recursive: true });
console.log("");

const wellKnownEntries = [];

for (const { pkg, files, skillFiles, pyFiles } of validated) {
  const outZip = join(OUT_DIR, pkg.zipName);
  if (existsSync(outZip)) rmSync(outZip);

  execFileSync(
    "zip",
    ["-rq", outZip, ".", "-x", "*__pycache__*", "*.pyc", "*.DS_Store", "*/.git/*"],
    {
      cwd: pkg.srcDir,
      stdio: "inherit",
    }
  );

  const zipSize = statSync(outZip).size;
  console.log(
    `✓ ${pkg.label}: ${skillFiles.length} skill(s), ${pyFiles.length} script(s) -> ${relative(ROOT, outZip)} (${(zipSize / 1024).toFixed(1)} KB, ${files.length} files)`
  );

  if (pkg.publishWellKnown) {
    const skillMdPath = skillFiles[0];
    const fm = parseFrontmatter(readFileSync(skillMdPath, "utf8"));
    const skillName = fm.name;
    const destRoot = join(WELL_KNOWN_SKILLS_DIR, skillName);
    if (existsSync(destRoot)) rmSync(destRoot, { recursive: true, force: true });
    mkdirSync(destRoot, { recursive: true });

    const relFiles = [];
    for (const file of files) {
      const rel = relative(pkg.srcDir, file).replace(/\\/g, "/");
      const destFile = join(destRoot, rel);
      mkdirSync(dirname(destFile), { recursive: true });
      copyFileSync(file, destFile);
      relFiles.push(rel);
    }
    relFiles.sort((a, b) => (a === "SKILL.md" ? -1 : b === "SKILL.md" ? 1 : a.localeCompare(b)));

    wellKnownEntries.push({
      name: skillName,
      description: fm.description,
      files: relFiles,
    });
  }
}

if (wellKnownEntries.length > 0) {
  mkdirSync(WELL_KNOWN_SKILLS_DIR, { recursive: true });
  const indexPath = join(WELL_KNOWN_SKILLS_DIR, "index.json");
  writeFileSync(indexPath, JSON.stringify({ skills: wellKnownEntries }, null, 2) + "\n", "utf8");
  console.log(`✓ Synced RFC 8615 well-known skills index -> ${relative(ROOT, indexPath)} (${wellKnownEntries.length} free skills)`);
}
