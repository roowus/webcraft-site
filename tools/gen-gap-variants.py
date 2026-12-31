#!/usr/bin/env python3
"""Generate tuned globe-gap variants.

Construction (reverse engineered from globe-gap.svg and verified against
globe-gap-wide.svg):

  Ring: nominal annulus centred (128,128), ry 80, thickness T. Cut into two
  halves by a vertical gap G: top tip line y_t = 128 - G/2, bottom 256 - y_t.
  Each half's ring end is capped by a semicircle whose radius is half the
  ring's local ink width at the cut line, and whose bottom point lands exactly
  on the tip line. The ring's outer ellipse is widened (rx_o) so its ink spans
  the full 160 envelope width at the cut line; the inner ellipse keeps the
  same thickness.

  Meridian: ellipse bar rx_m/ry_m outer, rx_mi/ry_mi inner, split the same way
  with its own compensated cut line so the tip caps land on the same tip lines.

Solved numerically with bisection. Two decimals everywhere, like the base.
Painter's order: green half first, brown half second (matches the base file).
"""
import math

CX = 128.0
CY = 128.0
RY_OUT = 80.0        # ring outer ry, envelope 48..208
ENV_HALF = 80.0      # ring ink must span 128 +/- 80 at the cut line


def solve(y_tip, cut_to_tip):
    """Generic bisection: find cut line c with c + f(c) = y_tip.

    cut_to_tip(c) returns the cap radius for a cut line at c, so the tip
    bottom lands on y_tip when c + cut_to_tip(c) == y_tip.
    """
    def resid(c):
        return c + cut_to_tip(c) - y_tip

    lo, hi = y_tip - 40, y_tip - 0.5
    for _ in range(200):
        mid = (lo + hi) / 2
        if resid(mid) > 0:
            hi = mid
        else:
            lo = mid
    return (lo + hi) / 2


def ring_solve(y_tip, T):
    c = solve(y_tip, lambda c: (
        lambda dy: (ENV_HALF - (ENV_HALF / math.sqrt(1 - (dy / RY_OUT) ** 2) - T)
                   * math.sqrt(1 - (dy / (RY_OUT - T)) ** 2)) / 2)(CY - c))
    dy = CY - c
    rx_o = ENV_HALF / math.sqrt(1 - (dy / RY_OUT) ** 2)
    ry_i = RY_OUT - T
    rx_i = rx_o - T
    ihw = rx_i * math.sqrt(1 - (dy / ry_i) ** 2)
    rc = (ENV_HALF - ihw) / 2
    return dict(c=c, rx_o=rx_o, rx_i=rx_i, ry_i=ry_i, ihw=ihw, rc=rc, dy=dy)


def meridian_solve(y_tip, rx_m, rx_mi, ry_m=80.0, ry_mi=64.0):
    c = solve(y_tip, lambda c: (
        lambda dy: (rx_m * math.sqrt(1 - (dy / ry_m) ** 2)
                    - rx_mi * math.sqrt(1 - (dy / ry_mi) ** 2)) / 2)(CY - c))
    dy = CY - c
    wo = rx_m * math.sqrt(1 - (dy / ry_m) ** 2)
    wi = rx_mi * math.sqrt(1 - (dy / ry_mi) ** 2)
    return dict(c=c, wo=wo, wi=wi, rm=(wo - wi) / 2)


def f2(x):
    s = f"{x:.2f}".rstrip("0").rstrip(".")
    return s if s else "0"


def ring_path(r, y_c, sweep, with_meridian, m):
    """One half ring. sweep: 1 = top half, 0 = bottom half."""
    c = f2(y_c)
    il = f2(CX - r["ihw"])
    cap_r = f2(r["rc"])
    cap_l = f2(CX + ENV_HALF - 2 * r["rc"])   # right cap left endpoint
    d = (f"M48 {c} "
         f"A{f2(r['rx_o'])} {f2(RY_OUT)} 0 0 {sweep} 208 {c} "
         f"A{cap_r} {cap_r} 0 0 {sweep} {cap_l} {c} "
         f"A{f2(r['rx_i'])} {f2(r['ry_i'])} 0 0 {1 - sweep} {il} {c} "
         f"A{cap_r} {cap_r} 0 0 {sweep} 48 {c} Z")
    if with_meridian:
        y_m = f2(m["c"] if sweep == 1 else 256 - m["c"])
        mol = f2(CX - m["wo"])
        mor = f2(CX + m["wo"])
        mir = f2(CX + m["wi"])
        mil = f2(CX - m["wi"])
        rm = f2(m["rm"])
        d += (f" M{mol} {y_m} "
              f"A{f2(M_RX)} {f2(M_RY)} 0 0 {sweep} {mor} {y_m} "
              f"A{rm} {rm} 0 0 {sweep} {mir} {y_m} "
              f"A{f2(M_RXI)} {f2(M_RYI)} 0 0 {1 - sweep} {mil} {y_m} "
              f"A{rm} {rm} 0 0 {sweep} {mol} {y_m} Z")
    return d


def make(gap, T, with_meridian=True, m_rx=28.0, m_rxi=12.0):
    y_t = CY - gap / 2
    r = ring_solve(y_t, T)
    m = meridian_solve(y_t, m_rx, m_rxi) if with_meridian else None
    green = ring_path(r, r["c"], 1, with_meridian, m)
    brown = ring_path(r, 256 - r["c"], 0, with_meridian, m)
    return green, brown, r, m


def write_svg(path, green, brown, title, comment, white=False):
    fill_g = "#ffffff" if white else "#57d96b"
    fill_b = "#ffffff" if white else "#7d6647"
    t = title + (" (one colour)" if white else "")
    with open(path, "w") as fh:
        fh.write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256" role="img" aria-labelledby="t">\n')
        fh.write(f'  <title id="t">{t}</title>\n')
        fh.write(comment.rstrip("\n") + "\n")
        fh.write(f'  <path fill="{fill_g}" d="{green}"/>\n')
        fh.write(f'  <path fill="{fill_b}" d="{brown}"/>\n')
        fh.write('</svg>\n')


# Meridian nominal geometry (base family values, overridable per variant)
M_RX, M_RXI, M_RY, M_RYI = 28.0, 12.0, 80.0, 64.0

VARIANTS = [
    dict(name="globe-gap-tight", gap=12, T=24, mer=True, m_rx=28, m_rxi=12,
         label="tight gap",
         knob="the gap tuned down from 16 to 12 units (0.75 px at a 16 px render), tips a hair from touching"),
    dict(name="globe-gap-chunky", gap=16, T=32, mer=True, m_rx=28, m_rxi=12,
         label="chunky ring",
         knob="ring thickened a third to 32 units, capsule tips beefed to match"),
    dict(name="globe-gap-fine", gap=16, T=16, mer=True, m_rx=28, m_rxi=12,
         label="fine ring",
         knob="ring thinned a third to 16 units, capsule tips lightened to match"),
    dict(name="globe-gap-pure", gap=16, T=24, mer=False, m_rx=28, m_rxi=12,
         label="no meridian",
         knob="meridian removed, the pure split ring and nothing inside"),
    dict(name="globe-gap-bold", gap=16, T=24, mer=True, m_rx=38, m_rxi=16,
         label="bold meridian",
         knob="meridian widened from 28 to 38 outer and thickened from 16 to 22 for presence"),
    dict(name="globe-gap-tuned", gap=14, T=27, mer=True, m_rx=32, m_rxi=14,
         label="tuned",
         knob="knobs combined: gap 14, ring 27, meridian 32 outer and 18 thick"),
]

for v in VARIANTS:
    M_RX, M_RXI = v["m_rx"], v["m_rxi"]
    green, brown, r, m = make(v["gap"], v["T"], v["mer"], v["m_rx"], v["m_rxi"])
    geo = (f"ring cut y {r['c']:.2f}, outer rx {r['rx_o']:.2f}, inner {r['rx_i']:.2f}/{r['ry_i']:.0f}, "
           f"cap r {r['rc']:.2f}, tip lines y {128 - v['gap'] / 2:.0f}/{128 + v['gap'] / 2:.0f}"
           + (f", meridian cut y {m['c']:.2f}, cap r {m['rm']:.2f}" if m else ", no meridian"))
    cmt = (f"  <!-- Round eleven, tuned variant, {v['label']}: {v['knob']}.\n"
           f"       Same capsule construction and colours as globe-gap.svg. {geo}.\n"
           f"       Envelope 160x160 at (48,48), margins 48 (6u). Grass above, dirt below. -->")
    title = f"webcraft split globe, {v['label']}"
    base = f"/tmp/webcraft-site/logo/{v['name']}"
    write_svg(base + ".svg", green, brown, title, cmt)
    write_svg(base + "-white.svg", green, brown, title, cmt, white=True)
    print(v["name"], "ring:", {k: round(x, 2) for k, x in r.items()},
          "mer:", {k: round(x, 2) for k, x in m.items()} if m else None)
