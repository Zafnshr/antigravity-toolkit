---
description: AI model selection strategy — Planner/Executor architecture for El 3awatleya development
---

## Model Tiers

### Planner Models (limited quota — max 5 responses per session)
Use for: architecture decisions, feature design, DB schema, UX flows, AI prompt design, study algorithms.

- **Claude Opus 4.6** — best reasoning + UI/UX design
- **Claude Sonnet 4.6** — strong coding + UX, slightly cheaper
- **Gemini 3.1 Pro** — massive context, strong reasoning

### Primary Executor (nearly free — use as main workhorse)
- **GPT-5.2 Codex** (x-high reasoning) — backend, APIs, debugging, refactoring, multi-file edits

### Free Executors (via OpenRouter API key — unlimited)
Ranked by coding strength:
1. **Qwen3 Coder 480B A35B** — strongest free coder, strong tool use, 262K context
2. **gpt-oss-120b** — decent general + coding, 131K context
3. **GLM 4.5 Air** — good reasoning, 131K context
4. **Llama 3.3 70B Instruct** — solid general coding, 128K context
5. **Nemotron Nano 12B VL** — fast, good for small tasks, 128K context

### Free Executors (via Kilo Code built-in)
- **Nemotron 3 Super** — strong open model from NVIDIA
- **MiniMax M2.5** — good reasoning + coding, very fast
- **Giga Potato Thinking** — basic reasoning fallback

## Task Routing Rules

| Task Type | Model Tier |
|---|---|
| Architecture / system design | Planner |
| Feature spec / UX flow | Planner |
| Database schema / migrations | Planner → Executor |
| API implementation | Primary Executor |
| Complex debugging | Primary Executor |
| React/Next.js components | Primary Executor |
| Repetitive boilerplate | Free Executor |
| Simple completions | Free Executor |
| Code formatting / cleanup | Free Executor |

## Workflow Pattern

```
1. PLAN with Claude/Gemini (save output as context)
2. EXECUTE with Codex 5.2 (paste planner output as context)
3. FALLBACK to Qwen3 Coder for overflow or parallel tasks
4. VERIFY with Codex 5.2 (review + test)
```

## Prompt Templates

### For Planner
```
You are the senior architect of El 3awatleya 2.0 (medical education platform).
Stack: Next.js 16 + React 19 + TypeScript + Tailwind 4 + Supabase.

Break down the implementation of: "<FEATURE>"

Output:
1. Architecture overview
2. Database schema (Supabase PostgreSQL + RLS)
3. API routes (src/lib/server/api/)
4. Frontend components (src/components/)
5. State management (Zustand stores)
6. Validation schemas (Zod)
7. Edge cases and error handling
```

### For Executor
```
Implement the following feature for El 3awatleya 2.0.
Stack: Next.js 16 App Router, React 19, TypeScript, Tailwind CSS 4, Supabase.
Conventions: Zod validation at API boundaries, apiFetch() for client calls, RLS on all tables.

Context from planner:
<PASTE PLANNER OUTPUT>

Output working TypeScript code only. Follow existing patterns in the codebase.
```
