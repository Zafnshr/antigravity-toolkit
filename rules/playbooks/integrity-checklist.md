---
description: Release integrity checklist for competitive modes and ranking
---

## Competitive Integrity
- `gauntlet/start` response must not include `correct_index` or `explanation`.
- `arena/.../play` responses must return public question shape only (`id`, `stem`, `options`).
- Correctness/explanations are revealed only after answer submission.
- Room/challenge final score is server-computed from `answers[]`.

## Payload Validation
- `gauntletStartSchema` enforces valid `deck_allocations` and exact sum match.
- Room/challenge submit endpoints accept `answers[]` only for scoring inputs.
- Reject invalid question IDs/index ranges/time bounds.

## Rank Migration Safety
- Expand: `current_rank_text` added/backfilled/defaulted.
- Dual-write window: app writes both legacy `current_rank` and text rank.
- Contract migration runs only after verification window.

## Gates Before Deploy
- `npm run lint`
- `npm run typecheck`
- `npm run test:unit`
- `npm run test:e2e` (critical smoke + gauntlet flow)
