# El 3awatleya Design System

## Product Context
- Product: `El 3awatleya`
- Stack: Next.js App Router, React 19, Tailwind v4 tokens in [`src/app/globals.css`](C:/Users/abdal/OneDrive%20-%20Ain%20Shams%20National%20University/Desktop/New%20folder%20web%20-%20Copy/src/app/globals.css)
- Motion: Framer Motion
- State: Zustand
- UI style: dark cyber health-tech with glass panels, cyan/indigo glow accents, dense study tooling, premium but restrained motion

## Core Visual Rules
- Use the existing CSS variables and page-tone system. Do not invent a second palette.
- Primary dark surfaces: `--color-void`, `--color-obsidian`, `--color-navy`, `--color-navy-light`
- Accent: `--color-cyan-glow`
- Success: `--color-emerald-success`
- Error: `--color-crimson-error`
- Warning: `--color-amber-accent`
- UI/display font: Plus Jakarta Sans
- Reading font: Literata
- Shared radii: `--radius-control`, `--radius-card`, `--radius-modal`, `--radius-shell`
- Shared shell widths: `--page-max-content`, `--page-max-wide`, `--page-max-shell`

## Shell Conventions
- All main product pages live inside the shared `AppShell`
- Desktop uses topbar + More overflow navigation
- Mobile uses bottom nav + More drawer
- Major surfaces should use `PageFrame size="shell"` and `PageHeader`
- Cards should feel elevated and tactile, not flat

## Planner-Specific Direction
- Wizard should be sequential and narrative, not a raw admin form
- Desktop timeline can be dense and operational
- Mobile should bias to `Today` and touch-safe execution
- Use cyan for active state, emerald for completion, amber for overload, rose for failure/destructive messaging
