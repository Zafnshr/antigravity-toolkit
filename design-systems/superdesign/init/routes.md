# Routes

## Core Product Routes
- `/[locale]/home` → `src/app/[locale]/home/page.tsx`
- `/[locale]/library` → `src/app/[locale]/library/page.tsx`
- `/[locale]/create` → `src/app/[locale]/create/page.tsx`
- `/[locale]/focus` → `src/app/[locale]/focus/page.tsx`
- `/[locale]/other-features/pdf-reader` → `src/app/[locale]/other-features/pdf-reader/page.tsx`

## Planner Routes
- `/[locale]/planner` → `src/app/[locale]/planner/page.tsx`
- `/[locale]/planner/[workspaceId]` → `src/app/[locale]/planner/[workspaceId]/page.tsx`

## API Entry
- `/api/[...path]` dispatches through `src/lib/server/api/dispatcher.ts`
- Planner API handler: `src/lib/server/api/planner.ts`
