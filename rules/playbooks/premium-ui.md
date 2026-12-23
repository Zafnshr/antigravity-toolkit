---
description: Step-by-step workflow for building premium UI/UX features in El 3awatleya
---

## When to Use
Trigger this workflow when building new pages, components, or redesigning existing UI.

## Step 1: Generate Design System (if not already done)
```bash
python3 .agent/skills/ui-ux-pro-max/scripts/search.py "medical education gamification dark premium arena" --design-system -p "El 3awatleya 2.0" --persist
```
Read the output and apply the recommended: style, palette, typography, effects, anti-patterns.

## Step 2: Search for Existing Components
Before building custom UI, check shadcn registries:
```bash
npx shadcn@latest search -q "<component need>"
npx shadcn@latest search @magicui -q "<animation need>"
```

## Step 3: Build with Premium Patterns

### Glassmorphism Cards (Arena / Leaderboard)
```css
/* Base glass card */
background: rgba(255, 255, 255, 0.05);
backdrop-filter: blur(16px);
border: 1px solid rgba(255, 255, 255, 0.1);
border-radius: 16px;
```

### Micro-Animations (XP / Streaks / Rankings)
- Use Framer Motion `motion.div` with `whileHover`, `whileTap`
- Animated number counters for XP with `animate={{ }}` transitions
- Staggered list reveals with `staggerChildren: 0.05`
- Progress bars with spring physics: `type: "spring", stiffness: 100`

### Premium Color Strategy
- Never use raw Tailwind colors (`bg-blue-500`)
- Use design system tokens: `bg-primary`, `text-muted-foreground`
- Gradients: use HSL-based gradients for smooth blending
- Glow effects: `box-shadow: 0 0 20px rgba(var(--primary), 0.3)`

### Gamification UI Patterns
| Element | Implementation |
|---|---|
| XP progress bar | Animated width + spring transition + glow |
| Rank badges | SVG medals with gradient fills |
| Streak flame | CSS animation with scale pulse |
| Knowledge heatmap | Grid calendar (GitHub-style) with color intensity |
| Study momentum | Trend line chart with TanStack + Recharts |

## Step 4: Pre-Delivery Checklist
Run through the ui-ux-pro-max checklist:
- [ ] No emojis as icons (use Lucide React)
- [ ] All clickable elements have `cursor-pointer`
- [ ] Hover states provide visual feedback (150-300ms transitions)
- [ ] Dark mode contrast verified
- [ ] Responsive at 375px, 768px, 1024px, 1440px
- [ ] No horizontal scroll on mobile
- [ ] `prefers-reduced-motion` respected for animations
- [ ] Floating elements have proper spacing

## Step 5: External Premium Component Sources
When stock shadcn isn't enough, search these registries:
```bash
# Magic UI — premium animated components
npx shadcn@latest search @magicui -q "shimmer button"
npx shadcn@latest search @magicui -q "animated beam"

# Other community registries
npx shadcn@latest search @bundui -q "<query>"
```

## Arena-Specific UI
For competitive/gamification features:
- Leaderboard: sortable table with rank badges + animated position changes
- Timer: circular countdown with SVG arc + pulse warning at < 30s
- Score reveal: staggered number animation with confetti particles
- Match result: split-screen comparison with slide-in transitions
