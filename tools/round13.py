#!/usr/bin/env python3
"""Round thirteen: the owner wants globe-gap-pure to say more: browser plus
Minecraft. Six directions, one idea each, all keeping the pure split ring
(the capsule halves, the 16u gap, the two inks) as the core.

Writes logo/globe-gap-pure-<idea>.svg and -white.svg into /tmp/webcraft-site.
"""

RING_TOP = 'M48 107.33 A82.81 80 0 0 1 208 107.33 A12.67 12.67 0 0 1 182.66 107.33 A58.81 56 0 0 0 73.34 107.33 A12.67 12.67 0 0 1 48 107.33 Z'
RING_BOT = 'M48 148.67 A82.81 80 0 0 0 208 148.67 A12.67 12.67 0 0 0 182.66 148.67 A58.81 56 0 0 1 73.34 148.67 A12.67 12.67 0 0 0 48 148.67 Z'
GRASS = '#57d96b'
DIRT = '#7d6647'
DIRT_DARK = '#5e4c34'
INK = '#e9f2ea'
WHITE = '#ffffff'

CUBE = (
    'M102 111 l26 13 v34 l-26 -13 z',
    'M128 124 l26 -13 v34 l-26 13 z',
    'M128 98 l26 13 -26 13 -26 -13 z',
)
CUBE_FILL = [DIRT, DIRT_DARK, GRASS]

HEAD = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256" role="img" aria-labelledby="t">
  <title id="t">{title}</title>
  <!-- {comment} -->
'''


def svg(name, title, comment, body):
    doc = HEAD.format(title=title, comment=comment) + body + '</svg>\n'
    with open(f'/tmp/webcraft-site/logo/{name}.svg', 'w') as f:
        f.write(doc)


def ring(scale=1.0, top=GRASS, bot=DIRT):
    if scale == 1.0:
        t = f'<path fill="{top}" d="{RING_TOP}"/>'
        b = f'<path fill="{bot}" d="{RING_BOT}"/>'
    else:
        o = 128 * (1 - scale)
        t = f'<g transform="translate({o} {o}) scale({scale})"><path fill="{top}" d="{RING_TOP}"/></g>'
        b = f'<g transform="translate({o} {o}) scale({scale})"><path fill="{bot}" d="{RING_BOT}"/></g>'
    return t + '\n  ' + b


def cube(scale=1.0):
    if scale == 1.0:
        return '\n  '.join(
            f'<path d="{d}" fill="{f}" stroke="{f}" stroke-width="1" stroke-linejoin="round"/>'
            for d, f in zip(CUBE, CUBE_FILL))
    o = 128 * (1 - scale)
    inner = '\n      '.join(
        f'<path d="{d}" fill="{f}" stroke="{f}" stroke-width="1" stroke-linejoin="round"/>'
        for d, f in zip(CUBE, CUBE_FILL))
    return f'<g transform="translate({o} {o}) scale({scale})">\n      {inner}\n    </g>'


# 1. browser frame: the ring at 72% inside a rounded-rect outline with a tab
#    nub on the top edge.
def frame_body(scale=0.72, nub=True):
    frame = '<rect x="30" y="30" width="196" height="196" rx="22" fill="none" stroke="{ink}" stroke-width="9"/>'
    frame = frame.format(ink=INK)
    nub_el = '<path d="M104 25.5 h48 a7 7 0 0 1 7 7 v8 h-62 v-8 a7 7 0 0 1 7-7 z" fill="{ink}"/>'.format(ink=INK) if nub else ''
    return frame + '\n  ' + nub_el + '\n  ' + ring(scale)


svg('globe-gap-pure-frame', 'webcraft split globe in a browser frame', 'Round thirteen 1: the ring at 72 percent inside a rounded browser frame outline (196 box, rx 22, stroke 9) with a tab nub on the top edge. Inks: the two ring inks plus the site ink for the chrome.', frame_body())
svg('globe-gap-pure-frame-white', 'webcraft split globe in a browser frame (one colour)', 'Round thirteen 1, one colour: same geometry as the coloured frame variant.', frame_body().replace(INK, WHITE).replace(GRASS, WHITE).replace(DIRT, WHITE))

# 2. browser frame + the round twelve cube inside the ring: the whole
#    product sentence.
svg('globe-gap-pure-frame-cube', 'webcraft split globe in a browser frame, cube inside', 'Round thirteen 2: the full product sentence: the voxel cube (round twelve) inside the ring, the pair inside the browser frame (ring and cube at 72 percent).',
    frame_body() + '\n  ' + cube(0.72))
svg('globe-gap-pure-frame-cube-white', 'webcraft split globe in a browser frame, cube inside (one colour)', 'Round thirteen 2, one colour.', (frame_body() + '\n  ' + cube(0.72)).replace(INK, WHITE).replace(GRASS, WHITE).replace(DIRT, WHITE).replace(DIRT_DARK, WHITE))

# 3. two dots above the gap: the top half reads as a browser tab strip.
svg('globe-gap-pure-tabstrip', 'webcraft split globe, tab strip dots in the gap', 'Round thirteen 3: two small dots (r 5.5) centred above the equator gap, so the top half reads as a browser tab bar over the page below.',
    ring() + '\n  ' + '<circle cx="116" cy="96" r="5.5" fill="{ink}"/>\n  <circle cx="140" cy="96" r="5.5" fill="{ink}"/>'.format(ink=INK))
svg('globe-gap-pure-tabstrip-white', 'webcraft split globe, tab strip dots in the gap (one colour)', 'Round thirteen 3, one colour.',
    (ring() + '\n  ' + '<circle cx="116" cy="96" r="5.5"/>\n  <circle cx="140" cy="96" r="5.5"/>').replace(GRASS, WHITE).replace(DIRT, WHITE).replace('fill="{ink}"', 'fill="#ffffff"'))

# 4. latitude rules as browser-window lines with dots.
RULES = ('<path d="M73 84 H183" stroke="{ink}" stroke-width="7" stroke-linecap="round" fill="none"/>\n  '
         '<circle cx="89" cy="84" r="5" fill="{ink}"/>\n  '
         '<circle cx="105" cy="84" r="5" fill="{ink}"/>\n  '
         '<circle cx="121" cy="84" r="5" fill="{ink}"/>\n  '
         '<path d="M73 172 H183" stroke="{ink}" stroke-width="7" stroke-linecap="round" fill="none"/>')
svg('globe-gap-pure-lats', 'webcraft split globe, browser rules as latitudes', 'Round thirteen 4: two thin horizontal rules across the ring, the upper one carrying three window dots: the globe grid read as browser chrome.',
    ring() + '\n  ' + RULES.format(ink=INK))
svg('globe-gap-pure-lats-white', 'webcraft split globe, browser rules as latitudes (one colour)', 'Round thirteen 4, one colour.',
    (ring() + '\n  ' + RULES.format(ink=INK)).replace(GRASS, WHITE).replace(DIRT, WHITE).replace(INK, WHITE))

# 5. one missing pixel: a square voxel bite out of the ring's outer edge.
BITE = '''<mask id="bite"><rect width="256" height="256" fill="#fff"/><rect x="172" y="60" width="18" height="18" fill="#000"/></mask>'''
svg('globe-gap-pure-bite', 'webcraft split globe, a voxel bite from the edge', 'Round thirteen 5: an 18 square pixel bite taken from the ring\'s outer edge at the north east (a Minecraft voxel bite out of the globe).',
    BITE + '\n  ' + f'<g mask="url(#bite)">{ring()}</g>')
svg('globe-gap-pure-bite-white', 'webcraft split globe, a voxel bite from the edge (one colour)', 'Round thirteen 5, one colour.',
    (BITE + '\n  ' + f'<g mask="url(#bite)">{ring()}</g>').replace(GRASS, WHITE).replace(DIRT, WHITE))

# 6. my own: the frame and the bite together: a world in a browser, one
#    voxel missing (the block you break).
svg('globe-gap-pure-frame-bite', 'webcraft split globe in a browser frame, a voxel bite', 'Round thirteen 6: both stories at once: the browser frame (direction 1) and the voxel bite from the ring (direction 5): a world in a browser with one block missing, the block you break.',
    BITE + '\n  ' + f'<g mask="url(#bite)">{frame_body()}</g>')
svg('globe-gap-pure-frame-bite-white', 'webcraft split globe in a browser frame, a voxel bite (one colour)', 'Round thirteen 6, one colour.',
    (BITE + '\n  ' + f'<g mask="url(#bite)">{frame_body()}</g>').replace(INK, WHITE).replace(GRASS, WHITE).replace(DIRT, WHITE))

print('six variants + whites written')
