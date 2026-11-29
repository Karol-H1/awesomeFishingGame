"""Generates the water tile, shore strip, and shore corner SVGs.

Geometry (in-game px, matching index.html): the land border is 60 deep
(grass 0-40, sand 40-60), then 28px of shallow water (60-88) drawn over
the lake. The shore strip is the TOP edge (grass at y=0, water toward
y=88) and tiles horizontally every 512px; the corner piece is the
TOP-LEFT corner, 120x120 (the 88x88 corner square plus overhanging
trees that hide where the strips end). The game rotates both for the
other edges/corners.
"""
import math, random, sys, os

# Usage (from the project root): python tools/make_shore_svgs.py assets/textures
OUT = sys.argv[1]
TILE_W, DEPTH, LAND, GRASS = 512, 88, 60, 40
CORNER = 120

OUTLINE_TREE = '#1b4a1d'

def wave(x, base, terms):
    # terms: (amplitude, whole periods per tile) -> seamless at x=0 and x=TILE_W
    return base + sum(a * math.sin(2 * math.pi * k * x / TILE_W) for a, k in terms)

def path_points(fn, x0=0, x1=TILE_W, step=8):
    return [(x, fn(x)) for x in range(x0, x1 + 1, step)]

def poly(points):
    return ' '.join(f'{x:.1f},{y:.1f}' for x, y in points)

def tree(cx, cy, r):
    return (f'<ellipse cx="{cx + 3:.1f}" cy="{cy + 4:.1f}" rx="{r:.1f}" ry="{r * 0.9:.1f}" fill="#245c22" opacity="0.5"/>'
            f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="#2f7d32" stroke="{OUTLINE_TREE}" stroke-width="2"/>'
            f'<circle cx="{cx - r * 0.3:.1f}" cy="{cy - r * 0.3:.1f}" r="{r * 0.55:.1f}" fill="#45a047"/>'
            f'<circle cx="{cx - r * 0.42:.1f}" cy="{cy - r * 0.42:.1f}" r="{r * 0.2:.1f}" fill="#6cc15a"/>')

def flower(x, y, color):
    petals = ''.join(f'<circle cx="{x + 2.2 * math.cos(a):.1f}" cy="{y + 2.2 * math.sin(a):.1f}" r="1.6" fill="{color}"/>'
                     for a in [i * 2 * math.pi / 5 for i in range(5)])
    return petals + f'<circle cx="{x}" cy="{y}" r="1.2" fill="#ffd23f"/>'

def tuft(x, y):
    return f'<path d="M{x - 3} {y} L{x - 1} {y - 4} M{x} {y} L{x} {y - 5} M{x + 3} {y} L{x + 1} {y - 4}" stroke="#3d7d29" stroke-width="1.3" fill="none"/>'

def shell(x, y, rot):
    return (f'<g transform="translate({x} {y}) rotate({rot})">'
            f'<path d="M0 3 L-4 -2 Q0 -5 4 -2 Z" fill="#f7b5aa" stroke="#b86b5e" stroke-width="1"/>'
            f'<path d="M0 3 L-2 -3 M0 3 L0 -4 M0 3 L2 -3" stroke="#b86b5e" stroke-width="0.7"/></g>')

def starfish(x, y, rot):
    pts = []
    for i in range(10):
        a = math.radians(rot) + i * math.pi / 5 - math.pi / 2
        r = 5 if i % 2 == 0 else 2.2
        pts.append((x + r * math.cos(a), y + r * math.sin(a)))
    return f'<polygon points="{poly(pts)}" fill="#ff8a3d" stroke="#b8541a" stroke-width="1"/><circle cx="{x}" cy="{y}" r="1" fill="#ffd0a0"/>'

def crab(x, y):
    return (f'<g transform="translate({x} {y})">'
            '<path d="M-6 -1 L-9 -4 M-6 1 L-9 3 M6 -1 L9 -4 M6 1 L9 3" stroke="#a52a1a" stroke-width="1.2"/>'
            '<circle cx="-7" cy="-6" r="2.2" fill="#e8452c" stroke="#7a1a10" stroke-width="0.8"/>'
            '<circle cx="7" cy="-6" r="2.2" fill="#e8452c" stroke="#7a1a10" stroke-width="0.8"/>'
            '<ellipse cx="0" cy="0" rx="6" ry="4" fill="#e8452c" stroke="#7a1a10" stroke-width="1"/>'
            '<circle cx="-2" cy="-3" r="1" fill="#111"/><circle cx="2" cy="-3" r="1" fill="#111"/></g>')

def pebble(x, y, r):
    return f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * 0.75:.1f}" fill="#a8a39a" stroke="#7b766d" stroke-width="0.8"/>'

def sparkle(x, y, s, op):
    return (f'<path d="M{x} {y - s} L{x + s * 0.25} {y - s * 0.25} L{x + s} {y} L{x + s * 0.25} {y + s * 0.25} '
            f'L{x} {y + s} L{x - s * 0.25} {y + s * 0.25} L{x - s} {y} L{x - s * 0.25} {y - s * 0.25} Z" fill="#e6f7ff" opacity="{op}"/>')

def svg(w, h, body, comment):
    return (f'<!-- {comment} -->\n<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">\n'
            f'<defs>\n'
            f'<linearGradient id="shallowV" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8fe6f2" stop-opacity="0.6"/><stop offset="1" stop-color="#8fe6f2" stop-opacity="0"/></linearGradient>\n'
            f'<linearGradient id="shallowH" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#8fe6f2" stop-opacity="0.6"/><stop offset="1" stop-color="#8fe6f2" stop-opacity="0"/></linearGradient>\n'
            f'</defs>\n<g stroke-linejoin="round" stroke-linecap="round">\n{body}\n</g>\n</svg>\n')

# ---------- shore strip (top edge, tiles horizontally) ----------
rnd = random.Random(7)
grass_edge = lambda x: wave(x, GRASS, [(1.8, 3), (0.8, 7)])
foam1 = lambda x: wave(x, LAND + 1.5, [(1.2, 8), (0.6, 13)])
foam2 = lambda x: wave(x, LAND + 8, [(1.6, 5), (0.8, 11)])
b = []
b.append(f'<rect x="0" y="0" width="{TILE_W}" height="{LAND}" fill="#57a63c"/>')
for _ in range(16):  # darker grass patches
    x, y = rnd.uniform(15, TILE_W - 15), rnd.uniform(4, 34)
    b.append(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{rnd.uniform(6, 13):.1f}" ry="{rnd.uniform(3, 6):.1f}" fill="#4c9433"/>')
for _ in range(26):
    b.append(tuft(round(rnd.uniform(8, TILE_W - 8)), round(rnd.uniform(10, 38))))
for _ in range(12):
    b.append(flower(round(rnd.uniform(10, TILE_W - 10)), round(rnd.uniform(24, 36)), rnd.choice(['#ffffff', '#ff8fb1', '#b9a0ff'])))
# sand with a wavy grass edge
sand_top = path_points(grass_edge)
b.append(f'<polygon points="{poly(sand_top + [(TILE_W, LAND), (0, LAND)])}" fill="#f3d48c"/>')
b.append(f'<polyline points="{poly(sand_top)}" fill="none" stroke="#c99f55" stroke-width="1.5"/>')
b.append(f'<rect x="0" y="{LAND - 5}" width="{TILE_W}" height="5" fill="#e0b96f"/>')  # wet sand
for _ in range(40):
    b.append(f'<circle cx="{rnd.uniform(4, TILE_W - 4):.1f}" cy="{rnd.uniform(44, 53):.1f}" r="{rnd.uniform(0.6, 1.3):.1f}" fill="#d8b26a"/>')
for x in [60, 205, 330, 455]:
    b.append(shell(x, round(rnd.uniform(47, 51)), round(rnd.uniform(-40, 40))))
for x in [130, 268, 400]:
    b.append(pebble(x, round(rnd.uniform(46, 52)), round(rnd.uniform(2, 3))))
b.append(starfish(165, 49, 15))
b.append(crab(372, 50))
# trees, kept clear of the tile's left/right seam
for x in [34, 92, 148, 214, 276, 338, 404, 470]:
    b.append(tree(x + rnd.uniform(-6, 6), rnd.uniform(6, 16), rnd.uniform(11, 15)))
# shallow water band and foam (over the lake, below y=60)
b.append(f'<rect x="0" y="{LAND}" width="{TILE_W}" height="{DEPTH - LAND}" fill="url(#shallowV)"/>')
b.append(f'<polyline points="{poly(path_points(foam2, step=4))}" fill="none" stroke="#ffffff" stroke-width="2" stroke-dasharray="10 8" opacity="0.45"/>')
b.append(f'<polyline points="{poly(path_points(foam1, step=4))}" fill="none" stroke="#ffffff" stroke-width="3" opacity="0.9"/>')
open(os.path.join(OUT, 'shore.svg'), 'w', encoding='utf-8').write(svg(TILE_W, DEPTH, '\n'.join(b),
    'Shore strip, TOP edge (grass at the top, lake below). Tiles horizontally every 512px; '
    'the game rotates it for the other edges. Grass 0-40, sand 40-60, shallow water + foam 60-88 (in-game px). Generated.'))

# ---------- corner (top-left) with a lighthouse ----------
c = []
c.append(f'<rect x="0" y="0" width="{DEPTH}" height="{LAND}" fill="#57a63c"/>')
c.append(f'<rect x="0" y="0" width="{LAND}" height="{DEPTH}" fill="#57a63c"/>')
# sand L, wet sand L
c.append(f'<path d="M{GRASS} {GRASS} L{DEPTH} {GRASS} L{DEPTH} {LAND} L{LAND} {LAND} L{LAND} {DEPTH} L{GRASS} {DEPTH} Z" fill="#f3d48c"/>')
c.append(f'<path d="M{GRASS} {DEPTH} L{GRASS} {GRASS} L{DEPTH} {GRASS}" fill="none" stroke="#c99f55" stroke-width="1.5"/>')
c.append(f'<path d="M{LAND - 5} {DEPTH} L{LAND - 5} {LAND - 5} L{DEPTH} {LAND - 5} L{DEPTH} {LAND} L{LAND} {LAND} L{LAND} {DEPTH} Z" fill="#e0b96f"/>')
c.append(shell(50, 74, 20))
c.append(pebble(76, 48, 2))
# shallow water in the inner corner square, both directions
c.append(f'<rect x="{LAND}" y="{LAND}" width="{DEPTH - LAND}" height="{DEPTH - LAND}" fill="url(#shallowV)"/>')
c.append(f'<rect x="{LAND}" y="{LAND}" width="{DEPTH - LAND}" height="{DEPTH - LAND}" fill="url(#shallowH)"/>')
c.append(f'<path d="M{DEPTH} {LAND + 1.5} L{LAND + 1.5} {LAND + 1.5} L{LAND + 1.5} {DEPTH}" fill="none" stroke="#ffffff" stroke-width="3" opacity="0.9"/>')
# trees overhanging the strip ends (hide the seam), then the lighthouse
for (x, y, r) in [(104, 10, 14), (10, 104, 14), (56, 12, 11), (12, 58, 11)]:
    c.append(tree(x, y, r))
lx, ly = 22, 22
c.append(f'<circle cx="{lx}" cy="{ly}" r="21" fill="#fff6b0" opacity="0.35"/>')            # lamp glow
c.append(f'<circle cx="{lx + 3}" cy="{ly + 4}" r="15" fill="#245c22" opacity="0.45"/>')   # shadow
c.append(f'<circle cx="{lx}" cy="{ly}" r="15" fill="#f4f1e8" stroke="#2b160c" stroke-width="2"/>')
c.append(f'<circle cx="{lx}" cy="{ly}" r="11.5" fill="#e0412f"/>')
c.append(f'<circle cx="{lx}" cy="{ly}" r="8" fill="#f4f1e8"/>')
c.append(f'<circle cx="{lx}" cy="{ly}" r="5.5" fill="#2b2d35" stroke="#2b160c" stroke-width="1"/>')
c.append(f'<circle cx="{lx}" cy="{ly}" r="3.2" fill="#ffd23f"/>')
c.append(f'<path d="M{lx} {ly} L{lx + 40} {ly + 26} L{lx + 26} {ly + 40} Z" fill="#fff6b0" opacity="0.3"/>')  # beam toward the lake
open(os.path.join(OUT, 'shore-corner.svg'), 'w', encoding='utf-8').write(svg(CORNER, CORNER, '\n'.join(c),
    'Shore corner, TOP-LEFT orientation, 120x120: the 88x88 corner square (grass, sand L, shallow water) '
    'plus trees overhanging the strip ends, and a lighthouse. The game rotates it for the other corners. Generated.'))

# ---------- water tile (seamless: nothing crosses the edges) ----------
W = 256
rnd = random.Random(11)
w = [f'<rect x="0" y="0" width="{W}" height="{W}" fill="#3384dd"/>']
for (x, y) in [(40, 34), (170, 22), (110, 92), (214, 118), (36, 150), (150, 178), (84, 226), (206, 222)]:
    w.append(f'<path d="M{x} {y} q6 -6 12 0 q6 -6 12 0" fill="none" stroke="#7cc6ff" stroke-width="2.5" opacity="0.75"/>')
    w.append(f'<path d="M{x + 4} {y + 5} q5 -3 10 0" fill="none" stroke="#2a72c4" stroke-width="2" opacity="0.5"/>')
for (x, y) in [(66, 70), (232, 60), (124, 140), (24, 212), (190, 150)]:
    w.append(f'<path d="M{x} {y} q8 4 16 0" fill="none" stroke="#2c76c9" stroke-width="2" opacity="0.45"/>')
for (x, y, s) in [(100, 40, 3.5), (236, 182, 3), (58, 110, 2.5), (160, 236, 3)]:
    w.append(sparkle(x, y, s, 0.8))
open(os.path.join(OUT, 'water.svg'), 'w', encoding='utf-8').write(svg(W, W, '\n'.join(w),
    'Water tile, 256x256, repeated across the whole lake. Flat base with sparse wave crests and sparkles kept '
    'away from the edges so it tiles seamlessly. Generated.'))
print('ok')
