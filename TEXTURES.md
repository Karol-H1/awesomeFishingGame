# Texture list (art brief)

Every image the game draws, with the exact size it's shown at, which way
it faces, and what to keep in mind. Right now every one of these is drawn
in code; real art replaces them one at a time (see **Adding art** below).
Anything without a file keeps its current look, so the game never breaks
halfway through.

## General rules

- **View:** straight top-down (looking down at the water), like the
  current art. No perspective or side views.
- **Facing:** anything that moves faces **right** (the front of the boat
  or fish points to the right edge of the image). The game rotates it.
- **Background:** transparent, except the water tile.
- **Format:** PNG or SVG.
- **Size:** sizes below are in-game sizes. Phones show the game at up
  to 3x screen density and big hulls are enlarged 1.6x, so the game
  stores every texture at up to 5x its listed size. **SVG is best**: it
  stays sharp at any size. For PNG, draw at 4x or 5x the listed size
  with the same proportions; a 1x PNG will look soft on phones.
- **Pixel art:** if you go for pixel art, draw it at the listed size
  (1x) or an exact multiple, and know that the game smooths it when
  resizing, which softens hard pixel edges.
- **Hitboxes don't change with art.** Collisions use fixed shapes listed
  below. Keep the solid part of each object inside its hitbox, or
  players will see things touch without colliding (or the reverse).

## Boats

The hull gets bigger with each Hull upgrade (1x at level 0 up to 1.6x
at level 5) by scaling the image, and the look changes every two
levels:

| Key | Hull levels | Current art | Size | Hitbox at 1x |
|---|---|---|---|---|
| `boatTier0Texture` | 0-1 | **done** — `boat-tier0.svg`: rowboat with oars, fish bucket, fishing rod | 76 x 34 | 54 x 18 rectangle, centered |
| `boatTier1Texture` | 2-3 | **done** — `boat-tier1.svg`: teal sailing skiff, striped sail, crates, lantern, rudder, and a fishing rod with a reel in a holder near the bow (its tip is `HOOK_GEAR[1].rod`) | 76 x 34 | same |
| `boatTier2Texture` | 4-5 | **done** — `boat-tier2.svg`: "Leviathan Hunter" steam warship: iron plating, two dark sails, cannons, harpoon launcher, painted shark mouth, smokestack | 76 x 34 | same |
| `sunkTexture` | any | **done** — `boat-sunk.svg`: fisherman treading water among planks and an oar | 76 x 34 | none (boat has sunk) |

The boat SVGs are drawn at 4x (304 x 136), in a flat vector style:
dark brown outlines, warm wood, gold trim, and a light cyan water rim
around the hull. The same fisherman (red shirt, big straw hat) appears
on every tier. Keep new art in that style.

- All four must use the **same canvas size**, so swapping between them
  never shifts the boat.
- Keep the hull inside the centered 54 x 18 box. The extra canvas space
  is for things that may stick out a little (oars, ripples).
- Bigger tiers should look heavier and slower (the boat really is
  slower), e.g. canoe, then rowboat with oars, then a small motor
  fishing boat with a cabin.
- Show where the fisherman sits; the current art puts them a bit behind
  the middle, facing the front.
- Hull levels 4-5 are drawn at 1.48x-1.6x, so that tier is enlarged the
  most. Clean, bold shapes hold up best.

## Fish

| Key | What | Size | Notes |
|---|---|---|---|
| `fishMinnowTexture` | minnow (small, fast) | 13 x 7 | **done** — `fish-minnow.svg`: slim silver tetra, neon-cyan stripes, red tail, big eyes |
| `fishBassTexture` | bass | 20 x 10 | **done** — `fish-bass.svg`: grumpy olive largemouth, dark blotches, spiky dorsal ridge, angry brows. **Sharks also wear this one while swimming** |
| `fishCatfishTexture` | catfish (big, slow) | 32 x 16 | **done** — `fish-catfish.svg`: "Old Whiskers", wide flat head, four long whiskers (its silhouette), mottled brown, three rusty hooks in its lip |
| `sharkTexture` | shark, revealed when caught | 48 x 24 | **done** — `shark.svg`: hammerhead, steel blue with red war-paint stripes, glowing red eyes, teeth along the hammer, a snapped harpoon in its back |
| `fartBombTexture` | fart bomb, revealed when caught | 32 x 16 | **done** — `fart-bomb.svg`: the catfish's frame and silhouette, bloated sickly green with purple spots, X'd-out eyes, a cork in its mouth, a yellow danger band, a lit fuse out of its tail, stink lines. While waiting in the water a bomb wears `fishCatfishTexture` (that's the disguise) |

Fish SVGs are drawn at 8x (the shark at 4x). Before hooking them up
they were checked as the in-game swimming shadow (dark tint, 55%
opacity) at game size, to make sure each kind's silhouette is still
recognizable: thin minnow, chunky bass, whiskered catfish.

- **While swimming, every fish is drawn as a dark, see-through shadow**:
  the game tints the image dark blue at 55% opacity. So the
  **silhouette** is what players see; colors only show once a fish is
  caught. Make the outlines distinct: thin minnow, classic bass, wide
  catfish with whiskers.
- Draw fish in their real colors. Real art isn't tinted when caught,
  only the code drawings are. (They're plain white and get their color
  from the tint.)
- Sharks swim disguised as bass, so a bass-shaped shadow might be a
  shark. Don't add anything to the bass image that would give that away.

## Obstacles

| Key | What | Size | Hitbox |
|---|---|---|---|
| `rockTexture` | normal rock (deals damage) | 40 x 40 | circle, radius 20. **done** — `rock.svg`: jagged gray granite boulder (lit and shadowed faces, cracks, moss, barnacles) filling the hitbox circle (the dotted foam ring of the first version was removed on request). In game each rock gets its own size (0.85-1.1x, hitbox scaled to match) and rotation from the seeded cluster layout |
| `gardenRockTexture` | rock garden boulder (pink blossoms) | 52 x 52 | circle, radius 26. **done** — `garden-rock-1.svg` |
| `gardenRock2Texture` | rock garden boulder (white daisies) | 52 x 52 | same. **done** — `garden-rock-2.svg` |
| `gardenRock3Texture` | rock garden boulder (purple bell-flowers, a bee) | 52 x 52 | same. **done** — `garden-rock-3.svg` |
| `driftwoodTexture` | floating log, lying flat | 72 x 25 | 72 x 25 rectangle (up from 46 x 16). **done** — `driftwood.svg`: whole, cleanly cut log drifting RIGHT (tree-ring faces at both ends, bark grooves, knots, branch stub, moss, a little foam at the front end). The first version's broken-off front end and riding turtle were removed on request. Fills its hitbox |

- Rocks are seen from above and rotated randomly, so any orientation
  should look fine.
- Garden boulders: rounder and mossier than the hazard rocks, topped
  with flowers, three variants mixed along the walls. The stone stays
  just inside the radius-26 circle with a thin calm-water ring out to
  it; gaps are only ~21-26px, so the visible edge must match the
  circle. Generated by `tools/make_garden_svgs.py`.
- The driftwood image lies horizontally; logs moving up and down are
  the same image rotated 90°.

## Other

| Key | What | Size | Notes |
|---|---|---|---|
| `hookTrebleTexture` | triple hook (boat levels 2-3) | 22 x 14 | **done** — `hook-treble.svg`: gold eye on the left, three silver barbed hooks fanning out on the right, red-and-gold feather tuft. Faces right; rotated along the line; origin at the hook cluster (`originX` 0.68 in `HOOK_GEAR`) |
| `hookHarpoonTexture` | harpoon (boat levels 4-5) | 44 x 14 | **done** — `hook-harpoon.svg`: rope ring and gold tail fins on the left, wooden shaft, barbed steel head on the right. Rotated along the rope; origin at the tip (`originX` 0.98), so catches are skewered on it |
| `boatTier2EmptyTexture` | warship, launcher empty | 76 x 34 | **done** — `boat-tier2-empty.svg`: `boat-tier2.svg` without the loaded harpoon (a coil of rope instead), shown while the harpoon is out. Keep it in sync with `boat-tier2.svg` |
| `hookTexture` | the hook (drawn as a bobber) | 18 x 18 | **done** — `hook.svg`: classic pear-shaped float bobbing upright (red top, white bottom, thin antenna, ripple rings at the waterline). Redrawn after the first round-split version looked too much like a Pokéball. The waterline sits at the image center, the hook point. Also the phone hook-button icon (shown at `HOOK_BUTTON_ICON_SIZE`) |
| `waterTileTexture` | water | 256 x 256 | **done** — `water.svg`: flat blue, sparse cartoon wave crests and sparkles. **Must tile seamlessly**: repeated across the whole lake |
| `shoreTexture` | shore strip | 512 x 88 | **done** — `shore.svg`: the TOP edge (grass at the top, lake below), repeated along every edge and rotated. Grass 0-40 with round treetops and flowers, sand 40-60 with shells, pebbles, a starfish and a crab, then foam and a fading shallow-water band 60-88 painted over the lake. **Must tile left-to-right**; keep trees and decorations away from the left/right edges |
| `shoreCornerTexture` | shore corner | 120 x 120 | **done** — `shore-corner.svg`: the TOP-LEFT corner (rotated for the others): the 88 x 88 corner square plus trees overhanging where the strips end, and a lighthouse |
| `iconRepairTexture` | shop: Repair | ~27 x 27 | **done** — `icon-repair.svg`: red and white life ring. Square; exact size depends on the screen (see below) |
| `iconSpeedTexture` | shop: Boat Speed | ~27 x 27 | **done** — `icon-speed.svg`: gold propeller with spin arcs |
| `iconRangeTexture` | shop: Hook Range | ~27 x 27 | **done** — `icon-range.svg`: rod casting a bold dotted arc to a far bobber |
| `iconHookSpeedTexture` | shop: Hook Speed | ~27 x 27 | **done** — `icon-hookspeed.svg`: silver hook with a lightning bolt |
| `iconHullTexture` | shop: Hull | ~27 x 27 | **done** — `icon-hull.svg`: shield of wooden planks with an iron rim and rivets |
| `iconFartBombTexture` | shop: Fart Bomb (replaces Hull once maxed) | ~27 x 27 | **done** — `icon-fartbomb.svg` (hand-drawn, not from the generator): round green bomb with catfish whiskers, a tail fin, a mean face, a lit fuse, and a stink cloud |

Shop icons are generated by `tools/make_icon_svgs.py`. They're shown at
~24-28px, so keep shapes bold: thin lines disappear at that size (the
range icon's cast line was thickened after the first preview).

- Shop icons are sized to the screen (28 x 28 at most, ~24-27 on
  phones). Draw them square at 112 x 112 (4x) and they'll be shrunk to
  fit.

## Not swappable yet

These are drawn directly in code and have no image to replace. Ask if
you want art for one; each needs a code change first:

- health bars, the hook-range circle, the minimap
- the fishing line and splash ripples (drawn per frame; style constants `LINE_*`, `ROD_TIP_*`, `SPLASH_MS`)
- HUD panels, shop buttons, joystick and hook button backgrounds
- text (nicknames, "+N" popups, "Ouch", "Shark Attack")

The water, shore and corner SVGs are generated by
`tools/make_shore_svgs.py` (`python tools/make_shore_svgs.py
assets/textures`), which keeps the wavy edges and foam lines seamless.
Edit the script and re-run it rather than editing those SVGs by hand.
They're stored at the screen's density (`TILE_RES`, up to 3x) rather
than the 5x sprites use, since they're never enlarged.

## Adding art

1. Put the file in `assets/textures/`, e.g.
   `assets/textures/boat-tier0.png`.
2. In `index.html`, find `TEXTURE_SPECS` and set that key's `file`:
   `{ key: 'boatTier0Texture', ..., file: 'assets/textures/boat-tier0.png' }`.
   (Or just tell Claude which file is which.)
3. Reload. If the file is missing or broken, the console says so and the
   built-in drawing is used instead.
