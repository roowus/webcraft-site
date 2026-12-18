# DESIGN.md — webcraft landing (committed world)

## World: "Engine room at night"
A dark green world that feels like standing inside a machine that grows.
Block grid = the ground the page stands on. One hero moment = the voxel
diorama assembling itself. Persuade mode.

## Palette (tokens)
- --bg: #060a08 (page), --panel: #0a120d (raised), --line: #16241b (grid/ruled lines)
- --ink: #e9f2ea (text), --ink-2: #9db6a1 (secondary, green-tinted, never gray)
- --accent: #4cd464 (grass green, CTAs and live elements), --accent-2: #b8f04d (lime, one point per viewport max)
- Selection: accent at 30%. Focus ring: 2px accent. Caret: accent.

## Type
- Display: "Chakra Petch" 700, -0.01em, used at hero scale (clamp 3rem to 5.5rem) and section heads
- Body: "Space Grotesk" 400/500, measure 60-70ch
- All caps micro-labels (badge, button): Chakra Petch 600, 0.72rem, +0.08em tracking

## Layout system
- 12-col grid on an 80rem max width; the background block grid (24px fine / 120px major) IS the layout grid
- Hero: copy spans cols 1-6; voxel diorama spans cols 8-12; CTA row under copy
- How-it-works: three rows, full-width ruled, each row: marker square + copy on 6 cols
- Footer: single compact row, 12 cols, legal text left / trademark right
- Generous separation: 7-9rem between sections; more above headings than below

## The one motif
Voxel cubes (isometric, three tones from the palette) appear exactly once:
the hero diorama. Nowhere else. The badge, button and markers use a plain
filled square dot (not a cube).

## The one motion
The diorama's cubes rise and settle into place on load (staggered 60ms,
exponential ease-out, 600ms). Everything else is static. Reduced motion:
fully static.

## Components
- Button (CTA): solid --accent, dark text, 1px darker border, no radius > 4px,
  padding 0.9rem 1.6rem, caps label. Disabled: outline style, dimmed.
- Badge: same corner language, 1px --line border, square dot + caps label.
- Marker square: 0.8rem --accent square (or --line when inactive).
