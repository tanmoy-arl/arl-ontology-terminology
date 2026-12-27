#!/usr/bin/env node
/**
 * Installer for the arl-ontology-terminology agent skill.
 *
 * Usage:
 *   npx arl-ontology-terminology
 *   npx arl-ontology-terminology --claude
 *   npx arl-ontology-terminology --codex
 *   npx arl-ontology-terminology --opencode
 *   npx arl-ontology-terminology --dir /custom/skills/dir
 *   npx arl-ontology-terminology --force
 */
const fs = require('fs');
const os = require('os');
const path = require('path');

const SKILL_NAME = 'arl-ontology-terminology';
const SRC = path.resolve(__dirname, '..');
const args = process.argv.slice(2);

function flag(name) { return args.includes(name); }
function option(name) {
  const i = args.indexOf(name);
  if (i === -1) return null;
  return args[i + 1] || null;
}

if (flag('--help') || flag('-h')) {
  console.log(`Install the ARL Ontology & Terminology skill for AI agents.

Usage:
  npx ${SKILL_NAME} [options]

Options:
  --opencode        Install to ~/.config/opencode/skills/ (default)
  --claude          Install to ~/.claude/skills/
  --codex           Install to ~/.agents/skills/
  --all             Install to opencode, claude and codex locations
  --dir <path>      Install into a custom skills directory
  --force           Overwrite an existing installation
  -h, --help        Show this help

After installing, restart your agent/session and the skill is available.`);
  process.exit(0);
}

const home = os.homedir();
let bases = [];
if (option('--dir')) bases = [path.resolve(option('--dir'))];
else {
  if (flag('--all')) bases = [
    path.join(home, '.config', 'opencode', 'skills'),
    path.join(home, '.claude', 'skills'),
    path.join(home, '.agents', 'skills')
  ];
  else if (flag('--claude')) bases = [path.join(home, '.claude', 'skills')];
  else if (flag('--codex')) bases = [path.join(home, '.agents', 'skills')];
  else bases = [path.join(home, '.config', 'opencode', 'skills')];
}

const items = ['SKILL.md', 'references', 'data', 'scripts', 'package.json', 'README.md'];
let installed = 0;
for (const base of bases) {
  const dest = path.join(base, SKILL_NAME);
  fs.mkdirSync(base, { recursive: true });
  if (fs.existsSync(dest) && !flag('--force')) {
    console.error(`✗ ${dest} already exists. Re-run with --force to overwrite.`);
    process.exitCode = 1;
    continue;
  }
  if (fs.existsSync(dest) && flag('--force')) fs.rmSync(dest, { recursive: true, force: true });
  fs.mkdirSync(dest, { recursive: true });
  for (const item of items) {
    const s = path.join(SRC, item);
    if (!fs.existsSync(s)) continue;
    fs.cpSync(s, path.join(dest, item), { recursive: true });
  }
  console.log(`✓ Installed ${SKILL_NAME} → ${dest}`);
  installed++;
}
if (installed > 0) {
  console.log('\nDone. Restart your agent/session. Test with:');
  console.log(`  cd "${path.join(bases[0], SKILL_NAME)}" && python3 scripts/lookup.py "Designation"`);
}
