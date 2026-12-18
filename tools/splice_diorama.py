#!/usr/bin/env python3
"""Splice the generated diorama fragment into index.html, replacing everything
between </defs> and </svg> with the new grid, shadow and cube groups."""

path = "/tmp/webcraft-site/index.html"
frag = open("/tmp/webcraft-site/tools/diorama-fragment.svg").read()
grid = frag.split("<!-- grid -->")[1].split("<!-- cubes -->")[0].strip()
cubes = frag.split("<!-- cubes -->")[1].strip()

html = open(path).read()
start = html.index("</defs>") + len("</defs>")
# the favicon data URI on line 27 also contains "</svg>"; splice before the real one
end = html.rfind("</svg>")
body = f"""
  <rect x="0" y="208" width="520" height="36" fill="url(#hglow)" mask="url(#mfadeh)"/>
  <g mask="url(#mfadev)"><g mask="url(#mfadeh)">
    {grid}
  </g></g>
  <ellipse cx="260" cy="366" rx="158" ry="40" fill="#000" opacity="0.22" filter="url(#soften)"/>
  <filter id="soften" x="-40%" y="-60%" width="180%" height="220%"><feGaussianBlur stdDeviation="10"/></filter>
  {cubes}
"""
open(path, "w").write(html[:start] + body + html[end:])
print("spliced", len(grid), "bytes of grid,", len(cubes), "bytes of cubes")
