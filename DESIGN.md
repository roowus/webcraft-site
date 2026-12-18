# DESIGN.md — webcraft landing (committed world)

## World: "Engine room at night"
A dark green world that feels like standing inside a machine that grows.
The machine stands on its own patch of lit floor grating. One hero moment
= a voxel chunk of terrain assembling itself onto that floor. Persuade mode.

## Palette (tokens)
- --bg: #060a08 (page), --panel: #0a120d (raised), --line: #16241b (grid/ruled lines)
- --ink: #e9f2ea (text), --ink-2: #9db6a1 (secondary, green-tinted, never gray)
- --accent: #4cd464 (grass green, CTAs and live elements), --accent-2: #b8f04d (lime, one point per viewport max)
- Cube tones (diorama only, same families): grass tops #57d96b/#4cc95f with
  dark green sides; leaf green #38a04f family; water blue-green #45b89c family;
  earth browns #7d6647/#745e42 (dirt) and #9c7f4e (wood); the lime glow block
  is the one --accent-2 point.
- Selection: accent at 30%. Focus ring: 2px accent. Caret: accent.

## Type
- Display: "Chakra Petch" 700, -0.01em, used at hero scale (clamp 3rem to 5.5rem) and section heads
- Body: "Space Grotesk" 400/500, measure 60-70ch
- All caps micro-labels (badge, button): Chakra Petch 600, 0.72rem, +0.08em tracking

## Layout system
- 12-col grid on an 80rem max width. There is no page-wide background grid;
  structure comes from the ruled section borders and the ground under the hero
- Hero: copy spans cols 1-6; voxel diorama (with its ground patch) spans
  cols 8-12; CTA row under copy: solid accent "Sign in" (real link to
  webcraft.roow.us/play/) plus the honest note about the pending Minecraft
  API approval
- Facts row: four short claims on a ruled top border (Lunar's stat-card rhythm,
  CurseForge's stat strip, without the hype): In your browser / Your hardware /
  Open source / No game files
- How-it-works: three rows, full-width ruled, each row: marker square + copy on 6 cols
- Closing band before the footer (Lunar's pre-footer CTA): "Play it in your
  browser." plus the sign-in button again, once, quietly
- Footer: single compact row, 12 cols, legal text left / trademark right
- Generous separation: 7-9rem between sections; more above headings than below

## The ground (background as part of the world)
The floor lives inside the diorama SVG, so grid and art share one coordinate
system and can never drift apart:
- An isometric grid in the same 26/13 module as the cubes, drawn at the
  cubes' base plane: every cube's bottom face is exactly one grid cell.
  Fine lines every cell, slightly brighter major lines every 4th cell.
- The grid fades with depth: invisible at the horizon, full strength at the
  platform's near edge, dissolving again before the SVG's bottom edge and
  before the left/right frame edges (gradient masks).
- A horizon glow: a soft band of accent green where the floor meets the dark,
  behind the diorama, masked at the same edges. Quiet: peak ~7% opacity.
- A soft contact shadow darkens the grid directly under the platform so the
  machine reads as standing on the floor, not floating over it.
- Page level: a faint green ambient glow behind the hero art and a vignette
  (radial, darkening toward the edges) pulling focus to the hero. Both are
  body background layers, so text always sits above them and keeps full contrast.

## The one motif
Voxel cubes (isometric) appear exactly once: the hero diorama, now a chunk
of terrain that says what the product is (a world of plain blocks rendered
in the browser). A 4x4 chunk on the floor grid: dirt base layer with grass
on top (a couple of worn dirt tiles), a sunken pond of water blue-green,
a tree of wood cubes with a leaf canopy, and one lime glow block. Original
flat tones from the palette families only; no Mojang assets or textures.
The floor grid lines are generated from the cube-base lattice (generator:
tools/gen_diorama.py) so cube bottoms sit exactly on grid cells. The badge,
button and markers use a plain filled square dot (not a cube).

## The one motion
The diorama's cubes rise and settle into place on load as a bottom-up wave:
front rows first, back rows after, higher pieces above their own tile, the
lime glow block last. Staggered ~70ms per cube, 500ms each, exponential
ease-out; every cube is fully opaque within the first 40% of its move so
nothing ghosts. The ground, horizon and shadow are static from the first
frame: the floor is already there, the terrain grows onto it. Reduced
motion: fully static.

Craft rules the diorama must keep: all SVG coordinates are integers, and
every face carries a stroke in its own fill (0.5px overlap in every
direction) so fractional transform offsets during the animation can never
open seams between faces. Document order stays a valid painter's order
(back to front), so any mid-flight overlap is occluded correctly.

## Components
- Button (CTA): solid --accent, dark text (--accent-ink), 1px darker border
  (#2f9c4a), no radius > 4px, padding 1rem 1.7rem, caps label. It is a real
  link to the live sign-in; hover brightens the fill. Disabled (kept for
  future use): outline style, dimmed.
- Badge: same corner language, 1px --line border, square dot + caps label.
  Reads "playable in testing".
- Marker square: 0.8rem --accent square (or --line when inactive).
