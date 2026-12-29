---
name: dashboard-polish
description: Open before building, reviewing or restyling any screen, such as a dashboard, app page, landing page, component or chart, and before adding any animation. Use when the user says make this look better, cleaner, more polished or less AI-generated. Has the exact checks and motion values that make a screen look designed.
---

# Dashboard polish

version: 1.4 (2026-12-29). Inspired by a dashboard "unslop" walkthrough and the Transitions.dev motion skill.

Two passes: Unslop (look and structure), then Motion. Look at the current screen first (light and dark, desktop and ~390px phone), fix, look again and compare. Share before/after images only if asked.

If the app has a design kit, use its tokens and components, and keep one page order: header, KPI strip, the chart that answers the question, then the grid. Fix things in the kit when the problem is shared, not per app.

## Pass 1: Unslop checklist
Mark each item pass or fail. Fix every fail, worst first.

Color and theme
- No default AI look: purple or indigo gradients, neon glows, glow borders, dark-by-default.
- Neutral surfaces plus one restrained accent (a clean blue unless the app has its own). Accent only for the primary action, selected state and the key series. Good/bad/warn colors only where they mean something.
- Light theme looks designed, not inverted. Contrast: 4.5:1 text, 3:1 chart marks and control edges.
- Glass or blur only on layers that float over content. Panels behind numbers stay solid enough to read.

Layout and spacing
- One spacing scale (multiples of 4/8). Same card padding, gap and radius everywhere.
- Card edges line up across rows on one grid.
- Remove welcome banners, greetings and "here's your overview" text. The first thing on screen is the most important number or chart.
- Navigation high: top bar or left rail, reachable without scrolling. Title and period/filter controls share one header row.

Grouping
- Related tiles sit in one labeled section (for example Overview, Revenue, Customers). No orphan tiles.
- KPI strip: at most ~6, each with value, change vs prior period, and the period.
- Lists sorted by what matters (size, urgency, date), not insertion order.

Charts
- Each chart answers one question. The title states the answer or the question ("Spending down 12% vs Nov").
- Axis units, period, tooltip with exact values, and a reference (budget line, last period or target).
- Up to 4 series: label lines directly instead of a legend. Colors from the palette, consistent per category across the app.
- No 3D, no donut over 5 slices (use bars), no chart for a single number (use a stat tile).
- Every widget has empty, loading and error states.

Identity and detail
- Real logos for companies and products at one size; overlap-stack them when showing several. No logo to hand: write the name, never a letter in a box.
- Plain icons that say what the control does. No sparkles, stars or wands to mean "AI".
- Categories have a fixed icon and color everywhere.
- Numbers: tabular figures, right-aligned in tables, one currency format, no false precision.

Text
- Cut copy by half. Labels, not sentences. No decorative emoji. Plain words, no em dashes.

## Pass 2: Motion
Motion explains a change: where something came from, what changed, what is loading. If it explains nothing, don't animate.

Durations
- Micro (hover, press, toggle, focus): 100-150ms
- Small (tooltip, dropdown, popover, tab indicator): 150-200ms
- Medium (modal, drawer, card expand): 200-300ms in; exits 20-30% faster
- Large (page or full screen): 300-400ms. Nothing in normal UI over 500ms.
- Count-up or chart draw: 400-700ms on first load only, never on every refresh.

Easing
- Enter: ease-out `cubic-bezier(.16,1,.3,1)`
- Exit: ease-in `cubic-bezier(.4,0,1,1)`
- Move or resize on screen: `cubic-bezier(.65,0,.35,1)`
- Drag and direct manipulation: springs with no visible bounce in data UIs.
- Linear only for progress bars and spinners.

What to animate
- Only transform and opacity (filter sparingly). Never width, height, top or left; use scale or FLIP/layout animation.
- Enter: fade plus 4-8px translate or 0.96-0.98 scale. Popovers grow from their anchor (transform-origin).
- Lists: 20-40ms stagger, whole sequence under ~300ms.
- Data updates tween values in place; don't remount charts.
- A hover transition covers every property the hover changes, at one duration.
- Skeletons match the final layout so nothing jumps; gentle 1.2-1.5s shimmer.

Don't
- Scroll-triggered reveals or parallax on dashboards, bounces, infinite decorative loops, glow pulses.
- Block input during an animation. State changes use interruptible transitions that reverse from where they are, not keyframes.
- Hold content behind an intro animation.

Accessibility
- Under `prefers-reduced-motion: reduce`: drop translate and scale, keep opacity fades of 150ms or less, stop loops. The block below does this for transitions and jumps keyframe animations to their end. Give a stopped spinner a text label.
- Focus rings always visible.

Tokens (define once, in the design kit if there is one)
```css
:root{--dur-micro:120ms;--dur-sm:180ms;--dur-md:240ms;--dur-lg:340ms;
--ease-out:cubic-bezier(.16,1,.3,1);--ease-in:cubic-bezier(.4,0,1,1);--ease-move:cubic-bezier(.65,0,.35,1)}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation-duration:.01ms!important;animation-delay:0s!important;
animation-iteration-count:1!important;transition-property:opacity!important;transition-duration:150ms!important;transition-delay:0s!important}}
```

## Report
Outcome first, the checklist items fixed, then "Still open:".
