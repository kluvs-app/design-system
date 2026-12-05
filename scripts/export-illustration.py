"""Export a generated woodcut draft as the committed illustration PNG.

Usage:
    python3 scripts/export-illustration.py [--loose-strokes] <source image> <name>

Writes assets/illustrations/<name>.png (see docs/illustrations.md § Format and layout):
  1. Snaps every pixel to the nearest palette color.
  2. Keeps background-colored pixels inside the subject (the carved lines and a thin
     outline) and makes the background outside the subject transparent.
  3. Downsamples to component.illustration.export-size and stores it as a small
     indexed PNG.
  4. Writes KLUVS/temp/illustrations/<name>/preview.html, showing the PNG on both
     surfaces with a heading, body and button, for review before committing.

--loose-strokes is for scenes with a hatched floor or other loose strokes around the
subject. Thin strokes outside the solid subject are treated as lines rather than part of
it: the gaps between them become transparent and they print in soft ink (cream would
vanish on the light surface). The area spanned by the accent is always kept solid, so a
thin part of the focal object (a ladder's back rail) isn't mistaken for a loose stroke.
Don't use it on heavily carved subjects: the slivers between grain lines would count as
loose strokes too.

--cover --crop=<left>,<top>,<right>,<bottom> is for the book cover fallback (no-cover; see
docs/illustrations.md § Book cover fallback). The crop is the cover's face in source pixels,
2:3. Instead of the steps above it:
  1. Snaps every pixel to the palette and keeps the background (no transparency).
  2. Stamps the mark from assets/kluvs-mark.svg in woodcut inks, at the position, size and
     rotation the Corner gives it (component.book-cover.corner).
  3. Writes assets/illustrations/<name>-dark.png and <name>-light.png at
     component.book-cover.no-cover.export-size; light reprints the wood in
     component.book-cover.no-cover.light-surface.wood.
  4. Writes assets/book-cover-corner.svg from the same geometry, so the Corner's mark always
     covers the stamped one.
  5. Writes KLUVS/temp/illustrations/<name>/preview.html: both PNGs at every cover size, with
     and without the Corner, on both surfaces.

Needs Pillow and NumPy, kept in a virtualenv at KLUVS/temp/illustrations/.venv
(see docs/illustrations.md § Generating an illustration). Run it with that Python:
    ../temp/illustrations/.venv/bin/python scripts/export-illustration.py <source> <name>
"""
import json
import os
import re
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

REPO = Path(__file__).resolve().parent.parent

CLOSE = 15   # px at 1024: fills carved lines, leaves open areas (between posts...) as background
OUTLINE = 9  # px at 1024: width of the outline kept around the subject
THIN = 7     # px at 1024, --loose-strokes: strokes thinner than this are loose
HULL = 91    # px at 1024, --loose-strokes: closes the accent's parts into one protected area


def token(tokens, path):
    node = tokens
    for key in path.split("."):
        node = node[key]
    return node["$value"]


def rgb(hex_value):
    h = hex_value.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def main():
    args = sys.argv[1:]
    loose_strokes = "--loose-strokes" in args
    cover = "--cover" in args
    crop = next((a.removeprefix("--crop=") for a in args if a.startswith("--crop=")), None)
    args = [a for a in args if not a.startswith("--")]
    if len(args) != 2 or cover != bool(crop) or (cover and loose_strokes):
        sys.exit(__doc__)
    src, name = args

    tokens = json.loads((REPO / "tokens.json").read_text())
    if cover:
        export_cover(src, name, tuple(int(v) for v in crop.split(",")), tokens)
        return
    palette = [
        rgb(token(tokens, "color.warm-dark.base")),            # background
        rgb(token(tokens, "color.foreground-warm.primary")),   # ink
        rgb(token(tokens, "color.foreground-warm.tertiary")),  # soft ink
        rgb(token(tokens, "color.brand.secondary")),           # accent
    ]
    size = int(token(tokens, "component.illustration.export-size").removesuffix("px"))

    img = Image.open(src).convert("RGB")
    scale = img.width / 1024
    img = img.filter(ImageFilter.MedianFilter(3))
    px = np.asarray(img).astype(np.int32)
    cols = np.array(palette)
    idx = ((px[:, :, None, :] - cols[None, None, :, :]) ** 2).sum(-1).argmin(-1)

    background = idx == 0
    odd = lambda n: max(3, int(n * scale) | 1)
    subject = Image.fromarray(np.where(background, 0, 255).astype(np.uint8))
    if loose_strokes:
        fg = np.asarray(subject)
        solid = subject.filter(ImageFilter.MinFilter(odd(THIN))).filter(ImageFilter.MaxFilter(odd(THIN)))
        accent = Image.fromarray(np.where(idx == 3, 255, 0).astype(np.uint8))
        hull = accent.filter(ImageFilter.MaxFilter(odd(HULL))).filter(ImageFilter.MinFilter(odd(HULL)))
        subject = Image.fromarray(np.maximum(np.asarray(solid), np.asarray(hull) & fg))
    subject = subject.filter(ImageFilter.MaxFilter(odd(CLOSE))).filter(ImageFilter.MinFilter(odd(CLOSE)))
    subject = subject.filter(ImageFilter.MaxFilter(odd(OUTLINE)))
    inside = np.asarray(subject) > 0
    if loose_strokes:
        idx = np.where(~background & ~inside & (idx == 1), 2, idx)

    rgba = np.zeros((*idx.shape, 4), np.uint8)
    rgba[..., :3] = cols[idx]
    rgba[..., 3] = np.where(background & ~inside, 0, 255)

    im = Image.fromarray(rgba)
    # Premultiplied resize, so transparent pixels don't bleed their color into the edges.
    im = im.convert("RGBa").resize((size, size), Image.LANCZOS).convert("RGBA")
    im = im.quantize(colors=64, method=Image.Quantize.FASTOCTREE, dither=Image.Dither.NONE)

    out = REPO / "assets" / "illustrations" / f"{name}.png"
    out.parent.mkdir(parents=True, exist_ok=True)
    im.save(out, optimize=True)
    print(f"{out.relative_to(REPO)}: {size}x{size}, {out.stat().st_size // 1024} KB")

    preview = write_preview(out, name, token(tokens, "component.illustration.size.mobile"),
                            token(tokens, "component.illustration.gap"))
    print(f"preview: {preview}")


def write_preview(png, name, size, gap):
    """Writes KLUVS/temp/illustrations/<name>/preview.html: the PNG on both surfaces, as a
    screen would show it. Never committed; the drafts folder sits outside every repo."""
    page = REPO.parent / "temp" / "illustrations" / name / "preview.html"
    page.parent.mkdir(parents=True, exist_ok=True)
    rel = lambda p: os.path.relpath(p, page.parent)
    img = f"{rel(png)}?v={int(png.stat().st_mtime)}"
    screen = f"""
    <section class="screen"{{attr}}>
      <img src="{img}" alt="" width="{size.removesuffix('px')}">
      <h1 class="kluvs-empty-heading">A heading for this screen</h1>
      <p class="kluvs-empty-body">One or two lines of body copy, set as real text below the illustration.</p>
      <button class="cta">Primary action</button>
    </section>"""
    page.write_text(f"""<!doctype html>
<meta charset="utf-8">
<title>{name} · preview</title>
<link rel="stylesheet" href="{rel(REPO / 'colors_and_type.css')}">
<style>
  body {{ margin: 0; display: flex; min-height: 100vh; }}
  .screen {{ flex: 1; display: flex; flex-direction: column; align-items: center; justify-content: center;
            gap: 10px; padding: 48px; text-align: center; background: var(--kluvs-warm-dark-base); }}
  .screen[data-surface="light"] {{ background: var(--kluvs-surface-light); }}
  .screen img {{ margin-bottom: calc({gap} - 10px); }}
  .cta {{ margin-top: 6px; height: 48px; padding: 0 24px; border: 0; border-radius: var(--kluvs-radius-btn);
         background: var(--kluvs-primary); color: var(--kluvs-on-primary); font: 500 14px/1 var(--kluvs-font-sans); }}
</style>
{screen.format(attr="")}
{screen.format(attr=' data-surface="light"')}
""")
    return page


SS = 4                  # --cover: supersampling for the stamped mark
CARVE = (26, 12)        # --cover: carved line widths of the stamp, in mark units (outline, hexagons)


def mark_shapes():
    """The mark's outline polygon, its three hexagons, its stroke width and the centroid of
    the hexagons' centers, read from assets/kluvs-mark.svg."""
    svg = (REPO / "assets" / "kluvs-mark.svg").read_text()
    stroke = float(re.search(r'stroke-width="([\d.]+)"', svg).group(1))
    outline, hexes = None, []
    for attrs in re.findall(r"<polygon([^>]*)>", svg):
        pts = [tuple(map(float, p.split(","))) for p in re.search(r'points="([^"]+)"', attrs).group(1).split()]
        if 'fill="none"' in attrs:
            outline = pts
        else:
            hexes.append(pts)
    centers = [np.mean(h, axis=0) for h in hexes]
    return outline, hexes, stroke, tuple(np.mean(centers, axis=0))


def corner_geometry(tokens):
    """Where the Corner puts the mark, in cover-width units (the cover is 1 wide, 1.5 tall):
    the largest mark that fits the triangle with the inset on all three sides, its centroid
    on the corner's diagonal."""
    pct = lambda path: float(token(tokens, path).removesuffix("%")) / 100
    size, inset = pct("component.book-cover.corner.size"), pct("component.book-cover.corner.inset")
    rot = float(token(tokens, "component.book-cover.corner.mark-rotation").removesuffix("deg"))
    outline, hexes, stroke, c0 = mark_shapes()
    r = np.radians(rot)
    turn = lambda x, y: ((x - c0[0]) * np.cos(r) - (y - c0[1]) * np.sin(r),
                         (x - c0[0]) * np.sin(r) + (y - c0[1]) * np.cos(r))
    u = [turn(*p) for p in outline]
    half = stroke / 2
    side = max(max(dx for dx, _ in u) + half, half - min(dy for _, dy in u))  # reach to top and right
    diag = max(dy - dx for dx, dy in u) + 2 * half                             # reach toward the hypotenuse
    scale = (size - 3 * inset) / (2 * side + diag)
    t = inset + side * scale
    return dict(size=size, rot=rot, scale=scale, cx=1 - t, cy=t, c0=c0,
                outline=outline, hexes=hexes, stroke=stroke, turn=turn)


def write_corner_svg(g, tokens):
    """assets/book-cover-corner.svg: the triangle in a 100x100 box (the Corner's own square)
    and the mark, filled with currentColor so clients set it to their background role."""
    s = g["size"]
    lx, ly, ls = (g["cx"] - (1 - s)) / s * 100, g["cy"] / s * 100, g["scale"] / s * 100
    pts = lambda poly: " ".join(f"{x:g},{y:g}" for x, y in poly)
    out = REPO / "assets" / "book-cover-corner.svg"
    out.write_text(f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" role="img" aria-label="Read with Kluvs">
  <!-- Written by scripts/export-illustration.py --cover from component.book-cover.corner. Don't edit by hand. -->
  <polygon points="0,0 100,0 100,100" fill="{token(tokens, 'component.book-cover.corner.background')}"/>
  <g transform="translate({lx:.3f},{ly:.3f}) rotate({g['rot']:g}) scale({ls:.5f}) translate({-g['c0'][0]:.3f},{-g['c0'][1]:.3f})" fill="currentColor" stroke="currentColor" stroke-width="{g['stroke']:g}" stroke-linejoin="round">
    <polygon fill="none" points="{pts(g['outline'])}"/>
{chr(10).join(f'    <polygon stroke="none" points="{pts(h)}"/>' for h in g['hexes'])}
  </g>
</svg>
""")
    return out


def export_cover(src, name, crop, tokens):
    left, top, right, bottom = crop
    if abs((bottom - top) / (right - left) - 1.5) > 0.01:
        sys.exit(f"--crop must be 2:3 (width:height); got {right - left}x{bottom - top}")
    lines = rgb(token(tokens, "color.warm-dark.base"))
    wood = rgb(token(tokens, "color.foreground-warm.primary"))
    soft = rgb(token(tokens, "color.foreground-warm.tertiary"))
    surfaces = {"dark": [lines, wood, soft],
                "light": [lines, rgb(token(tokens, "component.book-cover.no-cover.light-surface.wood")), soft]}
    size = tuple(int(token(tokens, f"component.book-cover.no-cover.export-size.{k}").removesuffix("px"))
                 for k in ("width", "height"))

    img = Image.open(src).convert("RGB").filter(ImageFilter.MedianFilter(3)).crop(crop)
    px = np.asarray(img).astype(np.int32)
    cols = np.array(surfaces["dark"])
    idx = ((px[:, :, None, :] - cols[None, None, :, :]) ** 2).sum(-1).argmin(-1).astype(np.uint8)
    big = Image.fromarray(idx).resize((img.width * SS, img.height * SS), Image.NEAREST)

    g = corner_geometry(tokens)
    unit = big.width
    to_px = lambda poly: [((g["cx"] + dx * g["scale"]) * unit, (g["cy"] + dy * g["scale"]) * unit)
                          for dx, dy in (g["turn"](*p) for p in poly)]
    draw = ImageDraw.Draw(big)
    for poly, width in [(g["outline"], CARVE[0])] + [(h, CARVE[1]) for h in g["hexes"]]:
        p = to_px(poly)
        draw.polygon(p, fill=2)
        draw.line(p + p[:1], fill=0, width=max(1, round(width * g["scale"] * unit)), joint="curve")
    idx = np.asarray(big)

    written = []
    for surface, colors in surfaces.items():
        im = Image.fromarray(np.array(colors, np.uint8)[idx]).resize(size, Image.LANCZOS)
        im = im.quantize(colors=64, method=Image.Quantize.FASTOCTREE, dither=Image.Dither.NONE)
        out = REPO / "assets" / "illustrations" / f"{name}-{surface}.png"
        out.parent.mkdir(parents=True, exist_ok=True)
        im.save(out, optimize=True)
        written.append(out)
        print(f"{out.relative_to(REPO)}: {size[0]}x{size[1]}, {out.stat().st_size // 1024} KB")
    svg = write_corner_svg(g, tokens)
    print(f"{svg.relative_to(REPO)}")
    print(f"preview: {write_cover_preview(name, written, svg, tokens)}")


def write_cover_preview(name, pngs, svg, tokens):
    """KLUVS/temp/illustrations/<name>/preview.html: the no-cover at every cover size, alone
    and with the Corner, next to a plain stand-in cover, on both surfaces."""
    page = REPO.parent / "temp" / "illustrations" / name / "preview.html"
    page.parent.mkdir(parents=True, exist_ok=True)
    rel = lambda p: os.path.relpath(p, page.parent)
    sizes = [int(tokens["component"]["book-cover"]["sizes"][k]["width"].removesuffix("px"))
             for k in ("sm", "md", "lg")]
    corner = svg.read_text().split("-->", 1)[1].rsplit("</svg>", 1)[0]
    corner = f'<svg class="corner" viewBox="0 0 100 100">{corner}</svg>'
    def cover(w, bg, with_corner):
        return f'<div class="cover" style="width:{w}px;height:{w * 3 // 2}px;{bg}">{corner if with_corner else ""}</div>'
    def surface(attr, png):
        bg = f"background-image:url({rel(png)}?v={int(png.stat().st_mtime)})"
        rows = [("no-cover", bg, False), ("no-cover + Corner", bg, True),
                ("stand-in cover + Corner", "background:#2F4A5C", True)]
        return f'<section{attr}>' + "".join(
            f'<h3>{label}</h3><div class="row">' + "".join(cover(w, b, c) for w in sizes) + "</div>"
            for label, b, c in rows) + "</section>"
    page.write_text(f"""<!doctype html>
<meta charset="utf-8">
<title>{name} · preview</title>
<link rel="stylesheet" href="{rel(REPO / 'colors_and_type.css')}">
<style>
  body {{ margin: 0; display: flex; min-height: 100vh; font-family: var(--kluvs-font-sans); }}
  section {{ flex: 1; padding: 32px 48px; background: var(--kluvs-warm-dark-base); color: var(--kluvs-warm-fg-primary); }}
  section[data-surface="light"] {{ background: var(--kluvs-surface-light); color: var(--kluvs-warm-dark-base); }}
  h3 {{ font: 500 12px/1 var(--kluvs-font-sans); opacity: .7; margin: 24px 0 12px; }}
  .row {{ display: flex; gap: 24px; align-items: flex-end; }}
  .cover {{ position: relative; background-size: cover; border-radius: var(--kluvs-radius-sm); overflow: hidden; }}
  .corner {{ position: absolute; top: 0; right: 0; width: {token(tokens, 'component.book-cover.corner.size')}; height: auto;
            color: var(--kluvs-warm-dark-base); }}
  section[data-surface="light"] .corner {{ color: var(--kluvs-surface-light); }}
</style>
{surface('', pngs[0])}
{surface(' data-surface="light"', pngs[1])}
""")
    return page


if __name__ == "__main__":
    main()
