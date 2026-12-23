# Pages

## /[locale]/planner
Entry: `src/app/[locale]/planner/page.tsx`

Dependencies:
- `src/app/[locale]/planner/page.tsx`
  - `src/components/planner/planner-hub-client.tsx`
    - `src/components/layout/page-frame.tsx`
    - `src/components/layout/page-header.tsx`
    - `src/components/layout/page-tone.ts`
    - `src/components/ui/button.tsx`
    - `src/components/ui/card.tsx`
    - `src/components/planner/jarvis-wizard.tsx`
      - `src/components/planner/planner-input-editor.tsx`
        - `src/lib/planner/pdf-intake.ts`
          - `src/lib/parsing/pdf-extract.ts`
      - `src/stores/planner-store.ts`
    - `src/lib/client/api.ts`
    - `src/hooks/use-auth.ts`

## /[locale]/planner/[workspaceId]
Entry: `src/app/[locale]/planner/[workspaceId]/page.tsx`

Dependencies:
- `src/app/[locale]/planner/[workspaceId]/page.tsx`
  - `src/components/planner/planner-workspace-client.tsx`
    - `src/components/layout/page-frame.tsx`
    - `src/components/layout/page-header.tsx`
    - `src/components/layout/page-tone.ts`
    - `src/components/ui/button.tsx`
    - `src/components/ui/card.tsx`
    - `src/components/planner/planner-input-editor.tsx`
    - `src/components/planner/planner-timeline-board.tsx`
      - `src/lib/planner/availability.ts`
    - `src/components/planner/planner-today-cockpit.tsx`
    - `src/stores/planner-store.ts`
    - `src/lib/client/api.ts`
    - `src/hooks/use-auth.ts`
