---
description: Comprehensive project context for AI model prompts — paste into any model for instant project understanding
---

## Purpose
Copy the context block below into any AI model prompt (Codex, Qwen, Claude, etc.) to give it immediate understanding of El 3awatleya 2.0.

## Context Block (paste into prompts)

```
PROJECT: El 3awatleya 2.0 (العواطلية) — Premium Medical Education Platform
IDENTITY: Gamified "Arena" for medical studying via active recall + spaced repetition.

STACK:
- Frontend: Next.js 16 (App Router), React 19, TypeScript, Tailwind CSS 4
- State: Zustand stores (src/stores/*.ts)
- Backend: Supabase (PostgreSQL + RLS + Auth + Storage + Realtime)
- AI: Groq primary, OpenRouter fallback (Qwen 3.6 Plus), Gemini BYOK, Antigravity + GPT-5.4 for agentic UI testing.
- Styling: Dark mode, glassmorphism, Framer Motion animations
- Testing: Vitest (unit), Playwright (e2e)
- Deployment: Vercel

DIRECTORY LAYOUT:
- src/app/[locale]/**/page.tsx    — i18n-aware page routes
- src/lib/server/api/*.ts         — API handlers via dispatcher.ts
- src/lib/domain/*.ts             — Pure business logic (XP, Ranks, Scoring)
- src/lib/validation/api.ts       — Zod schemas for API boundaries
- src/stores/*.ts                 — Zustand state management
- src/components/ui/              — Shared UI components
- src/components/study/           — Study feature components
- src/components/planner/         — AI Planner components
- src/components/games/           — Arena/Gauntlet components
- supabase/migrations/            — Database migrations

CONVENTIONS:
- Parse ALL API input with Zod schemas from src/lib/validation/api.ts
- Client requests use apiFetch() from @/lib/client/api
- Never expose answer keys before submission in gauntlet/arena
- Server-authoritative scoring (never trust client scores)
- All schema changes require Supabase migration files
- Preserve RLS compatibility when modifying tables
- Use Lucide React for icons (lucide-react package)
- Use cn() from tailwind-merge for conditional classes
- When utilizing Qwen 3.6 or GPT-5.4, provide the entire database schema and all Zod validators upfront due to their 1M+ context limits.

FEATURES:
- Creation Hub: Flash Quiz, Better Questions, Didactic Synthesis from PDFs/images/text
- Study: Focus Mode, Gauntlet (timed exams), SRS, Library
- Gamification: XP, Streaks, Rankings (Medical Student → Senior Professor), Arena, Leaderboards
- AI: Planner (study path wizard), Tutor, Image Intelligence
- Tools: Map (OpenStreetMap), Pomodoro Timer, Bookmark/Flag system
```

## When to Update This File
Update this context block when:
- New major features are added
- Directory structure changes
- Stack dependencies change
- Conventions are updated
