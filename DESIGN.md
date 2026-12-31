# DESIGN.md: webcraft landing (committed world, revision seven)

## Revision seven: the lunar/modrinth revamp
The owner asked for the page to look like lunarclient.com or modrinth.com
and to stop looking like a cheap scam. The structure was rebuilt in that
spirit while keeping the committed DNA. What was taken from each
reference: from lunar, the dark cinematic hero (pill eyebrow, huge
headline, one sentence lede, primary plus quiet secondary CTA), the
value strip under the hero (our honest counters sit there now), and the
utility footer with de-emphasized legal lines. From modrinth, the real
product screenshot as the hero image, feature cards with icons and a
bold title plus one-line description, restrained single primary button
per section, and the multi-column footer with a brand column. The hero
image is now a REAL gameplay frame captured from this client in
unmodified Chromium (assets/hero-inworld.png), still inside our rounded
browser chrome, so the "world in a tab" story is told by the product
itself. Sections: sticky nav (wordmark, two anchors, Play), hero with
the screenshot, honest fact strip, four feature cards (multiplayer with
"Joins Hypixel", hosting with the join code box folded into the card,
real Microsoft sign-in, WebGPU with a WebGL2 fallback), the three step
how strip (numbered), the status panel, and a four-column footer with
the Horizon license line. The palette, the two faces, the radius tokens
and the play-triangle CTA signature are unchanged from revision six.

## Revision six (superseded structure, tokens still current)

## World: "World in a tab"
The page shows the product instead of describing it. The central image is a
browser tab with a voxel world already rendering inside it: the product is
the picture. The frame reads as a real webpage (tab strip with the page
title, URL pill, a cursor that glides in and clicks the lime block while
the chunk assembles), so the art tells the "running in a browser" story by
itself. UI chrome is rounded; the voxel world is square. That contrast is
the point: rounded containers mean interface, square cubes and straight
grid lines mean the world. Green-on-dark palette carries over from the
committed DNA. Persuade mode.

## The page, four sections plus footer
1. Header: wordmark, status badge, one quiet Play link.
2. Hero: the tagline at full display scale, one honest lede, the play
   CTA (with the honest small print: it opens /play/, where sign-in
   happens, and approval is pending), then the honest fact row folded in
   from the old counter strip (0 installs, 1 browser tab, 0 game files,
   1 Microsoft account, number plus caps label inline on a ruled top
   border), and below that the product itself: a browser window whose
   viewport holds the voxel terrain chunk, bottom-anchored and wide.
3. How it works: the page's ONE explanation section (absorbed both the
   old how-to ribbon and the feature splits). Three ruled columns, marker
   squares, one short paragraph each: your machine renders the world,
   you sign in with your real account, you play the same world together.
4. Status and closing, one panel: "Try it in your browser." statement,
   the three standing facts as lime-dot lines (playable in testing;
   approval pending so sign-in may show a waiting state; no game files),
   and the play button. The primary action says PLAY, not Sign in,
   because sign-in happens on /play/ after the click. It appears exactly
   twice: hero and this panel, nowhere else.
5. Footer: three compact legal columns (unaffiliated + open source;
   trademark + no game files; Horizon license as the smallest line), set
   well clear of the how strip above it.

## Radius tokens (revision six change)
- --radius-s: 10px (badges, top link, URL pill)
- --radius: 12px (buttons, panels: the status and closing panel)
- --radius-l: 18px (the browser frame)
- Tab: 9px top corners only. Every cube, marker and grid line stays
  square; only UI containers round.

## Palette (tokens, unchanged DNA)
- --bg: #060a08, --panel: #0a120d, --line: #16241b, --line-soft: #0f1c14
- --ink: #e9f2ea, --ink-2: #9db6a1 (green-tinted, never gray)
- --accent: #4cd464 (CTAs, live markers), --accent-ink: #04170b,
  --accent-2: #b8f04d (one point per viewport: hero glow block, status dots)
- Cube tones (diorama system only): grass #57d96b/#4cc95f with dark green
  sides; leaf #38a04f family; water #45b89c family; dirt #7d6647/#745e42;
  wood #9c7f4e. All flat original tones; no Mojang assets or textures.
- Selection: accent at 30%. Focus ring: 2px accent. Caret: accent.
- Page background: flat --bg with a darkening edge vignette only. No
  ambient green radial wash behind the hero and no other page-level
  glow (removed, owner call); the dark ground stays clean under the
  frame.

## Type
- Display: "Chakra Petch" 700, -0.01em, hero clamp 2.9rem to 4.7rem,
  section heads clamp 1.9rem to 2.7rem
- Body: "Space Grotesk" 400/500, measure 60 to 70ch
- Micro (badge, button, fact labels): Chakra Petch 600/700, 0.72rem,
  +0.08em, all caps. Chakra Petch 400 carries the browser chrome URL.
- No new faces: the four self-hosted woff2 files cover every role.

## Layout system
- 12-col grid on an 80rem frame; structure from ruled section borders,
  generous separation (7 to 9rem between sections, more above a heading
  than below)
- The hero browser frame spans the full content width below the copy:
  1px --line, radius 18px, a soft depth shadow, a tab strip (darker
  ground, active tab with accent favicon square and the page title as
  its label), then a chrome bar with three square dots and a URL pill
  reading https://webcraft.roow.us/play/
- The how strip: three equal columns on ruled top and bottom borders,
  thin vertical rules between
- Mobile (under 60rem): hero copy full width, frame full width, how
  columns stack with a left-adjacent top rule each, footer one column

## The voxel system (hero scene)
The cube module (26/13 iso, integer coordinates, stroke-in-own-fill
seams, painter's order back to front) is generated by tools/gen_scenes.py:
a 6x6 terrain chunk (grass over dirt, sunken pond, one tree, one lime
glow block, a two-cube rise) inside the browser frame, plus the floor
grid generated from the cube-base lattice so cube bottoms sit exactly on
grid cells. Grid lines are straight and squares stay square.

## The one motion
The hero chunk assembles bottom-up inside the tab on load: front rows
first, higher pieces above their own tile, the lime glow block last.
~70ms stagger, 500ms each, exponential ease-out, fully opaque within the
first 40% of each cube's move. The chrome, floor grid and
contact shadow are static from the first frame. As the last beat, a
cursor arrow glides in from the right edge and presses once on the lime
block, with a single lime ripple ring. The cursor is part of the same
one moment, not a second effect. Reduced motion: fully static, cursor
hidden.

## Craft rules that carry over
- Integer SVG coordinates only; every face strokes in its own fill
  (0.5px overlap) so animation offsets can never open seams
- Document order stays a valid painter's order in every scene
- Badge and how-markers keep the plain filled square dot, not a cube.
  Buttons carry the one CTA signature instead: a filled play triangle
  (accent-ink on the accent button, accent on the header link) that
  nudges right on hover. Still not a cube.
- Browser surfaces themed: selection, scrollbar, focus ring, caret
- Copy carries no em or en dashes anywhere; plain sentences, periods
