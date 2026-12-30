"""Review and export Member Card plates (see docs/illustrations.md § Member Card plates).

Usage:
    python3 scripts/export-plate.py --review <name> <label>=<draft> [<label>=<draft> ...]
    python3 scripts/export-plate.py <source image> <name>

--review writes KLUVS/temp/illustrations/<name>/in-card.html: each draft whole, then inside the
landscape and portrait cards, with a long name and a book and with a short name and no book.
Nothing is written to the repo. The card's styles come from preview/screens-member-card.html.

Without it, writes assets/illustrations/<name>.png:
  1. Trims the 4:3 drawing to the landscape card's shape.
  2. Matches its tones to the four inks, keeping the edges of the lines smooth.
  3. Stores it with a fixed palette: the inks and the blends between them, nothing else.

Needs Pillow and NumPy, kept in a virtualenv at KLUVS/temp/illustrations/.venv
(see docs/illustrations.md § Generating an illustration). Run it with that Python:
    ../temp/illustrations/.venv/bin/python scripts/export-plate.py <source> <name>
"""
import html
import json
import os
import sys
from pathlib import Path

import numpy as np
from PIL import Image

REPO = Path(__file__).resolve().parent.parent
MOCK = REPO / "preview" / "screens-member-card.html"

DRAFT = (1200, 896)          # the size drafts are drawn at; the boxes below are in its pixels
TRIM = (10, 18, 1180, 868)   # the landscape card's part of a draft: left, top, right, bottom
SLICE = 618                  # width of the portrait card's slice, from the trim's right edge
SIZE = (1755, 1275)          # exported PNG

LUMA = np.array([.299, .587, .114])


def ink(tokens, path):
    node = tokens
    for key in path.split("."):
        node = node[key]
    h = node["$value"].lstrip("#")
    return np.array([int(h[i:i + 2], 16) for i in (0, 2, 4)], float)


def check_shape(path):
    with Image.open(path) as im:
        size = im.size
    if abs(size[0] / size[1] - DRAFT[0] / DRAFT[1]) > .01:
        sys.exit(f"{path}: plates are drawn 4:3, this is {size[0]}x{size[1]}")
    return size[0] / DRAFT[0]


def export(src, name):
    scale = check_shape(src)
    tokens = json.loads((REPO / "tokens.json").read_text())
    bg = ink(tokens, "color.warm-dark.base")
    main_ink = ink(tokens, "color.foreground-warm.primary")
    soft = ink(tokens, "color.foreground-warm.tertiary")
    accent = ink(tokens, "color.brand.secondary")

    im = Image.open(src).convert("RGB").crop(tuple(round(v * scale) for v in TRIM))
    px = np.asarray(im.resize(SIZE, Image.LANCZOS)).astype(float)

    # Where this drawing's own dark and light tones peak, mapped onto the inks.
    luma = (px * LUMA).sum(-1)
    hist = np.histogram(luma, 256, (0, 256))[0]
    soft_luma = (soft * LUMA).sum()
    knots = [hist[:60].argmax() + 10, soft_luma - 16, soft_luma + 10, 180 + hist[180:].argmax() - 14]
    out = np.stack([np.interp(luma, knots, [bg[c], soft[c], soft[c], main_ink[c]]) for c in range(3)], -1)
    green = np.clip((px[..., 1] - px[..., 0] - 15) / 40, 0, 1)[..., None]
    out = out * (1 - green) + accent * green

    # A fixed palette: an automatic one drops the accent when its area is small.
    blend = lambda a, b, n: [a + (b - a) * i / n for i in range(n)]
    palette = np.array(blend(bg, soft, 20) + blend(soft, main_ink, 20) + [main_ink] + blend(accent, bg, 8)
                       + blend(accent, main_ink, 8) + blend(accent, soft, 6)).round()
    palette = np.vstack([palette, np.repeat(palette[:1], 256 - len(palette), 0)]).astype(np.uint8)
    holder = Image.new("P", (1, 1))
    holder.putpalette(palette.flatten().tolist())
    png = Image.fromarray(out.round().astype(np.uint8)).quantize(palette=holder, dither=Image.Dither.NONE)

    path = REPO / "assets" / "illustrations" / f"{name}.png"
    png.save(path, optimize=True)
    share = (np.asarray(png.convert("RGB")) == accent).all(-1).mean()
    print(f"{path.relative_to(REPO)}: {SIZE[0]}x{SIZE[1]}, {path.stat().st_size // 1024} KB, accent {share:.1%}")


def review(name, drafts):
    page = REPO.parent / "temp" / "illustrations" / name / "in-card.html"
    page.parent.mkdir(parents=True, exist_ok=True)
    rel = lambda p: html.escape(os.path.relpath(Path(p).resolve(), page.parent))
    asset = lambda p: rel(REPO / "assets" / p)
    mock = MOCK.read_text()
    css = mock[mock.index("<style>") + len("<style>"):mock.index("</style>")]

    left, top, right, bottom = TRIM
    boxes = {"land": (left, top, right - left, bottom - top), "port": (right - SLICE, top, SLICE, bottom - top)}
    book = f"""<div class="now"><div class="kluvs-book-cover kluvs-book-cover--sm"><img src="{asset('showcase/book-covers/cover-quixote.png')}" alt=""></div>
      <div><span class="kluvs-eyebrow">Now reading</span><div class="t">Don Quixote</div><div class="a">Miguel de Cervantes</div></div></div>"""

    def card(shape, img, who, avatar, reading):
        return f"""<div class="fit {shape}"><div class="mcard">
      <svg class="plate" viewBox="{' '.join(map(str, boxes[shape]))}" preserveAspectRatio="xMidYMid slice"><image href="{img}" width="{DRAFT[0]}" height="{DRAFT[1]}"/></svg>
      <div class="panel{'' if reading else ' nobook'}"><div class="id"><img class="ava" src="{asset(f'showcase/avatars/avatar-{avatar}.png')}" alt="">
      <div class="names"><div class="name">{who}</div><div class="handle">@{who.lower().replace(' ', '-')}</div></div></div>
      {book if reading else ''}<img class="mark" src="{asset('kluvs-mark.svg')}" alt=""></div></div></div>"""

    columns = ""
    for label, path in drafts:
        check_shape(path)
        img = f"{rel(path)}?v={int(Path(path).stat().st_mtime)}"
        cards = "".join(card(shape, img, *who) for shape in boxes
                        for who in (("Sherlock Holmes", "sherlock", True), ("Socrates", "socrates", False)))
        columns += f'<div class="draft"><div class="label">{html.escape(label)}</div><img class="raw" src="{img}" alt="">{cards}</div>'

    page.write_text(f"""<!doctype html>
<meta charset="utf-8">
<title>{html.escape(name)} · in the Member Card</title>
<link rel="stylesheet" href="{rel(REPO / 'colors_and_type.css')}">
<style>{css}
  html,body{{background:#313338}} body{{display:flex;gap:28px;padding:24px}}
  .draft{{display:flex;flex-direction:column;gap:20px;width:380px;flex-shrink:0}}
  .draft .label{{color:#F2F3F5;font-size:13px;text-transform:none;letter-spacing:0}}
  .draft .fit.land{{--z:1}} .raw{{width:380px;display:block}}
</style>
{columns}
""")
    print(f"review: {page}")


def main():
    args = sys.argv[1:]
    if len(args) >= 3 and args[0] == "--review" and all("=" in a for a in args[2:]):
        review(args[1], [a.split("=", 1) for a in args[2:]])
    elif len(args) == 2 and not args[0].startswith("--"):
        export(*args)
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
