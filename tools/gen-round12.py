#!/usr/bin/env python3
# Round twelve: six inner-mark experiments on the pure split ring.
# Base: globe-gap-pure.svg, untouched ring, 16u gap, capsule tips.
# All marks live inside the opening (inner ellipse 58.81x56 at 128,128 plus the
# open band y 107.33-148.67 between x 73.34 and 182.66), with 6u+ clearance.
import os

OUT = "/tmp/webcraft-site/logo"
DEPLOY = "/home/rewis/orca/projects/webcraft/.deploy-site/logo"

GRASS = "#57d96b"
DIRT = "#7d6647"

# ring halves, copied verbatim from globe-gap-pure.svg
TOP = ("M48 107.33 A82.81 80 0 0 1 208 107.33 A12.67 12.67 0 0 1 182.66 107.33 "
       "A58.81 56 0 0 0 73.34 107.33 A12.67 12.67 0 0 1 48 107.33 Z")
BOT = ("M48 148.67 A82.81 80 0 0 0 208 148.67 A12.67 12.67 0 0 0 182.66 148.67 "
       "A58.81 56 0 0 1 73.34 148.67 A12.67 12.67 0 0 0 48 148.67 Z")

def svg(title, comment, shapes):
    body = "\n".join(shapes)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256" role="img" aria-labelledby="t">
  <title id="t">{title}</title>
  <!-- {comment}
       Ring identical to globe-gap-pure.svg: cut lines y 107.33/148.67, capsule tips r 12.67,
       tip lines y 120/136, 16u gap. Envelope 160x160 at (48,48), margins 48 (6u). -->
  {body}
</svg>
'''

def ring(ink1, ink2):
    return [f'  <path fill="{ink1}" d="{TOP}"/>', f'  <path fill="{ink2}" d="{BOT}"/>']

variants = {}

# 1. globe-gap-land: one continent, brown land on the green half reading as sea
variants["globe-gap-land"] = svg(
    "webcraft split globe, one continent",
    f'''Round twelve, inner-mark experiment 1: one abstract continent in the top half.
         Green half reads as sea, the brown landmass fills the upper opening, x 93 to 154, y 85 to 108.5, tail dipping toward the gap,
         at least 8u clear of the ring ink. Two inks: {GRASS} ring top, {DIRT} ring bottom and continent.''',
    ring(GRASS, DIRT) + [
        f'  <path fill="{DIRT}" d="M96 97 C93 91 98 85.5 106 85 C113 84.5 117 87.5 123 86.5 '
        f'C130 85.4 138 85 144 87.5 C151 90 154 95 150.5 99 C148 102 143 101 139 103 '
        f'C135 105 131.5 103.5 129.5 106.5 C128 108.7 124.5 108.5 124 106 C123.5 103.8 119 104.5 113 104 '
        f'C106 103.2 99 101.5 96 97 Z"/>',
    ])

# 2. globe-gap-isles: two small islands, one per half, each the other half's colour
variants["globe-gap-isles"] = svg(
    "webcraft split globe, two islands",
    f'''Round twelve, inner-mark experiment 2: the archipelago read. One brown island in the green
         half (x 91 to 125, y 86 to 104) and one green island in the brown half (x 131 to 163, y 151 to 169),
         each roughly 30u wide so it survives 32 px. Each island wears the other half's colour.''',
    ring(GRASS, DIRT) + [
        f'  <path fill="{DIRT}" d="M94 99 C90 92 97 86 105 87.5 C111 88.7 114 87 119 89 '
        f'C125 91.5 125 98 118 100.5 C111 103 98 104 94 99 Z"/>',
        f'  <path fill="{GRASS}" d="M134 163 C131 156 138 151 146 152.5 C152 153.6 156 152 160 155.5 '
        f'C164 159 162 164.5 156 166 C149 167.8 137 169 134 163 Z"/>',
    ])

# 3. globe-gap-lats: two latitude arcs, 9u bands, R80/R71 sharing centre (128,172.1) and (128,83.9)
variants["globe-gap-lats"] = svg(
    "webcraft split globe, latitude lines",
    f'''Round twelve, inner-mark experiment 3: the grid read, no land. Two latitude bands span the
         opening, thickness 9u at the crest (about 1 px at 32 px render). Top band crests at y 92.1,
         bottom band at y 163.9; both chords x 86 to 170. Cross coloured: brown over green, green over brown.''',
    ring(GRASS, DIRT) + [
        f'  <path fill="{DIRT}" d="M86 104 A80 80 0 0 1 170 104 L165.3 111.8 A71 71 0 0 0 90.7 111.8 Z"/>',
        f'  <path fill="{GRASS}" d="M86 152 A80 80 0 0 0 170 152 L165.3 144.2 A71 71 0 0 1 90.7 144.2 Z"/>',
    ])

# 4. globe-gap-orbit: one thin tilted ellipse band, rotate -18 about (128,128)
variants["globe-gap-orbit"] = svg(
    "webcraft split globe, tilted orbit",
    f'''Round twelve, inner-mark experiment 4: the sphere in 3D, quieter than the old meridian. One
         elliptical band, outer 52x17, inner 44x8, tilted 18 degrees about (128,128), extremes x 78.3 to
         177.7 and y 105.2 to 150.8, all inside the opening and 5u clear of the capsule tips.''',
    ring(GRASS, DIRT) + [
        f'  <g transform="rotate(-18 128 128)">\n'
        f'    <path fill="{DIRT}" fill-rule="evenodd" d="M76 128 A52 17 0 1 0 180 128 '
        f'A52 17 0 1 0 76 128 Z M84 128 A44 8 0 1 0 172 128 A44 8 0 1 0 84 128 Z"/>\n  </g>',
    ])

# 5. globe-gap-cube: the landing page cube module, 26/13 iso, flat original tones
variants["globe-gap-cube"] = svg(
    "webcraft split globe, grass cube",
    f'''Round twelve, inner-mark experiment 5: the product itself. The hero cube module (26/13 iso,
       integer coordinates, stroke-in-own-fill seams) centred at (128,128), spanning x 102 to 154 and
       y 98 to 158, floating clear of the ring and of the gap. Grass top {GRASS}, dirt sides {DIRT}
       and #5e4c34, the site's own flat tones. The gap stays.''',
    ring(GRASS, DIRT) + [
        '  <path d="M102 111 l26 13 v34 l-26 -13 z" fill="#7d6647" stroke="#7d6647" stroke-width="1" stroke-linejoin="round"/>',
        '  <path d="M128 124 l26 -13 v34 l-26 13 z" fill="#5e4c34" stroke="#5e4c34" stroke-width="1" stroke-linejoin="round"/>',
        '  <path d="M128 98 l26 13 -26 13 -26 -13 z" fill="#57d96b" stroke="#57d96b" stroke-width="1" stroke-linejoin="round"/>',
    ])

# 6. globe-gap-terrain: mountain and water, my own pick
variants["globe-gap-terrain"] = svg(
    "webcraft split globe, mountain and water",
    f'''Round twelve, inner-mark experiment 6, the house pick: a landscape in the opening. A green
         water band (arc R90 over R82, centre (128,67.5), ends x 92 to 164 at y 150, crest y 157.5)
         with a two peak brown mountain in front, apexes (120,106) and (145,110), base y 152 standing in the water.
         Painter order: water first, mountain over it, feet in the water.''',
    ring(GRASS, DIRT) + [
        f'  <path fill="{GRASS}" d="M92 150 A90 90 0 0 0 164 150 L160.8 142.7 A82 82 0 0 1 95.2 142.7 Z"/>',
        f'  <path fill="{DIRT}" d="M106 152 C110 140 114 122 120 106 C124 115 127 122 130 127.5 '
        f'C134 121.5 140 114 145 110 C151 124 155 139 150 152 Z"/>',
    ])

os.makedirs(OUT, exist_ok=True)
for name, content in variants.items():
    with open(f"{OUT}/{name}.svg", "w") as f:
        f.write(content.replace('fill="#7d6647"', f'fill="{DIRT}"'))  # normal: no-op, keeps two inks
    # white: every ink becomes white
    white = content
    for hex_ in (GRASS, DIRT, "#5e4c34"):
        white = white.replace(f'fill="{hex_}"', 'fill="#ffffff"').replace(f'stroke="{hex_}"', 'stroke="#ffffff"')
    with open(f"{OUT}/{name}-white.svg", "w") as f:
        f.write(white)

print("wrote", len(variants) * 2, "files")
