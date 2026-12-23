# Antigravity Toolkit (`Zafnshr/antigravity-toolkit`)

Private, secret-scrubbed master resource repo containing **every deduplicated skill, Marketplace plugin skill, MCP config, rule, subagent, workflow, slash command, hook, prompt library, and brand `DESIGN.md` spec** collected across `C:`, `D:`, and `E:`.

## How to Use in ANY Antigravity Remote Project
1. Open **Antigravity App**, **Antigravity Mobile**, or `https://antigravity.google.com`.
2. Open your Remote project → **Project Settings → Resources → Add Resource → GitHub** → attach **`Zafnshr/antigravity-toolkit`** alongside your app repo.
3. Antigravity automatically discovers **`AGENTS.md`** and every skill inside **`.agents/skills/`** (zero setup!).
4. Copy any MCP snippet from `mcp/` and fill `${ENV_VAR}` placeholders using **Network secrets** or **Environment variables**.

## Contents
- **`.agents/skills/`** — **464** deduplicated skills (global, custom, Desktop/Downloads/D: projects, Codex, Kilo, all 27 installed Antigravity plugins). See [CATALOG.md](./CATALOG.md).
- **`AGENTS.md`** — Global 7-layer rules (`GEMINI.md`) + toolkit directory map.
- **`mcp/`** — Sanitized MCP configs (`antigravity`, `claude`, `codex`, `opencode`, `kilo`, `mcp_master`, 10 plugin MCP templates, guides & `mcp_local.py`).
- **`plugins/MANIFEST.md`** — Complete plugin inventory across Antigravity, Codex, Claude, Copilot & Obsidian.
- **`rules/`** — Global rules, plugin rules, and reusable playbooks.
- **`agents/`** — Subagents (`gsd/`, `egm/`, `firebase/`, `flutter/`, `vercel/`, `speckit/`, `kilo/`).
- **`workflows/`** & **`commands/`** — GSD, Vercel & project workflows + slash commands.
- **`hooks/`** — GSD, Coucou & Vercel hooks.
- **`prompts/`** — SpecKit prompts, Arabic presentation prompts, Nano Banana prompts, video reference lists.
- **`design-systems/`** — 65+ brand `DESIGN.md` specs & Superdesign docs.
- **`archive-catalog/`** — Name indexes of the 932 Awesome Skills & 4,382 archived SaaS skills.
- **`scripts/`** — `install.ps1`, `install.sh`, and reusable Playwright/workflow helpers.
- **`templates/`** — `.ignore` & `.graphifyignore` prompt-cache protection templates.

## One-Command Local Sync
```powershell
# Windows (global or into a project)
.\scripts\install.ps1
.\scripts\install.ps1 -TargetProject "C:\path\to\project"
```
```bash
# Linux / macOS / Cloud
bash scripts/install.sh
bash scripts/install.sh /path/to/project
```

> **Security:** All `.env`, `auth.json`, SQLite DBs, credentials, and API keys were stripped or replaced with `${ENV_VAR}` placeholders prior to commit.
