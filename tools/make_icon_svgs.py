"""Writes the five shop icon SVGs (112x112 = 4x of the ~28px in-game icon).

Usage (from the project root): python tools/make_icon_svgs.py assets/textures
"""
import math, os, sys
OUT = sys.argv[1]
O = '#1b120c'  # outline

def svg(name, comment, body):
    open(os.path.join(OUT, name), 'w', encoding='utf-8').write(
        f'<!-- {comment} Drawn at 112x112 (4x the ~28px shop icon); shown on a dark button. -->\n'
        f'<svg xmlns="http://www.w3.org/2000/svg" width="112" height="112" viewBox="0 0 112 112">\n'
        f'<g stroke-linejoin="round" stroke-linecap="round">\n{body}\n</g>\n</svg>\n')

# Repair: red and white life ring
ring = []
for i in range(4):
    a0, a1 = math.radians(i * 90 - 45 + 4), math.radians(i * 90 + 45 - 4)
    color = '#e8382d' if i % 2 == 0 else '#f6f2ea'
    ro, ri = 46, 26
    p = lambda r, a: f'{56 + r * math.cos(a):.1f} {56 + r * math.sin(a):.1f}'
    ring.append(f'<path d="M{p(ro, a0)} A{ro} {ro} 0 0 1 {p(ro, a1)} L{p(ri, a1)} A{ri} {ri} 0 0 0 {p(ri, a0)} Z" fill="{color}"/>')
svg('icon-repair.svg', 'Shop icon: Repair - a red and white life ring.', '\n'.join([
    f'<circle cx="56" cy="56" r="46" fill="#f6f2ea"/>', *ring,
    f'<circle cx="56" cy="56" r="46" fill="none" stroke="{O}" stroke-width="6"/>',
    f'<circle cx="56" cy="56" r="26" fill="none" stroke="{O}" stroke-width="6"/>',
    f'<path d="M28 30 Q56 8 84 30" fill="none" stroke="#ffffff" stroke-width="5" opacity="0.6"/>',
    f'<path d="M12 56 Q4 40 16 26 M100 56 Q108 72 96 86" fill="none" stroke="#d9b77a" stroke-width="5"/>']))

# Boat Speed: gold propeller with spin arcs
blades = ''.join(
    f'<path d="M56 56 Q{56 + 44 * math.cos(math.radians(a - 18)):.1f} {56 + 44 * math.sin(math.radians(a - 18)):.1f} '
    f'{56 + 46 * math.cos(math.radians(a + 10)):.1f} {56 + 46 * math.sin(math.radians(a + 10)):.1f} '
    f'Q{56 + 22 * math.cos(math.radians(a + 30)):.1f} {56 + 22 * math.sin(math.radians(a + 30)):.1f} 56 56 Z" '
    f'fill="#f0a836" stroke="{O}" stroke-width="5"/>' for a in (0, 120, 240))
svg('icon-speed.svg', 'Shop icon: Boat Speed - a spinning gold propeller.', '\n'.join([
    f'<path d="M14 40 A44 44 0 0 1 40 12" fill="none" stroke="#9be6ff" stroke-width="6"/>',
    f'<path d="M98 72 A44 44 0 0 1 72 100" fill="none" stroke="#9be6ff" stroke-width="6"/>',
    blades,
    f'<circle cx="56" cy="56" r="11" fill="#ffd166" stroke="{O}" stroke-width="5"/>',
    f'<circle cx="56" cy="56" r="4" fill="{O}"/>']))

# Hook Range: rod casting a long arc to a far-off bobber
svg('icon-range.svg', 'Shop icon: Hook Range - a rod casting a long arc out to a far bobber.', '\n'.join([
    f'<path d="M34 76 Q58 -6 88 34" fill="none" stroke="#e6f6ff" stroke-width="7" stroke-dasharray="11 8"/>',
    f'<line x1="8" y1="106" x2="38" y2="72" stroke="{O}" stroke-width="16"/>',
    f'<line x1="8" y1="106" x2="38" y2="72" stroke="#a65a25" stroke-width="8"/>',
    f'<circle cx="20" cy="94" r="10" fill="#9aa3ad" stroke="{O}" stroke-width="5"/>',
    f'<ellipse cx="90" cy="62" rx="20" ry="7" fill="#9be6ff" opacity="0.75"/>',
    f'<path d="M90 26 Q108 38 106 52 Q104 64 90 64 Q76 64 74 52 Q72 38 90 26 Z" fill="#f6f2ea" stroke="{O}" stroke-width="6"/>',
    f'<path d="M90 26 Q108 38 106 46 L74 46 Q72 38 90 26 Z" fill="#e8382d" stroke="{O}" stroke-width="6"/>',
    f'<line x1="90" y1="26" x2="90" y2="12" stroke="{O}" stroke-width="6"/>']))

# Hook Speed: silver hook with a lightning bolt
svg('icon-hookspeed.svg', 'Shop icon: Hook Speed - a silver fish hook with a lightning bolt.', '\n'.join([
    f'<path d="M40 12 L40 66 Q40 92 62 92 Q82 92 82 72 L82 62" fill="none" stroke="{O}" stroke-width="14"/>',
    f'<path d="M40 12 L40 66 Q40 92 62 92 Q82 92 82 72 L82 62" fill="none" stroke="#d3dde6" stroke-width="7"/>',
    f'<path d="M82 62 L90 72 M82 62 L74 72" stroke="#d3dde6" stroke-width="6"/>',
    f'<circle cx="40" cy="12" r="7" fill="none" stroke="#ffcc3d" stroke-width="5"/>',
    f'<path d="M70 4 L50 46 L66 46 L56 84 L92 34 L74 34 L86 4 Z" fill="#ffd23f" stroke="{O}" stroke-width="5"/>']))

# Hull: shield made of wooden planks with an iron rim and rivets
shield = 'M56 6 L98 20 Q98 70 56 106 Q14 70 14 20 Z'
svg('icon-hull.svg', 'Shop icon: Hull - a shield of wooden boat planks with an iron rim and rivets.', '\n'.join([
    f'<defs><clipPath id="sh"><path d="{shield}"/></clipPath></defs>',
    f'<path d="{shield}" fill="#b8642a"/>',
    f'<g clip-path="url(#sh)" stroke="#7a3f1c" stroke-width="4"><line x1="35" y1="0" x2="35" y2="112"/><line x1="56" y1="0" x2="56" y2="112"/><line x1="77" y1="0" x2="77" y2="112"/></g>',
    f'<g clip-path="url(#sh)"><rect x="0" y="40" width="112" height="12" fill="#4a4f5a"/></g>',
    f'<path d="{shield}" fill="none" stroke="#4a4f5a" stroke-width="10"/>',
    f'<path d="{shield}" fill="none" stroke="{O}" stroke-width="4"/>',
    f'<g fill="#ffd166" stroke="{O}" stroke-width="2"><circle cx="24" cy="46" r="4"/><circle cx="46" cy="46" r="4"/><circle cx="66" cy="46" r="4"/><circle cx="88" cy="46" r="4"/></g>',
    f'<path d="M30 20 Q40 16 50 18" fill="none" stroke="#e8a060" stroke-width="4"/>']))
print('ok')
