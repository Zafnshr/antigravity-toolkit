---
description: El 3awatleya 2.0 architecture and implementation conventions
---

## Stack
- Next.js 16 App Router + React 19 + TypeScript + Tailwind CSS 4
- Supabase (Postgres + RLS + Auth + Storage)
- AI providers: Groq primary, OpenRouter fallback, Gemini legacy/BYOK

## Core Paths
- Pages: `src/app/[locale]/**/page.tsx`
- API handlers: `src/lib/server/api/*.ts` via `dispatcher.ts`
- Validation: `src/lib/validation/api.ts`
- Domain logic: `src/lib/domain/*.ts`
- Stores: `src/stores/*.ts`

## Runtime Rules
- Always parse API input with Zod schemas from `src/lib/validation/api.ts`.
- Client API requests must use `apiFetch()` from `@/lib/client/api`.
- Never expose answer keys before submission in gauntlet/arena play endpoints.
- Prefer server-authoritative scoring and ignore client aggregate scores.

## Data Rules
- Any schema change must include a Supabase migration under `supabase/migrations/`.
- Preserve RLS compatibility when adding columns/tables.
- Rank model is in migration window: dual-write legacy enum + text rank until contract migration.
