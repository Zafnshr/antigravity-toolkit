---
description: Exact step-by-step playbook for building any feature in El 3awatleya using the AI pipeline
---

## Overview

This is your exact recipe for building ANY feature. Follow these steps in order.
Each step includes **which AI model to use**, **which skills to activate**, and **what to prompt**.
Example feature used throughout: **"Flashcards with spaced repetition"**

**Expected passes per feature:**
1. **First pass** (Steps 1-7) → working feature (~80%)
2. **Hardening pass** (Step 8) → edge cases + error handling (~95%)
3. **QA pass** (Step 9) → manual testing + mobile verification (~99%)

---

## Step 0: Decide Which Tool to Use

| What you're doing | Tool | AI Model |
|---|---|---|
| Planning architecture / schema / UX flow | **Antigravity** | Gemini 3.1 Pro or Claude Opus 4.6 |
| Writing code (components, APIs, logic) | **Antigravity** or **Codex CLI** | Gemini 3.1 Pro / GPT-5.4 |
| Repetitive scaffolding / boilerplate | **OpenCode** | Qwen 3.6 Plus (free via OpenRouter) |
| Quick bug fixes / small edits | **Codex CLI** | GPT-5.4 |
| UI design prototyping | **Stitch MCP** | Built-in (no model needed) |
| Database changes | **Supabase MCP** | Built-in (no model needed) |

---

## Step 1: Plan the Feature

**🤖 Model:** Gemini 3.1 Pro or Claude Opus 4.6 (Planner tier)
**🛠 Skills to activate (Codex CLI):** `concise-planning`, `plan-writing`, `architecture`
**🛠 Skills to activate (Antigravity):** `ui-ux-pro-max`, `superdesign`

### What to write in the prompt:

```
/project-overview

I need to build: [FEATURE NAME]

Break it down into:
1. Database tables + RLS policies (Supabase)
2. API routes (src/lib/server/api/)
3. Zod validation schemas (src/lib/validation/)
4. Frontend components (src/components/)
5. Zustand store changes (src/stores/)
6. Edge cases and error handling
7. Performance considerations (pagination, caching, indexes)

Follow the project conventions in /project-overview.
For medical content, follow /ai-content-safety.
For UI/UX, follow /premium-ui.
```

### Example for Flashcards:

```
/project-overview

I need to build: Flashcard Review with Spaced Repetition (SRS)

Requirements:
- Cards show front (question) → tap to reveal back (answer)
- User rates difficulty: Again / Hard / Good / Easy
- SRS algorithm schedules next review based on rating
- Cards come from existing decks in the library
- Track review history for analytics

Break it down into:
1. Database tables + RLS policies
2. API routes
3. Zod schemas
4. Frontend components
5. Store changes
6. Edge cases (what if user has 10,000 cards? what if network drops mid-review?)
7. Performance (pagination, indexes, caching strategy)
```

**Save the planner output** — you'll paste it into executor prompts.

---

## Step 2: Design the Database (Supabase MCP)

**🤖 Model:** Any (MCP handles execution)
**🛠 Codex Skills:** `postgres-best-practices`, `postgresql-optimization`, `database-design`, `nextjs-supabase-auth`
**🔧 MCPs:** Supabase MCP

### What to tell the AI:

```
Using the Supabase MCP, create a migration for:
- Table: srs_reviews (user_id, card_id, ease_factor, interval_days, next_review_at, review_count)
- RLS: Users can only see/modify their own reviews
- Index on (user_id, next_review_at) for efficient queries
- Add pagination support (cursor-based on next_review_at)

Follow /project-overview data rules.

Use postgres-best-practices skill for index and query optimization.
```

### MCPs/tools involved:
- **Supabase MCP** → `apply_migration` creates the migration
- **Supabase MCP** → `list_tables` to verify
- **Supabase MCP** → `get_advisors` (security) to check RLS

---

## Step 3: Design the UI (Stitch MCP or Skills)

**🤖 Model:** Gemini 3.1 Pro or Claude Sonnet 4.6 (design-heavy)
**🛠 Codex Skills:** `stitch-ui-design`, `frontend-ui-dark-ts`, `ui-ux-pro-max`, `frontend-design`, `scroll-experience`
**🛠 Antigravity Skills:** `shadcn`, `superdesign`, `ui-ux-pro-max`
**🔧 MCPs:** Stitch MCP

### Option A: Use Stitch MCP (quick prototyping)

```
Using the Stitch MCP:
1. Create a project called "Flashcard Review"
2. Generate a screen showing a flashcard with flip animation, difficulty rating buttons (Again/Hard/Good/Easy), and a progress bar showing cards remaining
3. Use dark theme, glassmorphism card, premium feel

Follow /premium-ui patterns.
Use stitch-ui-design skill for prompting guidance.
```

### Option B: Use ui-ux-pro-max Skill (design system)

```
/premium-ui

Before building the flashcard review UI, run the ui-ux-pro-max design system:

python3 .agent/skills/ui-ux-pro-max/scripts/search.py "medical education flashcard dark gamification" --design-system -p "El 3awatleya 2.0"

Then search for relevant shadcn components:
npx shadcn@latest search -q "card"
npx shadcn@latest search @magicui -q "flip"
```

---

## Step 4: Build the API (Executor model)

**🤖 Model:** GPT-5.4 (Codex CLI) or Qwen 3.6 Plus (OpenCode, free)
**🛠 Codex Skills:** `nextjs-app-router-patterns`, `nextjs-best-practices`, `api-design-principles`, `api-patterns`, `typescript-pro`, `error-handling-patterns`, `cc-skill-backend-patterns`
**🛠 Antigravity Skills:** `shadcn` (for any API-connected components)

### What to write:

```
/project-overview
/ai-content-safety

Context from planner:
<PASTE THE PLANNER OUTPUT FROM STEP 1>

Now implement the API route at src/lib/server/api/srs.ts:

1. GET /api/srs/due - fetch cards due for review (where next_review_at <= now)
2. POST /api/srs/review - submit a review rating and update SRS schedule

Use:
- Zod schemas from src/lib/validation/api.ts
- apiFetch pattern from existing endpoints
- Supabase client with RLS
- SM-2 algorithm for SRS scheduling

Activate skills: nextjs-app-router-patterns, typescript-pro, error-handling-patterns

Production requirements:
- Handle all error states (network failure, empty data, invalid input)
- Add pagination if data could exceed 50 items
- Include rate limiting considerations
- Write at least 3 unit tests for the core logic
```

---

## Step 5: Build the Frontend (Executor model)

**🤖 Model:** Qwen 3.6 Plus (absolute best choice since it's specifically optimized for front-end programming and UI vibe coding), GPT-5.4, or Gemini 3.1 Pro
**🛠 Codex Skills:** `react-best-practices`, `react-patterns`, `react-state-management`, `zustand-store-ts`, `tailwind-patterns`, `frontend-ui-dark-ts`, `typescript-pro`, `web-performance-optimization`, `accessibility-compliance-accessibility-audit`
**🛠 Antigravity Skills:** `shadcn`, `ui-ux-pro-max`

### What to write:

```
/project-overview
/premium-ui

Context from planner:
<PASTE PLANNER OUTPUT>

Build the flashcard review component at src/components/study/flashcard-review.tsx:

1. Card with flip animation (Framer Motion)
2. Front shows question, back shows answer + explanation
3. Difficulty buttons: Again / Hard / Good / Easy
4. Progress bar showing cards reviewed / total due
5. Use glassmorphism card style from /premium-ui
6. Mobile responsive (375px minimum)

Activate skills: react-best-practices, zustand-store-ts, tailwind-patterns, frontend-ui-dark-ts

Production requirements:
- Loading skeleton while data fetches
- Empty state component when no cards are due
- Error state with retry button for network failures
- Offline handling (queue reviews and sync when back online)
- prefers-reduced-motion support for animations

Use existing patterns from src/components/study/ directory.
Use Lucide React for icons.
Use Zustand store for state.
```

---

## Step 6: Connect Everything (Executor model)

**🤖 Model:** GPT-5.4 or Qwen 3.6 Plus (free)
**🛠 Codex Skills:** `nextjs-app-router-patterns`, `react-state-management`, `i18n-localization`

### What to write:

```
/project-overview

Wire up the flashcard review feature:

1. Add the page route at src/app/[locale]/study/review/page.tsx
2. Connect the component to the API via apiFetch()
3. Add to the study store (src/stores/study-store.ts)
4. Add navigation link from the Library page

Follow routing patterns from existing pages.
Activate skills: nextjs-app-router-patterns, i18n-localization
```

---

## Step 7: Verify (Run tests)

**🤖 Model:** Any executor model
**🛠 Codex Skills:** `e2e-testing`, `playwright-skill`, `javascript-testing-patterns`, `clean-code`, `code-review-excellence`, `lint-and-validate`
**🛠 Antigravity Skills:** Built-in terminal + browser tools
**🔧 MCPs:** Supabase MCP (security advisors)

### What to tell the AI:

```
/integrity-checklist

Verify the flashcard review feature:
1. Run typecheck: npm run typecheck
2. Run lint: npm run lint
3. Run unit tests: npm run test:unit
4. Check Supabase security advisors for RLS issues
5. Test the page in browser at localhost:3000/en/study/review

Activate skills: e2e-testing, playwright-skill, lint-and-validate
```

---

## Step 8: Hardening Pass (CRITICAL — do not skip)

**🤖 Model:** Claude Sonnet 4.6 or Gemini 3.1 Pro (Planner tier — needs reasoning)
**🛠 Codex Skills:** `error-handling-patterns`, `web-performance-optimization`, `security-best-practices`, `production-code-audit`, `clean-code`

After the feature works, run this second pass to catch what AI misses:

### What to write:

```
/project-overview

Review the [FEATURE NAME] feature I just built and harden it for production:

Activate skills: error-handling-patterns, production-code-audit, security-best-practices

1. EDGE CASES: What happens when:
   - User has 0 items? (empty state)
   - User has 10,000+ items? (pagination/virtualization)
   - Network drops mid-action? (retry/queue)
   - User double-clicks a button? (debounce)
   - User navigates away mid-process? (cleanup)
   - Two tabs open at once? (race conditions)
   - Invalid/corrupted data from API? (graceful degradation)

2. ERROR HANDLING: For every API call, verify:
   - Loading state exists (skeleton or spinner)
   - Error state exists (message + retry button)
   - Empty state exists (helpful message + CTA)
   - Timeout handling (don't hang forever)

3. PERFORMANCE:
   - Queries use proper indexes
   - Lists are paginated (max 50 items per page)
   - TanStack Query caching is configured
   - No unnecessary re-renders (check React DevTools)
   - Images are lazy loaded if applicable

4. SECURITY:
   - RLS policies cover all CRUD operations
   - No sensitive data exposed in client bundles
   - Server validates everything (never trust client)

Fix all issues found.
```

---

## Step 9: QA Pass (Automated with Computer Use)

**🤖 Model:** GPT-5.4 (Built-in Computer Use)
**🛠 Codex Skills:** `live-production-qa-playwright`, `webapp-testing`, `screen-reader-testing`

You no longer need to do this entirely manually! GPT-5.4 features built-in Computer Use. Instruct the Antigravity agent to spawn a GPT-5.4 Computer Use subagent to open the browser, navigate to your `localhost:3000` app, click the UI, and visually validate that your Framer Motion animations and `.glass-panel` effects rendered correctly.

### Checklist:

- [ ] **Mobile test** — open on real phone or Chrome DevTools at 375px width
  - Does everything fit? No horizontal scroll?
  - Are tap targets large enough (min 44x44px)?
  - Do animations feel smooth?
- [ ] **Dark mode test** — toggle dark/light mode
  - Is all text readable?
  - Are borders visible?
  - Do glass effects work in both modes?
- [ ] **Happy path** — complete the entire user flow start to finish
- [ ] **Error path** — disconnect WiFi, does it handle gracefully?
- [ ] **Speed test** — does the page load in under 2 seconds?
- [ ] **Cross-browser** — test in Chrome + Safari (or Firefox)

---

## Production-Readiness Boilerplate

Add these lines to **every executor prompt** (Steps 4, 5, 6) to get more complete code:

```
Additional production requirements:
- Handle all error states (network failure, empty data, invalid input)
- Add loading skeletons and empty state components
- Include pagination if data could exceed 50 items
- Write at least 3 unit tests for the core logic
- Add proper TypeScript types (no `any`)
- Use existing error/loading/empty patterns from the codebase
```

---

## Quick Reference: Model Selection Per Step

| Step | Task | Model | Why |
|---|---|---|---|
| 1. Plan | Architecture, schema, UX | **Gemini 3.1 Pro** or **Claude Opus 4.6** | Strong reasoning, big context |
| 2. Database | Migrations, RLS, indexes | **Any** (Supabase MCP handles it) | MCP tool execution |
| 3. Design | UI prototyping | **Gemini 3.1 Pro** or **Claude Sonnet 4.6** | Visual/design reasoning |
| 4. API | Server routes, logic | **GPT-5.4** or **Qwen 3.6 Plus** (free) | Fast code generation |
| 5. Frontend | React components | **Qwen 3.6 Plus** or **GPT-5.4** | UI vibe coding optimized |
| 6. Connect | Routing, wiring | **GPT-5.4** or **Qwen 3.6 Plus** (free) | Simple scaffolding |
| 7. Verify | Tests, lint, typecheck | **Any executor** | Running commands |
| 8. Harden | Edge cases, security | **Claude Sonnet 4.6** or **Gemini 3.1 Pro** | Needs deep reasoning |
| 9. QA | UI verification | **GPT-5.4** (Computer Use) | Automates browser validation |

---

## Quick Reference: Codex Skills Per Step

| Step | Primary Skills | Supporting Skills |
|---|---|---|
| **1. Plan** | `concise-planning`, `plan-writing`, `architecture` | `software-architecture`, `brainstorming`, `senior-architect`, `design-orchestration`, `multi-agent-brainstorming` |
| **2. Database** | `postgres-best-practices`, `postgresql-optimization`, `database-design` | `nextjs-supabase-auth`, `supabase-automation`, `postgresql`, `auth-implementation-patterns` |
| **3. Design** | `stitch-ui-design`, `frontend-ui-dark-ts`, `ui-ux-pro-max` | `frontend-design`, `scroll-experience`, `tailwind-design-system`, `ui-ux-designer`, `theme-factory`, `core-components`, `design-md`, `radix-ui-design-system` |
| **4. API** | `nextjs-app-router-patterns`, `nextjs-best-practices`, `typescript-pro` | `api-design-principles`, `api-patterns`, `error-handling-patterns`, `cc-skill-backend-patterns`, `api-security-best-practices`, `nodejs-best-practices`, `senior-fullstack` |
| **5. Frontend** | `react-best-practices`, `react-patterns`, `zustand-store-ts` | `react-state-management`, `react-ui-patterns`, `tailwind-patterns`, `frontend-ui-dark-ts`, `frontend-developer`, `react-nextjs-development`, `cc-skill-frontend-patterns`, `cc-skill-coding-standards`, `javascript-pro`, `typescript-expert`, `modern-javascript-patterns` |
| **6. Connect** | `nextjs-app-router-patterns`, `i18n-localization` | `react-state-management`, `web-performance-optimization`, `react-nextjs-development` |
| **7. Verify** | `e2e-testing`, `playwright-skill`, `javascript-testing-patterns` | `lint-and-validate`, `clean-code`, `webapp-testing`, `test-fixing`, `verification-before-completion`, `debugging-strategies` |
| **8. Harden** | `error-handling-patterns`, `production-code-audit`, `security-best-practices` | `web-performance-optimization`, `code-review-excellence`, `frontend-security-coder`, `cc-skill-security-review`, `api-security-best-practices`, `vulnerability-scanner`, `clean-code` |
| **9. QA** | `webapp-testing`, `screen-reader-testing`, `accessibility-compliance-accessibility-audit` | `wcag-audit-patterns`, `ui-visual-validator`, `web-design-guidelines`, `performance-profiling` |

---

## Quick Reference: Slash Commands

| Command | When to use |
|---|---|
| `/project-overview` | Start of ANY prompt — gives AI project context |
| `/model-strategy` | Deciding which model to use |
| `/premium-ui` | Building any UI component |
| `/ai-content-safety` | Generating medical questions/content |
| `/ai-routing` | Configuring AI provider fallbacks |
| `/integrity-checklist` | Before deploying or merging |
| `/dev-playbook` | This file — the complete building recipe |

## Quick Reference: MCPs

| MCP | Built-in Tool | When to use |
|---|---|---|
| **Supabase** | `apply_migration`, `execute_sql`, `list_tables`, `get_advisors` | Database changes |
| **Stitch** | `generate_screen_from_text`, `edit_screens` | UI prototyping |
| **Sequential Thinking** | `sequentialthinking` | Complex problem breakdown |
| **Playwright** (Codex) | Browser automation | E2E testing |
| **shadcn** (Codex) | Component management | Adding UI components |

## Quick Reference: Antigravity Skills

| Skill | Where | When to use |
|---|---|---|
| **shadcn** | `.agents/skills/shadcn/` | Adding UI components |
| **superdesign** | `.agents/skills/superdesign/` | Design drafts and iterations |
| **ui-ux-pro-max** | `.agent/skills/ui-ux-pro-max/` | Design system generation |

## Quick Reference: GSD (Codex CLI only)

| Skill | When to use |
|---|---|
| `gsd-new-project` | Start new project milestone |
| `gsd-plan-phase` | Plan implementation phases |
| `gsd-execute-phase` | Execute planned phase |
| `gsd-debug` | Structured debugging |
| `gsd-verify-work` | Verify completed work |
| `gsd-map-codebase` | Analyze codebase structure |

---

## The Golden Rule

> **Never open a blank prompt.** Always start with `/project-overview` and reference the relevant workflow (`/premium-ui`, `/ai-content-safety`, etc.). This alone reduces hallucinations by ~40% because the AI has full project context.

## The 3-Pass Rule

> **No feature ships after one pass.** Every feature goes through 3 passes:
> 1. **Build** (Steps 1-7) — get it working
> 2. **Harden** (Step 8) — edge cases, errors, performance, security
> 3. **QA** (Step 9) — manual human testing on mobile + dark mode + error paths
