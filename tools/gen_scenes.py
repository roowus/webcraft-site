#!/usr/bin/env python3
"""Generate the three voxel SVG scenes for the webcraft landing (world: "world in a tab").

Rules kept from DESIGN.md:
- integer SVG coordinates only
- every face carries a stroke in its own fill (seam safety during animation)
- document order is a valid painter's order (back to front)
- only the hero scene animates (bottom-up assembly wave); the others are static

Outputs:
  tools/hero-scene.svg   fragment: masks + horizon glow + grid + shadow + cubes
  tools/skyline.svg      standalone full-bleed strip for the hardware band
  tools/islands.svg      standalone two-islands scene for the shared-worlds split
"""

HW, HH, CH = 26, 13, 34  # cube module (matches the committed 26/13 lattice)


def pos(X0, Y0, p, q, e):
    return (X0 + (p - q) * HW, Y0 + (p + q) * HH - e * CH)


def cube(x, y, tones):
    top, left, right = tones
    hw, hh, ch = HW, HH, CH
    return (
        f'<path d="M{x} {y}l{hw} {hh}-{hw} {hh}-{hw}-{hh}z" fill="{top}" stroke="{top}"/>'
        f'<path d="M{x-hw} {y+hh}l{hw} {hh}v{ch}l-{hw}-{hh}z" fill="{left}" stroke="{left}"/>'
        f'<path d="M{x} {y+2*hh}l{hw}-{hh}v{ch}l-{hw} {hh}z" fill="{right}" stroke="{right}"/>'
    )


# palette families (original flat tones only)
GRASS = [("#57d96b", "#358f45", "#2b7a37"), ("#4cc95f", "#2e7d3c", "#256a32")]
DIRT = [("#7d6647", "#5e4c34", "#4a3b28"), ("#745e42", "#56452f", "#443723")]
WOOD = [("#9c7f4e", "#6e5a35", "#584729")]
LEAF = [("#38a04f", "#2a7d3c", "#1f6330")]
WATER = [("#45b89c", "#35917a", "#2a7360")]
GLOW = [("#b8f04d", "#8fbe3f", "#77a52f")]
# muted wall tones for the skyline strip (darker members of the same families)
M_GRASS = [("#2e7d3c", "#256a32", "#1d5427"), ("#256a32", "#1d5427", "#163f20")]
M_LEAF = [("#1f6330", "#173f22", "#112e19")]
M_DIRT = [("#56452f", "#443723", "#332a1a")]
M_WATER = [("#2a7360", "#20544a", "#183f37")]


def floor_grid(X0, Y0, xL, xR, qs, ps, pad=3):
    """Grid lines through the bottom faces of e=0 cubes. One +0.5-slope line
    per q, one -0.5-slope line per p; majors every 4th cell."""
    lines_f, lines_m = [], []
    for q in qs:
        x0, y0 = X0 - q * HW, Y0 + q * HH + CH
        y1 = round(y0 + 0.5 * (xL - x0))
        y2 = round(y0 + 0.5 * (xR - x0))
        (lines_m if q % 4 == 0 else lines_f).append((y1, y2))
    for p in ps:
        x0, y0 = X0 + p * HW, Y0 + p * HH + CH
        y1 = round(y0 - 0.5 * (xL - x0))
        y2 = round(y0 - 0.5 * (xR - x0))
        (lines_m if p % 4 == 0 else lines_f).append((y1, y2))

    def emit(rows):
        return "".join(f'<line x1="{xL}" y1="{a}" x2="{xR}" y2="{b}"/>' for a, b in rows)

    return (
        f'<g stroke="#13201a" stroke-width="1">{emit(lines_f)}</g>'
        f'<g stroke="#1d3527" stroke-width="1">{emit(lines_m)}</g>'
    )


# ---------------------------------------------------------------- hero scene
def hero_scene():
    X0, Y0 = 320, 260
    N = 6
    WATER_TILES = {(4, 1), (4, 2), (5, 2)}
    BARE = {(0, 5), (2, 0)}
    RISE = {(1, 3), (1, 4)}       # a two-cube rise (dirt at e=1, grass at e=2)
    TREE = (3, 4)
    GLOW_TILE = (5, 5)

    voxels = []
    for p in range(N):
        for q in range(N):
            if (p, q) in WATER_TILES:
                voxels.append((p, q, 0, WATER[0], False))
                continue
            voxels.append((p, q, 0, DIRT[(p + q) % 2], False))
            if (p, q) in RISE:
                voxels.append((p, q, 1, DIRT[(p + q) % 2], False))
                voxels.append((p, q, 2, GRASS[(p * 3 + q) % 2], False))
            elif (p, q) not in BARE:
                voxels.append((p, q, 1, GRASS[(p * 3 + q) % 2], False))
    tp, tq = TREE
    for e in (2, 3, 4):
        voxels.append((tp, tq, e, WOOD[0], False))
    for dp, dq in ((0, -1), (1, 0), (-1, 0), (0, 1)):
        voxels.append((tp + dp, tq + dq, 4, LEAF[0], False))
    voxels.append((tp, tq, 5, LEAF[0], False))
    vx, vy = GLOW_TILE
    voxels.append((vx, vy, 2, GLOW[0], True))

    voxels.sort(key=lambda v: (v[0] + v[1], v[2]))
    groups = []
    for p, q, e, tones, is_glow in voxels:
        x, y = pos(X0, Y0, p, q, e)
        d = round(0.05 + (p + q) * 0.09 + e * 0.05, 2)
        if is_glow:
            d = 1.35
        groups.append(f'<g class="v" style="--d:{d}s">{cube(x, y, tones)}</g>')

    # masks fade the grid with depth and at the frame edges
    W, H = 640, 480
    vy1, vy2 = 60, 480
    grid = floor_grid(X0, Y0, -60, 700, range(-6, N + 8), range(-10, N + 6))
    frag = f"""<defs>
    <linearGradient id="gfade" gradientUnits="userSpaceOnUse" x1="0" y1="{vy1}" x2="0" y2="{vy2}">
      <stop offset="0.18" stop-color="#fff" stop-opacity="0"/>
      <stop offset="0.46" stop-color="#fff" stop-opacity="1"/>
      <stop offset="0.85" stop-color="#fff" stop-opacity="1"/>
      <stop offset="1" stop-color="#fff" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="gfadeh" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="{W}" y2="0">
      <stop offset="0" stop-color="#fff" stop-opacity="0"/>
      <stop offset="0.14" stop-color="#fff" stop-opacity="1"/>
      <stop offset="0.86" stop-color="#fff" stop-opacity="1"/>
      <stop offset="1" stop-color="#fff" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="hglow" gradientUnits="userSpaceOnUse" x1="0" y1="216" x2="0" y2="256">
      <stop offset="0" stop-color="#4cd464" stop-opacity="0"/>
      <stop offset="0.5" stop-color="#4cd464" stop-opacity="0.07"/>
      <stop offset="1" stop-color="#4cd464" stop-opacity="0"/>
    </linearGradient>
    <mask id="mfadev" maskUnits="userSpaceOnUse" x="0" y="0" width="{W}" height="{H}">
      <rect x="0" y="0" width="{W}" height="{H}" fill="url(#gfade)"/>
    </mask>
    <mask id="mfadeh" maskUnits="userSpaceOnUse" x="0" y="0" width="{W}" height="{H}">
      <rect x="0" y="0" width="{W}" height="{H}" fill="url(#gfadeh)"/>
    </mask>
    <filter id="soften" x="-40%" y="-60%" width="180%" height="220%"><feGaussianBlur stdDeviation="10"/></filter>
  </defs>
  <rect x="0" y="216" width="{W}" height="40" fill="url(#hglow)" mask="url(#mfadeh)"/>
  <g mask="url(#mfadev)"><g mask="url(#mfadeh)">
    {grid}
  </g></g>
  <ellipse cx="320" cy="392" rx="180" ry="42" fill="#000" opacity="0.22" filter="url(#soften)"/>
  {chr(10).join(groups)}"""
    return frag


# ---------------------------------------------------------------- skyline
def skyline():
    # A wall of columns along the iso screen-horizontal direction: columns at
    # (k, -k) (back, p+q=0) and (k+1, -k) (front, p+q=1) keep constant screen y.
    W = 1248
    hw2, hh2, ch2 = 32, 16, 42

    def cube2(x, y, tones):
        top, left, right = tones
        return (
            f'<path d="M{x} {y}l{hw2} {hh2}-{hw2} {hh2}-{hw2}-{hh2}z" fill="{top}" stroke="{top}"/>'
            f'<path d="M{x-hw2} {y+hh2}l{hw2} {hh2}v{ch2}l-{hw2}-{hh2}z" fill="{left}" stroke="{left}"/>'
            f'<path d="M{x} {y+2*hh2}l{hw2}-{hh2}v{ch2}l-{hw2} {hh2}z" fill="{right}" stroke="{right}"/>'
        )

    def pos2(p, q, e):
        return (0 + (p - q) * hw2, 130 + (p + q) * hh2 - e * ch2)

    back_h = [3, 2, 4, 2, 3, 1, 2, 4, 2, 3, 2, 1, 3, 2, 4, 2, 1, 3, 2, 4, 2, 3, 1, 2, 3]
    front_h = [1, 2, 1, 2, 1, 1, 2, 1, 2, 1, 1, 2, 1, 2, 1, 2, 1, 1, 2, 1, 2, 1, 2, 1, 1]
    back_t = [M_GRASS[0], M_LEAF[0], M_GRASS[1], M_DIRT[0], M_GRASS[0], M_LEAF[0]]
    front_t = [M_GRASS[1], M_DIRT[0], M_GRASS[0], M_WATER[0], M_GRASS[1], M_LEAF[0]]
    parts = []
    # back row first (p+q=0), then front row (p+q=1)
    for k, h in enumerate(back_h):
        for e in range(h):
            x, y = pos2(k, -k, e)
            parts.append(cube2(x, y, back_t[(k + e) % len(back_t)]))
    for k, h in enumerate(front_h):
        for e in range(h):
            x, y = pos2(k + 1, -k, e)
            parts.append(cube2(x, y, front_t[(k + e) % len(front_t)]))
    return f'<svg class="skyline" viewBox="0 0 {W} 230" xmlns="http://www.w3.org/2000/svg" aria-hidden="true" focusable="false">\n  <g>{chr(10).join(parts)}</g>\n</svg>'


# ---------------------------------------------------------------- islands
def islands():
    X0, Y0 = 240, 128
    voxels = []
    # island A: q 0..2, island B: q 4..6, bridge cubes at q=3
    for (q0, q1, has_tree, has_glow) in ((0, 2, False, True), (4, 6, True, False)):
        for p in range(3):
            for q in range(q0, q1 + 1):
                voxels.append((p, q, 0, DIRT[(p + q) % 2], False))
                voxels.append((p, q, 1, GRASS[(p * 3 + q) % 2], False))
        if has_tree:
            for e in (2, 3):
                voxels.append((1, q0 + 1, e, WOOD[0], False))
            for dp, dq in ((0, -1), (1, 0), (-1, 0), (0, 1)):
                voxels.append((1 + dp, q0 + 1 + dq, 3, LEAF[0], False))
            voxels.append((1, q0 + 1, 4, LEAF[0], False))
        if has_glow:
            voxels.append((1, q0 + 1, 2, LEAF[0], False))
    # wood bridge across the gap, at e=1 (grass level)
    for p in (0, 1, 2):
        voxels.append((p, 3, 1, WOOD[0], False))
    voxels.sort(key=lambda v: (v[0] + v[1], v[2]))
    parts = []
    for p, q, e, tones, is_glow in voxels:
        x, y = pos(X0, Y0, p, q, e)
        parts.append(cube(x, y, tones))
    return (
        '<svg class="islands" viewBox="0 0 480 300" xmlns="http://www.w3.org/2000/svg" '
        'aria-hidden="true" focusable="false">\n'
        '  <ellipse cx="240" cy="242" rx="150" ry="26" fill="#000" opacity="0.2" filter="url(#isoft)"/>\n'
        '  <defs><filter id="isoft" x="-40%" y="-60%" width="180%" height="220%"><feGaussianBlur stdDeviation="9"/></filter></defs>\n'
        f'  <g>{chr(10).join(parts)}</g>\n</svg>'
    )


if __name__ == "__main__":
    import io

    for name, content in (
        ("hero-scene.svg", hero_scene()),
        ("skyline.svg", skyline()),
        ("islands.svg", islands()),
    ):
        with io.open(f"/tmp/webcraft-site/tools/{name}", "w") as f:
            f.write(content)
        print(name, len(content), "bytes")
