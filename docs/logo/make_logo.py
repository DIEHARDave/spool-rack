"""Generate the Spool Rack logo: mark and lockups, light and dark.

Usage: python make_logo.py Poppins-Bold.ttf OUTPUT_DIR

The mark is a filament rack with two shelves and two lanes, each holding a
spool seen face on (slate flange, the coil through four windows, the bore),
in four filament colors: the printer columns and lanes of the Rack tab.

Same drawing style as the Pegboard, PrintWarden, LaneTag and DeltaKit logos:
flat shapes with a dark ink outline, slate blues, one accent color (orange
here, the filament color of the LaneTag spool) and a two-tone Poppins Bold
wordmark converted to outlines. On dark backgrounds the ink outline vanishes,
so the dark variant gives the rack a lighter slate edge.

Small sizes can't hold four spools: the small mark (32-48 px) and the tiny
mark (16 px) are the rack with one big orange spool on a shelf.
favicon.svg switches between the light and dark small mark.
PNG and ICO output needs resvg-py and Pillow (pip install resvg-py pillow).
"""
import io
import math
import sys
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen

FONT, OUT = sys.argv[1], sys.argv[2]

INK = "#1b2632"
SLATE_D = "#243241"
SLATE = "#3a4e63"
SLATE_L = "#53697f"
HOLE = "#141c25"
ORANGE, ORANGE_D, ORANGE_L = "#f28a1e", "#c9650f", "#f7b267"
BLUE, BLUE_D = "#2f8fe0", "#1d6fb8"
GREEN, GREEN_D = "#21a663", "#16804b"
PURPLE, PURPLE_D = "#8e5bd8", "#6a3fb0"
LIGHT = "#eef2f6"
MARK_VIEW = (30, 30, 340, 340)
SW = 8


def f(v):
    s = f"{v:.2f}".rstrip("0").rstrip(".")
    return "0" if s == "-0" else s


def spool(cx, cy, r, col, col_d, sw, uid):
    """a spool face on: slate flange, the coil through four windows, the bore"""
    o = [f'<circle cx="{f(cx)}" cy="{f(cy)}" r="{f(r)}" fill="{SLATE}" stroke="{INK}" stroke-width="{f(sw)}"/>']
    r1, r2 = r * 0.36, r * 0.8
    for i, mid in enumerate((45, 135, 225, 315)):
        a0, a1 = math.radians(mid - 27), math.radians(mid + 27)
        def p(rr, a): return f"{f(cx + rr * math.cos(a))} {f(cy - rr * math.sin(a))}"
        d = f"M{p(r2, a0)}A{f(r2)} {f(r2)} 0 0 0 {p(r2, a1)}L{p(r1, a1)}A{f(r1)} {f(r1)} 0 0 1 {p(r1, a0)}Z"
        cid = f"{uid}-w{i}"
        o.append(f'<clipPath id="{cid}"><path d="{d}"/></clipPath><path d="{d}" fill="{col}"/>'
                 f'<g clip-path="url(#{cid})" fill="none" stroke="{col_d}" stroke-width="{f(max(2, r * 0.035))}">'
                 f'<circle cx="{f(cx)}" cy="{f(cy)}" r="{f(r*0.5)}"/><circle cx="{f(cx)}" cy="{f(cy)}" r="{f(r*0.64)}"/></g>'
                 f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{f(sw*0.6)}" stroke-linejoin="round"/>')
    o.append(f'<circle cx="{f(cx)}" cy="{f(cy)}" r="{f(r*0.2)}" fill="{HOLE}" stroke="{INK}" stroke-width="{f(sw*0.6)}"/>')
    return "".join(o)


def mark(dark=False, uid="sr"):
    edge = SLATE_L if dark else INK
    o = [f'<g id="spool-rack-mark">',
         f'<rect x="52" y="52" width="296" height="300" rx="20" fill="{SLATE_D}" stroke="{edge}" stroke-width="{SW}"/>']
    for y in (186, 330):
        o.append(f'<rect x="52" y="{y}" width="296" height="20" fill="{SLATE_L}" stroke="{edge}" stroke-width="6"/>')
    o.append(f'<path d="M200 60V186M200 206V330" stroke="{SLATE}" stroke-width="10"/>')
    spools = [((128, 124), ORANGE, ORANGE_D), ((272, 124), BLUE, BLUE_D), ((128, 268), GREEN, GREEN_D), ((272, 268), PURPLE, PURPLE_D)]
    for i, ((cx, cy), c, cd) in enumerate(spools):
        o.append(spool(cx, cy, 60, c, cd, 6, f"{uid}{i}"))
    o.append("</g>")
    return "\n".join(o)


def small_mark(dark=False, tiny=False, uid="srs"):
    edge = SLATE_L if dark else INK
    sw = 16 if tiny else 12
    return "\n".join([
        '<g id="spool-rack-mark-small">',
        f'<rect x="52" y="52" width="296" height="300" rx="24" fill="{SLATE_D}" stroke="{edge}" stroke-width="{sw}"/>',
        f'<rect x="52" y="262" width="296" height="26" fill="{SLATE_L}" stroke="{edge}" stroke-width="{sw * 0.75}"/>',
        spool(200, 162, 96, ORANGE, ORANGE_D, sw, uid),
        "</g>"])


def glyphs(text, x, baseline, size, tracking=-0.01):
    font = TTFont(FONT)
    gs, cmap = font.getGlyphSet(), font.getBestCmap()
    s = size / font["head"].unitsPerEm
    ds, box, pen_x = [], None, x
    for ch in text:
        g = gs[cmap[ord(ch)]]
        sp, bp = SVGPathPen(gs, ntos=lambda v: f(v)), BoundsPen(gs)
        t = (s, 0, 0, -s, pen_x, baseline)
        g.draw(TransformPen(sp, t))
        g.draw(TransformPen(bp, t))
        ds.append(sp.getCommands())
        if bp.bounds:
            b = bp.bounds
            box = b if box is None else (min(box[0], b[0]), min(box[1], b[1]), max(box[2], b[2]), max(box[3], b[3]))
        pen_x += g.width * s + tracking * size
    return "".join(ds), box, pen_x


def wordmark(x, baseline, size, dark):
    d1, b1, x1 = glyphs("Spool", x, baseline, size)
    d2, b2, _ = glyphs("Rack", x1 + size * 0.22, baseline, size)
    box = (b1[0], min(b1[1], b2[1]), b2[2], max(b1[3], b2[3]))
    return (f'<g id="wordmark" aria-label="Spool Rack"><path id="word-spool" fill="{LIGHT if dark else SLATE_D}" d="{d1}"/>'
            f'<path id="word-rack" fill="{ORANGE_L if dark else ORANGE}" d="{d2}"/></g>'), box


def doc(vb, body, title, w=None, h=None, bg=None):
    x, y, vw, vh = vb
    w, h = w or vw, h or vh
    back = f'<rect x="{f(x)}" y="{f(y)}" width="{f(vw)}" height="{f(vh)}" fill="{bg}"/>\n' if bg else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{f(x)} {f(y)} {f(vw)} {f(vh)}" width="{f(w)}" height="{f(h)}">\n'
            f"<title>{title}</title>\n{back}{body}\n</svg>\n")


def place(svg, x, y, size):
    k = size / MARK_VIEW[2]
    return f'<g transform="translate({f(x - MARK_VIEW[0]*k)} {f(y - MARK_VIEW[1]*k)}) scale({f(k)})">{svg}</g>'


files = {}
for dark in (False, True):
    sfx = "-dark" if dark else ""
    files[f"spool-rack-mark{sfx}.svg"] = doc(MARK_VIEW, mark(dark), "Spool Rack")
    files[f"spool-rack-mark-small{sfx}.svg"] = doc(MARK_VIEW, small_mark(dark), "Spool Rack")
    files[f"spool-rack-mark-tiny{sfx}.svg"] = doc(MARK_VIEW, small_mark(dark, tiny=True), "Spool Rack")

# horizontal lockup: mark 240 high, wordmark centred on it (as Pegboard's)
PAD, MS, GAP, WS = 24, 240, 28, 112
for dark in (False, True):
    sfx = "-dark" if dark else ""
    _, box = wordmark(0, 0, WS, dark)
    base = PAD + MS / 2 - (box[1] + box[3]) / 2
    wm, box = wordmark(PAD + MS + GAP - box[0], base, WS, dark)
    files[f"spool-rack-logo{sfx}.svg"] = doc((0, 0, box[2] + PAD, MS + 2 * PAD), place(mark(dark), PAD, PAD, MS) + "\n" + wm, "Spool Rack")

# stacked lockup: mark over the wordmark
SMS, SWS, SGAP = 260, 96, 20
for dark in (False, True):
    sfx = "-dark" if dark else ""
    _, box = wordmark(0, 0, SWS, dark)
    W = max(SMS, box[2] - box[0]) + 2 * PAD
    base = PAD + SMS + SGAP - box[1]
    wm, box = wordmark(W / 2 - (box[0] + box[2]) / 2, base, SWS, dark)
    files[f"spool-rack-logo-stacked{sfx}.svg"] = doc((0, 0, W, box[3] + PAD), place(mark(dark), (W - SMS) / 2, PAD, SMS) + "\n" + wm, "Spool Rack")

files["favicon.svg"] = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{" ".join(map(str, MARK_VIEW))}">\n<title>Spool Rack</title>\n'
                        '<style>.d{display:none}@media (prefers-color-scheme: dark){.l{display:none}.d{display:inline}}</style>\n'
                        f'<g class="l">{small_mark(uid="fl")}</g>\n<g class="d">{small_mark(True, uid="fd")}</g>\n</svg>\n')

for name, svg in files.items():
    open(f"{OUT}/{name}", "w", encoding="utf-8").write(svg)

try:
    import resvg_py
    from PIL import Image
except ImportError:
    print("resvg-py / Pillow missing: SVGs only")
    sys.exit(0)


def png(svg, w, h):
    svg = svg.replace(svg[svg.index(' width="'):svg.index('>', svg.index(' width="'))], f' width="{w}" height="{h}"', 1)
    return bytes(resvg_py.svg_to_bytes(svg_string=svg))


for name in ("spool-rack-logo", "spool-rack-logo-stacked"):
    for sfx in ("", "-dark"):
        svg = files[f"{name}{sfx}.svg"]
        vb = [float(v) for v in svg.split('viewBox="')[1].split('"')[0].split()]
        open(f"{OUT}/{name}{sfx}.png", "wb").write(png(svg, round(vb[2] * 2), round(vb[3] * 2)))
for sfx in ("", "-dark"):
    imgs = []
    for sz in (16, 32, 48):
        data = png(files[f"spool-rack-mark-{'tiny' if sz == 16 else 'small'}{sfx}.svg"], sz, sz)
        open(f"{OUT}/favicon{sfx}-{sz}.png", "wb").write(data)
        imgs.append(Image.open(io.BytesIO(data)).convert("RGBA"))
    imgs[-1].save(f"{OUT}/favicon{sfx}.ico", sizes=[(16, 16), (32, 32), (48, 48)], append_images=imgs[:-1])
    for sz in (192, 512):
        open(f"{OUT}/icon{sfx}-{sz}.png", "wb").write(png(files[f"spool-rack-mark{sfx}.svg"], sz, sz))
    m = 180 * 0.1
    touch = doc((0, 0, 180, 180), place(mark(sfx == "-dark"), m, m, 180 - 2 * m), "Spool Rack", bg="#0f1720" if sfx else LIGHT)
    open(f"{OUT}/apple-touch-icon{sfx}.png", "wb").write(png(touch, 180, 180))
print("wrote", len(files), "SVGs + PNGs/ICOs to", OUT)
