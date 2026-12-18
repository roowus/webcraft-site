#!/usr/bin/env python3
"""Measurement-gated QA for the webcraft logo marks.

Rasterizes each SVG to 1024 px through the logo-creation skill's export.sh
renderer (inkscape here), then measures the pixels:

  1. content bbox aspect ratio        must be 1.000 within 1%
  2. bbox centred in canvas           |left-right| and |top-bottom| within 1% of canvas
  3. minimum margin                   >= 8% of canvas on every side
  4. traffic dots / dot holes         three, circle-like, pixel-measured diameters
                                      consistent within 3%
  5. edge clipping                    zero ink on the outermost row/column

Usage:  measure_logo.py <svg> [<svg> ...]
Exit code 0 only if every mark passes every gate.
"""

import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage

SKILL_EXPORT = Path.home() / "orca/projects/webcraft/.claude/skills/logo-creation/scripts/export.sh"
RASTER_SIZE = 1024
BBOX_TOL = 0.01        # 1% for aspect and centering
MIN_MARGIN = 0.08      # 8% of canvas
DOT_SPREAD_TOL = 0.03  # 3% spread across the three measured dot diameters
DOT_FILL_LO, DOT_FILL_HI = 0.70, 0.86  # a disc fills ~pi/4 = 0.785 of its bbox
DOT_SIZE_LO, DOT_SIZE_HI = 0.015, 0.25  # dot bbox side as fraction of canvas


def rasterize(svg: Path, workdir: Path) -> np.ndarray:
    out = workdir / f"r-{svg.stem}"
    subprocess.run(
        ["bash", str(SKILL_EXPORT), str(svg), str(out)],
        check=True, capture_output=True, text=True,
    )
    png = out / f"logo-{RASTER_SIZE}.png"
    if not png.exists():
        raise FileNotFoundError(f"renderer produced no {png.name}")
    img = Image.open(png).convert("RGBA")
    if img.size != (RASTER_SIZE, RASTER_SIZE):
        raise ValueError(f"{png} is {img.size}, expected {RASTER_SIZE}x{RASTER_SIZE}")
    return np.asarray(img)


def circle_like(w: int, h: int, area: int) -> bool:
    frac = RASTER_SIZE
    if not (DOT_SIZE_LO * frac <= w <= DOT_SIZE_HI * frac):
        return False
    if not (DOT_SIZE_LO * frac <= h <= DOT_SIZE_HI * frac):
        return False
    if not (0.8 <= w / h <= 1.25):
        return False
    return DOT_FILL_LO <= area / (w * h) <= DOT_FILL_HI


def find_dots(mask: np.ndarray) -> tuple[str, list[int]]:
    """Return ('ink'|'hole', [measured dot diameters in px])."""
    lbl, n = ndimage.label(mask)
    ink_dots = []
    for sl in ndimage.find_objects(lbl):
        h = sl[0].stop - sl[0].start
        w = sl[1].stop - sl[1].start
        area = int((lbl[sl] > 0).sum())
        if circle_like(w, h, area):
            ink_dots.append((w + h) // 2)
    if len(ink_dots) >= 3:
        return "ink", sorted(ink_dots, reverse=True)[:3]

    # no ink dots: look for circular holes — background regions not connected
    # to the canvas border
    bg = ~mask
    border_lbl, _ = ndimage.label(bg)
    border_ids = set(np.unique(np.concatenate([
        border_lbl[0, :], border_lbl[-1, :], border_lbl[:, 0], border_lbl[:, -1]])))
    holes = []
    for i, sl in enumerate(ndimage.find_objects(border_lbl), start=1):
        if i in border_ids or sl is None:
            continue
        h = sl[0].stop - sl[0].start
        w = sl[1].stop - sl[1].start
        area = int((border_lbl[sl] == i).sum())
        if circle_like(w, h, area):
            holes.append((w + h) // 2)
    return "hole", sorted(holes, reverse=True)[:3]


def measure(svg: Path) -> tuple[bool, dict, str]:
    report: dict[str, object] = {}
    ok = True
    lines: list[str] = []

    def check(name: str, passed: bool, detail: str) -> None:
        nonlocal ok
        ok = ok and passed
        lines.append(f"    {'PASS' if passed else 'FAIL'}  {name}: {detail}")

    with tempfile.TemporaryDirectory() as tmp:
        rgba = rasterize(svg, Path(tmp))
    alpha = rgba[:, :, 3]
    ink = alpha >= 128
    n = ink.shape[0]

    ys, xs = np.nonzero(ink)
    if len(xs) == 0:
        check("content present", False, "no ink found")
        return False, report, "\n".join(lines)
    x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max()
    bw, bh = int(x1 - x0 + 1), int(y1 - y0 + 1)
    report["bbox"] = (int(x0), int(y0), int(x1), int(y1))
    report["bbox_size"] = (bw, bh)

    aspect = bw / bh
    report["aspect"] = round(aspect, 4)
    check(
        "aspect ratio 1:1",
        abs(aspect - 1.0) <= BBOX_TOL,
        f"{aspect:.4f} (bbox {bw}x{bh} px, tolerance 1%)",
    )

    ml, mr = int(x0), int(n - 1 - x1)
    mt, mb = int(y0), int(n - 1 - y1)
    report["margins_lr"] = (ml, mr)
    report["margins_tb"] = (mt, mb)
    check(
        "horizontally centred",
        abs(ml - mr) <= BBOX_TOL * n,
        f"left {ml} px, right {mr} px (diff {abs(ml - mr)} px, tol {BBOX_TOL * n:.0f} px)",
    )
    check(
        "vertically centred",
        abs(mt - mb) <= BBOX_TOL * n,
        f"top {mt} px, bottom {mb} px (diff {abs(mt - mb)} px, tol {BBOX_TOL * n:.0f} px)",
    )
    min_margin = min(ml, mr, mt, mb)
    report["min_margin"] = min_margin
    check(
        "min margin >= 8%",
        min_margin >= MIN_MARGIN * n,
        f"{min_margin} px = {min_margin / n:.2%} of canvas",
    )

    edges = {
        "top row": alpha[0, :], "bottom row": alpha[-1, :],
        "left column": alpha[:, 0], "right column": alpha[:, -1],
    }
    clipped = [k for k, v in edges.items() if (v >= 8).any()]
    report["clipped"] = clipped
    check("nothing clipped at edges", not clipped,
          "clean on all four outer rows/columns" if not clipped else f"ink on {', '.join(clipped)}")

    kind, dots = find_dots(ink)
    report["dots_kind"] = kind
    report["dot_diameters_px"] = dots
    nominal = 16 / 256 * RASTER_SIZE
    if len(dots) == 3:
        spread = (max(dots) - min(dots)) / (sum(dots) / 3)
        report["dot_spread"] = round(spread, 4)
        check(
            f"three {kind} dots, consistent diameters",
            spread <= DOT_SPREAD_TOL,
            f"{dots} px (nominal {nominal:.0f} px, spread {spread:.2%}, tol {DOT_SPREAD_TOL:.0%})",
        )
    else:
        check("three dots", False,
              f"found {len(dots)} {kind} dot(s) {dots}, expected 3")

    lines.insert(0, f"  {svg.name}")
    return ok, report, "\n".join(lines)


def main() -> int:
    svgs = [Path(a) for a in sys.argv[1:]]
    if not svgs:
        print(__doc__)
        return 2
    all_ok = True
    print(f"measuring {len(svgs)} mark(s) at {RASTER_SIZE} px via export.sh renderer\n")
    for svg in svgs:
        ok, report, text = measure(svg)
        print(text)
        summary = {k: report[k] for k in (
            "aspect", "margins_lr", "margins_tb", "min_margin",
            "dots_kind", "dot_diameters_px") if k in report}
        print(f"    -> {'PASS' if ok else 'FAIL'}  {summary}\n")
        all_ok = all_ok and ok
    print("ALL GATES PASS" if all_ok else "GATE FAILURE")
    return 0 if all_ok else 1


if __name__ == "__main__":
    sys.exit(main())
