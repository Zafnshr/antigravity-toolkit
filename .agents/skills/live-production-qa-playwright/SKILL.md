---
name: live-production-qa-playwright
description: Run authenticated live production QA for deployed web apps using Playwright with real login credentials supplied via environment variables. Use when validating a real deployed site end-to-end after deployment, especially protected routes, mobile interaction flows, file uploads, PDF readers, persistence, and post-login layouts.
---

# Live Production QA with Playwright

Use this skill when you need to validate the real deployed application, not just localhost or mocked state.

## When to use
- After a production deployment
- When protected routes must be tested with a real account
- When mobile interactions need live backend confirmation
- When upload and persistence flows must be verified on the deployed build
- When you need repeatable post-deploy QA using env vars instead of hardcoded credentials

## Core rule
Never hardcode credentials in repo test files.
Always pass them through environment variables at execution time.

## Expected repo support
Prefer this workflow when the repo contains:
- `playwright.live.config.ts`
- `src/tests/e2e/live-production-auth.spec.ts`
- `src/tests/e2e/support/live-auth.ts`

If those files do not exist, scaffold them first.

## Required environment variables
- `LIVE_QA_USERNAME`
- `LIVE_QA_PASSWORD`

Optional:
- `LIVE_QA_BASE_URL`
- `LIVE_QA_PDF_PATH`

Default PDF for this repo:
- `TEST PDFS/Pharmacokinetics 2.pdf`

## Standard execution
PowerShell:

```powershell
$env:LIVE_QA_USERNAME='your-username'
$env:LIVE_QA_PASSWORD='your-password'
$env:LIVE_QA_BASE_URL='https://your-production-site.example'
$env:LIVE_QA_PDF_PATH=(Resolve-Path 'TEST PDFS/Pharmacokinetics 2.pdf')
npm run test:e2e:live
```

## QA sequence
Run in this order unless the user specifies otherwise:
1. Desktop protected routes
2. Mobile explain flow
3. PDF reader upload, explain, and reload persistence

## What to verify
### Desktop
- Protected routes render after real login
- No horizontal overflow on core pages
- Hero/layout balance holds on desktop widths

### Mobile explain
- Selection opens the floating pill
- Pill is not glued to bottom chrome
- Tap expands into the explanation dialog
- Explanation content resolves from the real backend

### PDF reader
- Visible upload button opens chooser
- PDF loads and text layer is active
- Explain flow resolves on real backend
- Reload restores the most recent PDF from IndexedDB
- Any deprecated label blocks are absent

## Output expectations
Return:
- pass/fail by route or flow
- notable visual or auth regressions
- whether backend auth/session worked end-to-end
- any production-only differences from local/dev behavior

## Safety
- Do not commit credentials
- Do not store credentials in repo files
- Do not convert live credentials into fixtures or mocks
- If live auth fails, report the failure clearly before testing downstream flows
