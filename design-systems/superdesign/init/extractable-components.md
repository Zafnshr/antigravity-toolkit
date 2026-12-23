# Extractable Components

## AppShell
- Source: `src/components/layout/app-shell.tsx`
- Category: layout
- Description: root app shell with topbar, mobile nav, More drawer, and content frame
- Extractable props: `locale`, `pathname`, `children`
- Hardcoded: shell styling, nav grouping, mobile drawer behavior

## Topbar
- Source: `src/components/layout/topbar.tsx`
- Category: layout
- Description: desktop/global header with primary nav and More overflow
- Extractable props: `locale`, `pathname`, `navigationContext`, `dict`, `isRtl`
- Hardcoded: icon set, brand presentation, motion rules

## PageHeader
- Source: `src/components/layout/page-header.tsx`
- Category: basic
- Description: reusable header block with eyebrow, title, description, actions
- Extractable props: `eyebrow`, `title`, `description`, `actions`, `align`, `compact`

## PlannerTimelineBoard
- Source: `src/components/planner/planner-timeline-board.tsx`
- Category: basic
- Description: desktop-first planner board with day columns and drag/drop cards
- Extractable props: `workspace`, `entries`, `availabilityRules`, `onMoveEntry`, `onToggleLock`, `onUpdateStatus`, `onPostponeEntry`

## PlannerTodayCockpit
- Source: `src/components/planner/planner-today-cockpit.tsx`
- Category: basic
- Description: mobile execution cockpit for today's scheduled blocks
- Extractable props: `entries`, `tasks`, `modules`, `onUpdateStatus`, `onPostponeEntry`
