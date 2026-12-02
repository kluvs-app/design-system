"""Export every Kluvs icon listed in docs/icons.md to assets/icons/.

Usage:
    python3 scripts/export-icons.py

For each registry row (a table row whose first cell is `ic_<name>`):
  1. Downloads the Material Symbols Outlined glyph at tokens.json → iconography
     (weight, grade, optical size), filled or outlined per the row's Fill column.
  2. Applies the row's transform, if any (`rotate 90`, clockwise). `mirror` is a
     right-to-left flag for clients, not a transform, and is ignored here.
  3. Writes assets/icons/<name>.svg: one 24px path in the 0 -960 960 960 viewBox,
     filled with currentColor.

Files in assets/icons/ that the registry doesn't list are reported, not deleted.

Standard library only; needs network access to fonts.gstatic.com.
"""
import json
import re
import sys
import urllib.request
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
REGISTRY = REPO / "docs" / "icons.md"
OUT = REPO / "assets" / "icons"
URL = "https://fonts.gstatic.com/s/i/short-term/release/materialsymbolsoutlined/{symbol}/{style}/24px.svg"
TEMPLATE = ('<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" '
            'viewBox="0 -960 960 960" fill="currentColor"><path d="{d}"/></svg>\n')


def settings():
    icon = json.loads((REPO / "tokens.json").read_text())["iconography"]
    weight = icon["weight"]["$value"]
    grade = icon["grade"]["$value"]
    size = icon["optical-size"]["$value"]
    # The download URL serves grade 0 at optical size 24; anything else needs a new source.
    if grade != 0 or size != "24px":
        sys.exit(f"tokens.json iconography asks for grade {grade}, optical size {size}; "
                 "this script only exports grade 0 at 24px.")
    return weight


def registry():
    rows = []
    for line in REGISTRY.read_text().splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 4 or not re.fullmatch(r"`ic_[a-z0-9_]+`", cells[0]):
            continue
        name, symbol, fill, transform = (c.strip("`") for c in cells[:4])
        if fill not in ("filled", "outlined"):
            sys.exit(f"{name}: Fill must be 'filled' or 'outlined', not '{fill}'.")
        rows.append((name, symbol, fill, transform))
    return rows


def download(symbol, weight, filled):
    style = f"wght{weight}" + ("fill1" if filled else "")
    with urllib.request.urlopen(URL.format(symbol=symbol, style=style), timeout=30) as r:
        svg = r.read().decode()
    paths = re.findall(r'\sd="([^"]+)"', svg)
    if len(paths) != 1:
        sys.exit(f"{symbol}: expected one path, found {len(paths)}.")
    return paths[0]


def subpaths(d):
    """Absolute vertex lists for a path made only of straight segments."""
    if re.search(r"[^MmLlHhVvZz0-9.\-\s,]", d):
        sys.exit("rotate 90 only supports straight-line paths (M, L, H, V, Z).")
    tokens = re.findall(r"[MmLlHhVvZz]|-?(?:\d+\.?\d*|\.\d+)", d)
    out, cur, x, y, cmd, i = [], None, 0.0, 0.0, None, 0
    while i < len(tokens):
        if tokens[i].isalpha():
            cmd = tokens[i]
            i += 1
            if cmd in "Zz":
                if cur:
                    out.append(cur)
                    x, y = cur[0]
                cur = None
                continue
        rel = cmd.islower()
        op = cmd.upper()
        if op == "H":
            x = float(tokens[i]) + (x if rel else 0)
            i += 1
        elif op == "V":
            y = float(tokens[i]) + (y if rel else 0)
            i += 1
        else:
            nx, ny = float(tokens[i]), float(tokens[i + 1])
            i += 2
            x, y = (x + nx, y + ny) if rel else (nx, ny)
        if op == "M":
            cur = [(x, y)]
            cmd = "l" if rel else "L"
        else:
            cur.append((x, y))
    return [s for s in out if len(s) > 2]  # drops Material's zero-area "M480-480Z"


def num(n):
    return f"{n:.2f}".rstrip("0").rstrip(".")


def rotate_90(d):
    """Turn the glyph 90° clockwise about the centre of the 0 -960 960 960 box."""
    def turn(p):
        x, y = p
        return -y, x - 960
    return "".join(
        "M" + " ".join(f"{num(a)} {num(b)}" for a, b in map(turn, shape)) + "Z"
        for shape in subpaths(d)
    )


def main():
    weight = settings()
    OUT.mkdir(parents=True, exist_ok=True)
    listed = set()
    written = unchanged = 0
    for name, symbol, fill, transform in registry():
        listed.add(f"{name}.svg")
        d = download(symbol, weight, fill == "filled")
        if transform == "rotate 90":
            d = rotate_90(d)
        elif transform not in ("", "mirror"):
            sys.exit(f"{name}: unknown transform '{transform}'.")
        svg = TEMPLATE.format(d=d)
        target = OUT / f"{name}.svg"
        if target.exists() and target.read_text() == svg:
            unchanged += 1
            continue
        print(f"{'updated ' if target.exists() else 'added   '} {name}.svg  ({symbol}, {fill}"
              f"{', ' + transform if transform else ''})")
        target.write_text(svg)
        written += 1
    for extra in sorted(p.name for p in OUT.glob("*.svg") if p.name not in listed):
        print(f"unlisted {extra} (not in docs/icons.md)")
    print(f"\n{written} written, {unchanged} unchanged")


if __name__ == "__main__":
    main()
