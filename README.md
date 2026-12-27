# arl-ontology-terminology (Agent Skill)

Consolidated AKIJ Resource (ARL) ontology and terminology reference for AI agents:
- HR Terminology Standardization Master
- Akij Terminology Assessment — Duplication & Gap
- 1,709 policy/SOP/role/process documents from the ARL Drive library (1,329 unique documents)
- 1,124 extracted ontology/terminology items, 45-conflict register, 87 SBU entities, 180 roles, 48 processes, 42 governance concepts

## Install with npx

```bash
npx arl-ontology-terminology            # OpenCode → ~/.config/opencode/skills/
npx arl-ontology-terminology --claude   # Claude Code → ~/.claude/skills/
npx arl-ontology-terminology --codex    # Codex → ~/.agents/skills/
npx arl-ontology-terminology --all
npx arl-ontology-terminology --dir /path/to/skills --force
```

From GitHub without publishing to npm:

```bash
npx --yes github:tanmoy-arl/arl-ontology-terminology
```

## Manual install

```bash
unzip arl-ontology-terminology-skill.zip -d ~/.config/opencode/skills/
```

## Use

Once installed, the agent loads the `arl-ontology-terminology` skill automatically for ARL term/ontology questions and drafting/review work. Or run the lookup CLI:

```bash
python3 scripts/lookup.py "Designation"
python3 scripts/lookup.py --conflicts "SBU count"
python3 scripts/lookup.py --stats
```

## Contents

- `SKILL.md` — workflow, ontology at a glance, resolution rules, response templates
- `references/` — ontology.md, quick-reference.md, conflicts.md, sources.md, examples.md
- `data/` — all CSV registers (HR glossary, Akij terms/findings, Drive registry, conflicts, SBUs, vocabulary)
- `scripts/lookup.py` — term/conflict lookup CLI
- `bin/install.js` — npx installer

## Publish your own copy

1. Change `name` in `package.json` if needed (e.g. `@your-org/arl-ontology-terminology`).
2. `npm login`
3. `npm publish` (public) or `npm publish --access restricted` (private scoped package).

Internal data note: contains ARL role names, SBU entities, process names and policy terminology — share internally/with approved recipients.
