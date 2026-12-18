#!/usr/bin/env python3
"""Generate the voxel terrain-chunk diorama SVG fragment for the webcraft hero.

World rules kept from DESIGN.md:
- integer SVG coordinates only
- every face carries a stroke in its own fill (seam safety during animation)
- document order is a valid painter's order (back to front)
- bottom-up assembly wave: front rows first, the lime glow cube last
"""

X0, Y0 = 260, 290  # screen position of tile (p=0, q=0) at elevation 0

def pos(p, q, e):
    return (X0 + (p - q) * 26, Y0 + (p + q) * 13 - 34 * e)

# tones (palette family only: greens, one lime, water blue-green, earth browns)
GRASS = [("#57d96b", "#358f45", "#2b7a37"), ("#4cc95f", "#2e7d3c", "#256a32")]
DIRT  = [("#7d6647", "#5e4c34", "#4a3b28"), ("#745e42", "#56452f", "#443723")]
WOOD  = [("#9c7f4e", "#6e5a35", "#584729")]
LEAF  = [("#38a04f", "#2a7d3c", "#1f6330")]
WATER = [("#45b89c", "#35917a", "#2a7360")]
GLOW_TONES = [("#b8f04d", "#8fbe3f", "#77a52f")]

def cube(x, y, tones):
    top, left, right = tones
    return (
        f'<path d="M{x} {y}l26 13-26 13-26-13z" fill="{top}" stroke="{top}"/>'
        f'<path d="M{x-26} {y+13}l26 13v34l-26-13z" fill="{left}" stroke="{left}"/>'
        f'<path d="M{x} {y+26}l26-13v34l-26 13z" fill="{right}" stroke="{right}"/>'
    )

# --- scene: a 4x4 chunk of terrain on the floor grid ---
# tiles p,q in 0..3; every tile has dirt at e=0; grass at e=1 except:
WATER_TILES = {(3, 1), (3, 2)}   # sunken pond along the right edge, surface at e=0
BARE_TILES  = {(0, 3), (3, 0)}   # worn dirt patches
TREE = (1, 1)                    # trunk sits on the grass tile
GLOW = (3, 3)                    # lime glow block on the grass, front corner

# voxel list: (p, q, e, tones, is_glow)
voxels = []
for p in range(4):
    for q in range(4):
        if (p, q) in WATER_TILES:
            voxels.append((p, q, 0, WATER[0], False))          # pond surface
        else:
            voxels.append((p, q, 0, DIRT[(p + q) % 2], False)) # dirt base
            if (p, q) not in BARE_TILES:
                voxels.append((p, q, 1, GRASS[(p * 3 + q) % 2], False))  # grass
# tree: wood trunk e=2,3,4 on the grass, leaf ring e=4, one leaf on top e=5
tp, tq = TREE
for e in (2, 3, 4):
    voxels.append((tp, tq, e, WOOD[0], False))
for dp, dq in ((0, -1), (1, 0), (-1, 0), (0, 1)):
    voxels.append((tp + dp, tq + dq, 4, LEAF[0], False))
voxels.append((tp, tq, 5, LEAF[0], False))
# lime glow block on the front-corner grass
voxels.append((GLOW[0], GLOW[1], 2, GLOW_TONES[0], True))

# painter's order: back to front (p+q asc), then low to high within a column
voxels.sort(key=lambda v: (v[0] + v[1], v[2]))

# assembly wave: front rows first, higher pieces after; the glow cube last
groups = []
for p, q, e, tones, is_glow in voxels:
    x, y = pos(p, q, e)
    d = round(0.06 + (p + q) * 0.075 + e * 0.05, 2)
    if is_glow:
        d = 0.95
    groups.append(f'<g class="v" style="--d:{d}s">{cube(x, y, tones)}</g>')

# --- floor grid aligned to the cube bases (bottom faces sit on the lines) ---
# Derivation: for an e=0 cube, the bottom-face left edges lie on lines with
# slope +0.5 that cross x=-60 at y = Y0 - 100 + 26q; the right edges lie on
# lines with slope -0.5 crossing x=-60 at y = Y0 + 220 + 26p. Majors every
# 4th cell = every 104.
fine_l, fine_r, major_l, major_r = [], [], [], []
for k in range(-6, 18):
    y1 = Y0 - 100 + 26 * k          # left-going family, slope +0.5
    if -100 <= y1 <= 780:
        (major_l if k % 4 == 0 else fine_l).append((y1, y1 + 320))
for k in range(-14, 12):
    y1 = Y0 + 220 + 26 * k          # right-going family, slope -0.5
    if 140 <= y1 <= 800:
        (major_r if k % 4 == 0 else fine_r).append((y1, y1 - 320))

def lines(rows):
    return "".join(f'<line x1="-60" y1="{a}" x2="580" y2="{c}"/>' for a, c in rows)

grid = (
    f'<g stroke="#17291e" stroke-width="1">{lines(fine_l)}{lines(fine_r)}</g>'
    f'<g stroke="#22402e" stroke-width="1">{lines(major_l)}{lines(major_r)}</g>'
)

print("<!-- grid -->")
print(grid)
print("<!-- cubes -->")
print("\n".join(groups))
