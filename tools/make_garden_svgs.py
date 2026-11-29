"""Generates the three rock-garden boulder SVGs (garden-rock-1/2/3.svg).

Usage (from the project root): python tools/make_garden_svgs.py assets/textures

Each is 416x416 = 8x the game's 52x52. The hitbox is a circle of radius 26
(the whole image); the stone itself stays just inside it, ringed by a thin
band of calm water so the edge you bump into is the edge you see. Friendlier
than the hazard rocks (rock.svg): rounder, mossier, and topped with flowers.
Variants share the stone and differ in their flowers so a wall of them
doesn't look stamped:
  1 - pink blossoms
  2 - white daisies
  3 - purple bell-flowers and a bee
"""
import math, os, sys

OUT = sys.argv[1]
S, C = 416, 208          # canvas size and center
STONE_R = 186            # in-game ~23.3: inside the radius-26 hitbox
OUTLINE = '#263027'

def blob(cx, cy, r, wobble, seed, n=14):
    pts = []
    for i in range(n):
        a = 2 * math.pi * i / n
        rr = r * (1 + wobble * math.sin(i * 2.3 + seed) * 0.5 + wobble * math.cos(i * 1.7 + seed * 2) * 0.5)
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    # smooth closed path through midpoints
    d = []
    for i in range(n):
        p0, p1 = pts[i], pts[(i + 1) % n]
        mx, my = (p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2
        d.append((p0, (mx, my)))
    start = d[-1][1]
    path = f'M{start[0]:.1f} {start[1]:.1f} ' + ' '.join(f'Q{p[0]:.1f} {p[1]:.1f} {m[0]:.1f} {m[1]:.1f}' for p, m in d) + ' Z'
    return path

def flower(x, y, r, petal, center, n=5, rot=0):
    out = []
    for i in range(n):
        a = math.radians(rot) + 2 * math.pi * i / n
        px, py = x + r * 0.62 * math.cos(a), y + r * 0.62 * math.sin(a)
        out.append(f'<ellipse cx="{px:.1f}" cy="{py:.1f}" rx="{r * 0.5:.1f}" ry="{r * 0.34:.1f}" transform="rotate({math.degrees(a):.1f} {px:.1f} {py:.1f})" fill="{petal}" stroke="{OUTLINE}" stroke-width="3"/>')
    out.append(f'<circle cx="{x}" cy="{y}" r="{r * 0.32:.1f}" fill="{center}" stroke="{OUTLINE}" stroke-width="3"/>')
    return ''.join(out)

def daisy(x, y, r, rot=0):
    out = []
    for i in range(10):
        a = math.radians(rot) + 2 * math.pi * i / 10
        px, py = x + r * 0.6 * math.cos(a), y + r * 0.6 * math.sin(a)
        out.append(f'<ellipse cx="{px:.1f}" cy="{py:.1f}" rx="{r * 0.46:.1f}" ry="{r * 0.17:.1f}" transform="rotate({math.degrees(a):.1f} {px:.1f} {py:.1f})" fill="#ffffff" stroke="{OUTLINE}" stroke-width="2.5"/>')
    out.append(f'<circle cx="{x}" cy="{y}" r="{r * 0.3:.1f}" fill="#ffc83d" stroke="{OUTLINE}" stroke-width="3"/>')
    return ''.join(out)

def bell(x, y, r, rot):
    return (f'<g transform="rotate({rot} {x} {y})">'
            f'<path d="M{x - r} {y - r * 0.2} Q{x} {y - r * 1.5} {x + r} {y - r * 0.2} L{x + r * 0.7} {y + r * 0.5} L{x + r * 0.3} {y + r * 0.1} L{x} {y + r * 0.6} L{x - r * 0.3} {y + r * 0.1} L{x - r * 0.7} {y + r * 0.5} Z" '
            f'fill="#9b6ad8" stroke="{OUTLINE}" stroke-width="3"/>'
            f'<path d="M{x - r * 0.4} {y - r * 0.6} Q{x} {y - r * 1.0} {x + r * 0.3} {y - r * 0.7}" fill="none" stroke="#c9a8f0" stroke-width="4"/></g>')

def leaf(x, y, size, rot):
    return (f'<path d="M{x} {y} Q{x + size * 0.5} {y - size * 0.5} {x + size} {y} Q{x + size * 0.5} {y + size * 0.5} {x} {y} Z" '
            f'transform="rotate({rot} {x} {y})" fill="#4f9a3a" stroke="{OUTLINE}" stroke-width="3"/>')

def bee(x, y):
    return (f'<ellipse cx="{x - 6}" cy="{y - 12}" rx="10" ry="7" fill="#e8fbff" stroke="{OUTLINE}" stroke-width="2.5" opacity="0.9"/>'
            f'<ellipse cx="{x + 6}" cy="{y - 12}" rx="10" ry="7" fill="#e8fbff" stroke="{OUTLINE}" stroke-width="2.5" opacity="0.9"/>'
            f'<ellipse cx="{x}" cy="{y}" rx="16" ry="11" fill="#ffc83d" stroke="{OUTLINE}" stroke-width="3"/>'
            f'<path d="M{x - 4} {y - 10} L{x - 4} {y + 10} M{x + 5} {y - 10} L{x + 5} {y + 10}" stroke="{OUTLINE}" stroke-width="5"/>'
            f'<circle cx="{x + 14}" cy="{y - 2}" r="2.5" fill="{OUTLINE}"/>')

def boulder(seed, extras):
    parts = []
    parts.append(f'<circle cx="{C}" cy="{C}" r="{S / 2 - 4}" fill="#bff0ff" opacity="0.28"/>')        # calm-water ring to the hitbox edge
    parts.append(f'<path d="{blob(C, C, STONE_R, 0.06, seed)}" fill="#7d8b78" stroke="{OUTLINE}" stroke-width="11"/>')
    parts.append(f'<path d="{blob(C - 26, C - 30, STONE_R * 0.72, 0.08, seed + 1)}" fill="#97a592"/>')  # lit top
    parts.append(f'<path d="{blob(C + 40, C + 52, STONE_R * 0.5, 0.1, seed + 2)}" fill="#66735f" opacity="0.8"/>')  # shade
    parts.append(f'<path d="{blob(C - 10, C - 8, STONE_R * 0.62, 0.18, seed + 3, n=12)}" fill="#5f9e47" stroke="{OUTLINE}" stroke-width="5"/>')  # moss cap
    parts.append(f'<path d="{blob(C - 26, C - 30, STONE_R * 0.34, 0.2, seed + 4, n=10)}" fill="#7cc15e"/>')
    parts.append(extras)
    return parts

def svg(parts, comment):
    return (f'<!-- {comment} -->\n<svg xmlns="http://www.w3.org/2000/svg" width="{S}" height="{S}" viewBox="0 0 {S} {S}">\n'
            f'<g stroke-linejoin="round" stroke-linecap="round">\n' + '\n'.join(parts) + '\n</g>\n</svg>\n')

pink = ''.join([leaf(150, 236, 46, -30), leaf(256, 160, 44, 200), leaf(240, 262, 40, 40),
                flower(170, 170, 54, '#ff8fb1', '#ffd23f', rot=10), flower(250, 214, 44, '#ff6f9b', '#ffd23f', rot=40),
                flower(186, 252, 36, '#ffb3c9', '#ffd23f', rot=-20)])
daisies = ''.join([leaf(140, 200, 44, -60), leaf(262, 238, 44, 30), leaf(214, 140, 38, -110),
                   daisy(174, 180, 58, 5), daisy(250, 236, 46, 20), daisy(244, 150, 34, -10), daisy(160, 260, 30, 0)])
bells = ''.join([leaf(146, 210, 46, -40), leaf(250, 250, 46, 50), leaf(236, 150, 40, -100),
                 bell(176, 196, 30, -20), bell(232, 210, 26, 25), bell(204, 260, 24, 5), bell(244, 156, 22, -40),
                 bee(282, 120)])
for i, (extras, name) in enumerate([(pink, 'pink blossoms'), (daisies, 'white daisies'), (bells, 'purple bell-flowers and a bee')], 1):
    open(os.path.join(OUT, f'garden-rock-{i}.svg'), 'w', encoding='utf-8').write(
        svg(boulder(i * 1.9, extras), f'Rock garden boulder variant {i}: mossy stone with {name}. 8x (416x416) of the game\'s 52x52; '
            'hitbox radius 26 = the whole image, stone just inside a thin calm-water ring. Generated by tools/make_garden_svgs.py.'))
print('ok')
