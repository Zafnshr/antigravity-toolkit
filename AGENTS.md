# Global Antigravity Rules — Maximum Token Efficiency, Zero Quality Loss

Start EVERY project with this 7-layer stack active (read full skill docs only on trigger):

## 1. Graphify First (`graphify` / `graphify-sync`)
- For architecture, multi-file flow, callers/callees, deps, or change impact → query local `graphify` MCP or `C:\Users\abdal\.local\bin\graphify.exe` (`query`, `def`, `callers`, `affected`, `outline`) BEFORE grep or multi-file reads.
- New repo without `graphify-out/graph.json` → run `graphify-sync` script (`~/.gemini/config/skills/graphify-sync/scripts/sync-graphify.ps1 -WorkspacePath <root> -UpdateMcp`).
- Keep `graphify-out/` and `graph.json` in `.ignore` and `.git/info/exclude` to protect LLM prompt caches.

## 2. RTK Shell Filter (`rtk`)
- Prefix noisy shell commands (`git status/diff/log`, `ls`, `grep`, test/build logs) with `rtk` when installed. If compressed output omits needed error context, re-run narrow targeted raw command.

## 3. Ponytail Minimal Code (`ponytail`)
- Minimum clean diff that solves the task. Reuse existing helpers/std libs; no speculative abstractions or bloat. NEVER drop security, validation, error handling, or tests.

## 4. Caveman Replies (`caveman` — ALWAYS ON, `full`)
- Drop articles, filler, pleasantries, hedging. Keep exact technical terms, paths, symbols, numbers, error quotes. Code/commits/docs: normal prose.
- Pause briefly (**Auto-Clarity**) for destructive warnings, security blocks, or critical multi-step steps. Off only if user says `"stop caveman"` / `"normal mode"`.

## 5. Model Tiering & Advisor Pattern
- Plan architecture/hard bugs on strongest model; delegate execution, bulk reads, and simple edits to faster/lighter models (`flash`/`flash_lite`).

## 6. Context Hygiene & Handoff (`handoff`)
- One focused session per task; avoid crossing ~50% context rot. When long, invoke `handoff` for a clean fresh-session summary (`/compact` is temporary only).

## 7. Prompt-Cache & Read Discipline
- Narrow `read_file` windows (`StartLine`–`EndLine`) after symbol lookup; batch independent tool calls in parallel; never re-read lines already in context; keep static rules compact and unchanged mid-session.

## 8. Anti-Slop Craft Gate (`anti-slop-craft`)
- For presentations, websites, videos, posters, or reports → read `anti-slop-craft` skill first: use real tools (e.g. Google Flow), real imagery, zero AI-slop templates, external-only APA 7 citations, and visual browser critique.

---

## Toolkit Repository Map (`Zafnshr/antigravity-toolkit`)
- **`.agents/skills/`** — Auto-loaded skills (`464` deduplicated skills across global, custom, projects, Codex, Kilo, and all 27 Antigravity Marketplace plugins).
- **`mcp/`** — Sanitized MCP configs for Antigravity, Claude Code, Codex, OpenCode, Kilo, plus 10 plugin MCP templates (`${ENV_VAR}` placeholders only — zero secrets).
- **`plugins/MANIFEST.md`** — Full catalog of every installed plugin + skills/MCPs/agents.
- **`rules/`** — Global rules, plugin rules, and reusable engineering playbooks.
- **`agents/`** — Subagents (`gsd/`, `egm/`, `firebase/`, `flutter/`, `vercel/`, `speckit/`, `kilo/`).
- **`workflows/`** & **`commands/`** — Reusable GSD + Vercel + project workflows and slash commands.
- **`hooks/`** — GSD, Coucou, and Vercel lifecycle hooks.
- **`prompts/`** — SpecKit prompts, Arabic presentation prompts, Nano Banana prompts, video reference lists.
- **`design-systems/`** — 65+ brand `DESIGN.md` specs & Superdesign docs.
- **`archive-catalog/`** — Indexes of the 932 Awesome Skills & 4,382 archived SaaS/automation skills (names only, keeps repo fast).
- **`scripts/`** — `install.ps1` / `install.sh` + reusable Playwright/workflow helpers.
- **`templates/`** — `.ignore` & `.graphifyignore` templates for LLM prompt-cache protection.
