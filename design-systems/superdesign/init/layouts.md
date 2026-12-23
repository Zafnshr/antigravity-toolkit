# Layouts

## [AppShell](C:/Users/abdal/OneDrive%20-%20Ain%20Shams%20National%20University/Desktop/New%20folder%20web%20-%20Copy/src/components/layout/app-shell.tsx)
- Renders the topbar, mobile nav, More drawer, onboarding guard, and main shell frame.
- This is the main layout contract for all logged-in pages.

## [Topbar](C:/Users/abdal/OneDrive%20-%20Ain%20Shams%20National%20University/Desktop/New%20folder%20web%20-%20Copy/src/components/layout/topbar.tsx)
- Desktop/global nav with primary links, `More` overflow, create CTA, and profile.
- Planner now lives inside this overflow.

## [Locale layout](C:/Users/abdal/OneDrive%20-%20Ain%20Shams%20National%20University/Desktop/New%20folder%20web%20-%20Copy/src/app/[locale]/layout.tsx)
- Wires `AppProviders` + `AppShell` around all locale routes.
