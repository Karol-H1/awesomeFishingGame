# Awesome Fishing Game — Game Design Doc

## Concept
A small top-down 2D game. The player controls a wooden canoe with a
fisherman aboard, paddling freely around a lake. The screen itself is
the boundary of the world — land rings the edge of the lake, keeping
the boat contained.

## Title screen
- The game boots into a `TitleScene` rather than straight into
  gameplay: a water-blue background with the same ripple styling as
  the lake, the game title, a one-line tagline, and a pulsing "Play"
  button.
- Starting the game: click Play, or press any key. Either transitions
  to `MainScene` (`this.scene.start('MainScene')`).
- The HTML hint bar at the bottom of the screen (control reminders)
  stays hidden until `MainScene` starts, since it describes gameplay
  that doesn't apply yet on the title screen.
- A **Controls** button beneath Play opens a dismissable "How to Play"
  overlay — tap anywhere outside the panel, or its Close button, to
  dismiss. Its contents are picked per device (`IS_TOUCH_DEVICE`):
  desktop sees WASD/Click/Space/H/R, touch sees the joystick and hook
  button instead, since neither set of instructions is useful on the
  other. While the panel is open, both the Play button and "press any
  key to start" are disabled (`this.controlsOpen` guards both), so
  reading the controls can't accidentally start the game out from
  under the player.
- A **nickname field** sits between the tagline and Play — a real HTML
  `<input>` positioned over the canvas, not a Phaser element, since
  Phaser has no built-in editable text widget. Optional; left blank, a
  player just appears as "Player" to others (unchanged from before this
  existed). Persisted in `localStorage` (pre-filled next visit),
  trimmed and capped at 16 characters, and read fresh by `MainScene` on
  every `create()` — including scene restarts (R key, the Restart
  button), neither of which goes back through `TitleScene`.
  - Pressing Enter in the field starts the game, same as clicking Play.
  - The page-wide "press any key to start" handler explicitly ignores
    keydowns while the field has focus (Phaser's keyboard manager sees
    every keydown regardless of DOM focus), otherwise typing a single
    letter would launch the game.
  - Hidden (via `visibility`, not `display`, so its position doesn't
    need recomputing) while the Controls overlay is open — being a real
    DOM element layered above the canvas, it would otherwise float on
    top of that overlay's dim background instead of being covered by it.
  - **The entire title screen** — title, subtitle, nickname input,
    Play, "press any key", Controls — is laid out as one **sequential
    stack**: each block's position is the previous block's bottom edge
    plus a gap, computed once in `TitleScene.create()`. Interactive
    block heights (nickname/Play/Controls) never shrink, since that
    would undo their own legibility/tappability fixes — but if the
    full-size stack doesn't fit a short screen, every *gap* between
    blocks shrinks by the same factor until it does, so blocks can
    never overlap each other, by construction, regardless of screen
    height.
  - **Title and subtitle font size scale down with `UI_SCALE`** on a
    short screen (previously always fixed at 56px/18px) — at full
    size, the title alone could eat over a sixth of a short phone
    screen's height, crowding out the interactive elements below it.
    Their heights are measured from the real rendered text objects
    (`.height`), not estimated, so the layout math above is exact
    rather than guessed. The title's vertical anchor still reproduces
    the original "center at `HEIGHT * 0.32`" position exactly whenever
    the stack fits without shrinking (i.e. on desktop, nothing changed
    there) — it only moves higher, along with every other gap in the
    stack, once a short screen genuinely needs the room back.
  - This two-part stack (interactive elements below the subtitle, then
    title/subtitle folded in above them) replaced two narrower fixes in
    sequence, each of which turned out to only address part of the
    problem once tested on a real phone: first, only the Controls
    button's own position was clamped to the screen, which broke once
    the nickname field pushed Play itself lower on a short touch screen
    and the clamp pulled Controls up onto Play, blocking it entirely.
    Then, once that overlap was fixed, the *un-shrinking* title font
    turned out to still crowd out the rest of the stack on its own,
    just without causing an outright overlap — reported via two
    separate real-phone screenshots. Verified this time by
    reimplementing the exact formula standalone and sweeping screen
    heights from 200–900px, confirming zero overlaps at both the touch
    floor and the uncapped desktop scale, then cross-checking several
    of those predictions — including real measured title/subtitle
    heights, not estimates — against the live-rendered scene's actual
    object positions (exact match).

## Core mechanics (MVP)
- Player controls a canoe with **WASD**.
- Movement is free in any direction (not grid-based), at a constant speed.
  Starts deliberately modest — "Boat Speed" is a purchasable upgrade
  (see Upgrade shop below).
- The canoe rotates to visually face the direction it's moving.
- The lake is the playable area; a land border around the screen edge
  is solid and cannot be entered.

## Visual style
- Simple, flat, hand-drawn-looking shapes, currently all drawn in
  code. Real art can replace any texture one at a time without
  touching gameplay — see TEXTURES.md for the full list and sizes.
- The boat's look changes with Hull upgrades, as real SVG art (flat
  vector, dark outlines, warm wood, gold trim, a light water rim):
  levels 0-1 are a rowboat with oars, a fish bucket and a fishing rod;
  levels 2-3 a teal sailing skiff with a striped sail; levels 4-5 the
  "Leviathan Hunter", a steam-powered warship with iron plating, two
  dark sails, cannons, a harpoon launcher, a painted shark mouth, and a
  smoking stack. The same straw-hatted fisherman rides every tier, and
  floats among the wreckage when sunk.
- Palette: blue water, sand beach, green land, brown wooden canoe,
  small red-shirted fisherman, gray rock.
- Land border, from water outward: a white **foam** line and a band of
  light **shallow water** fading into the lake, then a **beach** (sand
  with shells, pebbles, starfish and little crabs), then **grass** with
  round treetops and flowers. Each corner of the lake has a red and
  white **lighthouse** with a glowing lamp. The lake itself is flat blue
  with sparse cartoon wave crests and sparkles.
- The canoe's front (bow) is always identifiable: the hull is
  asymmetric (sharper point at the bow), and the fisherman sits facing
  the bow (with a small nose nub confirming which way he's looking).

## Music
- Background music by **Luster**, made for the game: a 34-second track
  (`assets/audio/luster-theme.wav`) that loops for the whole session,
  starting when you press Play (browsers only allow sound after a tap
  or click). It keeps playing across restarts and pauses while the tab
  is in the background.
- Credited on the title screen ("♪ Music by Luster", bottom-right).
- A speaker button just left of the shop row mutes/unmutes it (also the
  M key); the choice is remembered on that device. Volume is 10% (lowered from 40%, then 25%, on request), so it
  sits under the game rather than over it.

## Health
- Boat starts at 100 health. Max health can rise to 225 with the Hull
  upgrade (see Upgrade shop). Damage is in fixed points, not a
  percentage of max (a rock is always 5, a player's hook 10; sharks
  are the exception, scaling with hull level — see Sharks), which is what makes extra max health worth buying.
- A health bar floats just below the boat at all times, sized to
  never exceed the boat's own length (it grows with a bigger hull) and
  showing health as a fraction of the boat's own max. It doesn't rotate with the boat
  — it stays level, which is the norm for readability in most games.
- Bar color shifts green → orange → red as health drops.

## Sinking / game over
- At 0 health, the boat "sinks": its texture swaps so the hull
  disappears, leaving just the fisherman floating in a couple of
  ripples. Controls are disabled at this point.
- A "Your boat sank! Press R or tap below to restart" message appears,
  along with a **Restart** button beneath it.
- Pressing **R** restarts the scene from scratch (fresh health,
  position, and rock state). This works at any time, not just after
  sinking, as a manual reset. The Restart button only appears (and
  only responds to taps/clicks) once actually sunk — it exists mainly
  for touch devices, since R has no touch equivalent, but works for
  anyone.

## Hazards
- Art: rocks are jagged gray granite boulders with moss and barnacles,
  each a different size and angle; driftwood is a whole, cleanly cut
  log with tree rings at both ends, bark, knots, moss and a branch stub,
  pushing a little foam ahead of it. Logs are 72x25 (about a rowboat's
  length), up from 46x16, which read as too small.
- **Rock clusters:** 11 spots across the lake (`ROCK_POSITIONS`), each a
  ring of 3-6 rocks (49 in all) with seeded sizes (0.85-1.1x), angles
  and jitter, so every player sees the same layout (`ROCK_LAYOUT`). Gaps
  in a ring are 14-22px, so a small boat can slip into the middle and
  back out. All clusters stay at least 56px from every driftwood lane
  and out of the rock gardens. Colliding with a rock costs the boat 5% health. Staying in
  contact keeps costing 5% once per second (a 1-second cooldown shared
  across every hazard, rocks and driftwood alike), so leaning on a
  rock or getting shoved along by a log keeps hurting, but never
  faster than once a second.
- **Rock gardens** — two refuges for small boats, in opposite corners
  (top-left and bottom-right, mirror images of each other). Each is
  circular, centered on its lake corner: a curved outer wall of mossy,
  flower-topped boulders (radius ~680) sweeping from one shore to the
  other, and a second curved wall closer in (radius ~360), like ripples
  around the corner's lighthouse. Boulders come in three looks (pink
  blossoms, white daisies, purple bell-flowers with a bee), mixed along
  the walls. Walls have gaps of three widths:
  - most gaps fit hull level 0-1 only;
  - a few fit up to level 2;
  - one per wall fits up to level 3 (a squeeze);
  - nothing fits level 4 or 5.
  So the inner area is reachable at hull level 3 or below, and it's
  deeper than the longest hook range (275) from outside the outer wall,
  so a big boat parked outside can't hook boats in there. Garden
  boulders hurt like normal rocks (5 on contact, then 5 per second
  while pressed against one) — they started out harmless, but a boat
  trapped inside (e.g. after buying Hull upgrades in there) then had no
  way to sink, and on a phone sinking is the only way to reach the
  Restart button. They do use a different collision check than
  everything else: the boat counts as a circle exactly as
  wide as its hull, so the angle you approach at doesn't matter and
  round boulders nudge you into a gap you're close to. Gap widths sit
  halfway between two hull levels' widths, so it's exact: a gap fits
  or it doesn't. Both gardens stay well clear of every driftwood lane,
  show as dotted curves on the minimap, and boats never spawn inside
  one.
- The boat spawns at a random point in the water, re-rolled on every
  restart, so players joining together don't start stacked on one
  spot. The point keeps clear of the shore, every rock, and every
  driftwood lane (the whole lane, since a log will pass through any
  point on it), so nobody spawns into an instant hit. Other players'
  boats aren't avoided; the lake is big enough that it rarely matters.
- **4 driftwood** pieces (up from 2, same reasoning as the rocks) drift
  in a straight line across the world and wrap to the entering edge
  once they cross the opposite one (so "reaching the edge and
  respawning on another edge" is really just the same straight line,
  seamlessly continued) — two move horizontally, two vertically, so
  their paths cross rather than running parallel. Bumping one deals the
  same 5% damage as a rock, same shared cooldown. Unlike rocks,
  driftwood isn't a real obstacle in the sense of blocking movement by
  inertia — it's a **static** Matter body (so a dynamic body like the
  boat still collides with and is physically pushed out of it
  correctly) that gets manually repositioned every frame rather than
  actually being simulated, since its motion needs to be a
  deterministic function of time (see Multiplayer below), not physics.
- Driftwood moves at a fixed **speed** (`DRIFTWOOD_SPEED`, world
  px/sec), not a fixed crossing *time* — the crossing time is derived
  per-piece from that speed and whichever world dimension it actually
  crosses. This matters because the world's size is no longer tied to
  any player's screen (see Screen / world size): a fixed crossing time
  would have made driftwood cross the now-much-bigger world just as
  fast as it used to cross the old screen-sized one, i.e. noticeably
  faster in absolute terms.
- Rocks and driftwood are both **synced across every player for free,
  with zero network traffic** — rocks because they're placed at fixed
  *fractions* of the world (like player/hook positions, see
  Multiplayer) rather than fixed pixels or randomized per-client, so
  every player's independent computation lands in the same spot;
  driftwood the same way, but with its moving fraction computed from
  wall-clock time (`Date.now()`) instead of a fixed constant — see
  Multiplayer below for why that's what makes it synced rather than
  each player seeing their own independent piece of driftwood.

## Player hitbox
- The boat has a rectangular hitbox sized to the hull, running on
  **Matter Physics** — so it's a true rotated rectangle that turns
  together with the boat, not the flat axis-aligned box we had under
  the original Arcade Physics setup.
- Press **H** in-game to toggle a visual outline of the hitbox; you
  can watch it rotate with the boat in real time.

## Hook
- Gear changes with the boat design (purely visual; catching, range and
  speed are the same): the rowboat (hull 0-1) casts a classic red and
  white pear-shaped float; the sailing skiff (2-3) a triple hook with a
  red feather tuft from a rod mounted at its bow;
  the steam warship (4-5) fires a harpoon from its bow launcher on a
  heavier tan rope. The harpoon flies point-first, the launcher shows
  empty until it's reeled back in, and a catch rides skewered on the
  tip. Other players see your gear, and the phone hook button shows
  your current gear.
- Looks: the fishing line is a pale curve from the tip of the rod drawn
  on the boat, sagging to one side as it flies out, pulling taut while reeling
  in, swaying slightly, with a faint shadow so it reads on the water.
  A ripple ring splashes where the hook lands and where it hooks a
  fish. The line and bobber draw above swimming fish; a caught fish
  rides on top of the bobber.
- Click anywhere to cast the hook from the boat toward the clicked
  point. It travels out, then automatically returns to the boat's
  current position (which may have moved while the hook was out).
  Cast/return speed starts deliberately modest — "Hook Speed" is a
  purchasable upgrade (see Upgrade shop below).
- Only one hook can be active at a time — clicking while it's out or
  returning does nothing.
- Range-limited: a cast can't reach further than a fixed distance from
  the boat. Clicking beyond that distance casts to the edge of the
  range in the direction clicked, rather than being ignored. A faint
  circle around the boat shows the current range, and moves with it.
  Starts deliberately short — "Hook Range" is a purchasable upgrade
  (see Upgrade shop below).
- The range is enforced continuously, not just at cast time: if the
  boat moves away while the hook is out (e.g. casting toward where
  the boat just came from), the hook turns back the instant it hits
  the edge of the range circle, rather than being able to trail
  outside it.
- Catches fish and sharks (see below), and can hit other players'
  boats (see Battling below).
- **Spacebar** casts too, but auto-aims: it targets whichever swimming
  fish/shark or other player's (non-sunk) boat is nearest the player's
  own boat, among only those already within hook range. If nothing
  qualifies, pressing it does nothing. Both input methods share the
  same underlying cast — spacebar just picks the target for you
  instead of needing a precise click.

## Fish
- **Shared across every connected player** — one lake-wide pool, not a
  separate population per player. Everyone sees the same fish at the
  same positions, and catching one removes it for everyone, not just
  the catcher. This is the actual point of the feature: a real shared
  resource to compete over, rather than each player quietly fishing
  their own private copy of the lake.
- Up to 200 fish swim in the lake at a time, **total** — up from 120 (an
  area-matched density baseline; itself up from 30, then 10, before
  the world got bigger — see Screen / world size), then bumped further
  by request for noticeably more fish. That cap used to be per-player;
  with two people playing it's now a genuine split of one shared 200,
  not "400 total" — you should still never go more than ~10 seconds
  without a fish somewhere nearby on your own, but that's now shared
  ground, not a guarantee independent of what other players are doing.
- **Three kinds**, each anchored to a fixed spawn point and swimming a
  repeating pattern around it (sizes and speeds are **fixed** world
  values, independent of the lake's size):

  | Kind | Spawn share | Size | Swim pattern | Catch radius | Worth |
  |---|---|---|---|---|---|
  | Minnow | 50% | small (0.65x) | tight, fast, wobbly loop that darts in and out (3s per lap, 25-66 px/s) | 11px (hard) | 1 |
  | Bass | 40% | normal (1x) | the original 30px circle (6s per lap, 31 px/s) | 16px | 2 |
  | Catfish | 10% | big (1.6x) | wide, lazy figure-eight (20s per lap, 15-31 px/s) | 24px (easy) | 5 |

  The kind is picked randomly at spawn and stored on the shared fish
  record, so every player sees the same kind. Fish created before
  kinds existed count as bass.
- Fish are drawn as dark, translucent silhouettes so they read as
  shapes moving under the water's surface, not surface objects. Every
  kind is the same dark shadow while swimming, so you read the kind
  from its size and how it moves.
- Rendered below the boat, so a fish swimming under the boat is
  partially hidden by it rather than drawing on top.
- Catching: while the hook is travelling out toward a click, if it
  passes within that kind's catch radius of a swimming fish, that fish
  is caught — it stops swimming and shows its true colors ("comes
  above water"), and the hook immediately turns around, carrying the
  fish back to the boat. Only one fish can be hooked per cast.
- Art (SVG): while swimming every kind is a dark shadow, told apart by
  silhouette: a slim minnow, a chunky bass, and a catfish with a wide
  head and four long whiskers. Caught, the minnow is a silver tetra
  with neon-cyan stripes and a red tail; the bass a grumpy olive
  largemouth with dark blotches, a spiky dorsal ridge and angry brows;
  the catfish "Old Whiskers", mottled brown with gold edges and three
  rusty hooks still stuck in its lip from anglers who lost him.
- Once delivered to the boat, the fish is removed and the player's
  fish count (see HUD below) goes up by that kind's worth, with a
  "+N" popup floating up from the boat. A repeating timer spawns
  a replacement fish (respecting the fish cap) so the lake's
  population recovers over time.

## Sharks
- A trap disguised as a fish: while swimming, a shark is visually and
  behaviorally identical to a bass (same size silhouette, same
  circling motion) — there's no way to tell a shark from a bass until
  one is caught. Minnows and catfish are always safe, since sharks
  never look like them. Shares the same shared pool as regular fish
  (see Fish above).
- Up to 5 sharks can be out at once (up from 2, same reasoning as the
  fish cap), independent of the fish cap, and — like the fish cap — a
  global total now, not per-player. A timer tries to spawn one every
  30 seconds if under that cap.
- Catching one reveals it: it swaps to a much larger shark sprite — a
  battle-scarred hammerhead, steel blue with red war-paint stripes,
  glowing red eyes, teeth along the hammer, and a snapped harpoon in
  its back — and rides the hook back to the boat the same way.
- Delivery is a punishment, not a reward: when the shark sprite
  reaches the boat, it deals 20 damage plus 5 per Hull upgrade level
  (20, 25, ... 45 at level 5) and stuns the boat (controls locked,
  boat tinted red) for 1 second. No fish is added to the count. The
  extra 5 per level matches the Hull's +25 max health per level, so a
  shark always takes exactly 20% of your max health: a bigger hull
  shrugs off rocks and hooks, but not sharks.
- While stunned, a "Shark Attack" callout appears above the boat, for
  exactly as long as the stun lasts.

## Fart bombs
- Once your Hull is maxed (level 5), the Hull shop button turns into a
  **Fart Bomb** button (icon: a green catfish-bomb with a lit fuse,
  leaking stink). Each bomb costs a flat 30 fish.
- Pressing it drops a bomb just behind your boat. It sits still in the
  water looking exactly like a catfish's shadow, rocking gently in
  place. Only you can tell it's yours: your own bombs show as a green
  shadow, and your hook and auto-aim pass over them.
- Up to 3 of your bombs can be out at once; the button's bar shows how
  many you have left to drop (gold = ready). A slot comes back when a
  bomb goes off or fizzles out after 2 minutes. Your bombs also vanish
  if you leave the game.
- Whoever hooks one (a real player or a bot) reels in a bloated,
  green, fuse-lit stink-fish trailing gas. When it reaches their boat
  it bursts into a green gas cloud: they're stunned for 2 seconds (boat
  tinted green, "Pee-yew!" above it) and lose **half their max
  health**. Two bombs sink a full-health boat. Other players see the
  cloud around the gassed boat too.
- Bots at max hull drop bombs too (tanks most often). A bot's bombs exist
  only in your game, like the bots themselves, and hurt you and other
  bots. Bots fall for bombs (but never their own).

## HUD
- A fixed screen overlay (`setScrollFactor(0)` on every HUD element,
  see Camera and minimap above) rather than baked into the top of the
  world's border the way it used to be — it stays in place as the
  camera follows the boat around the world.
- A small box in the top-left corner shows "Fish: N" — the running
  count of fish the player has caught.
- **Leaderboard** ("Top Fishers"), right under it: the three players
  currently in the lake with the most fish, with gold/silver/bronze
  medals, nicknames (cut to 10 characters; "Player" if none) and fish
  counts. Your own row is yellow, marked "(you)" if you set a nickname.
  If you're not in the top 3, an extra line under a divider shows your
  rank, e.g. "#5 Karol (you) 12". It's live, built from the fish counts
  every boat already syncs (no extra database data), refreshed twice a
  second; players drop off when they leave. It doesn't remember past
  games — an all-time board would need new database storage and rules.

## Upgrade shop
- A row of icon buttons along the top-right of the HUD, bought with
  caught fish. Each button shows an icon and its fish cost (no text
  label — the icon alone identifies the upgrade), and dims when it
  can't currently be bought (not enough fish, or — for Repair
  specifically — the boat is already at full health).
- **Progress bars:** under each icon, a segmented bar shows how far that
  upgrade is toward its max, one segment per level, gold when bought
  (Boat Speed 6, Hook Range 6, Hook Speed 6, Hull 5). Repair's bar shows
  current health instead (green/orange/red), i.e. how much a repair
  would restore. Icons: a life ring (Repair), a propeller (Boat Speed),
  a rod casting far (Hook Range), a hook with a lightning bolt (Hook
  Speed), a plank shield (Hull).
- **Rising prices:** every purchase of a permanent upgrade (Boat
  Speed, Hook Range, Hook Speed) raises that upgrade's own price by 2
  fish (5, 7, 9, 11...), so stacking one upgrade gets steadily harder.
  Added once fish kinds pushed the average catch to ~1.8 fish and flat
  prices made upgrades come too fast. Repair stays at a flat 3: it's a
  heal, not a permanent boost. Prices reset on restart, along with the
  upgrades themselves. A maxed-out upgrade shows "Max" instead of a price.
- Current upgrades (starting prices):
  - **Repair** (3 fish): restores the boat to full health. Only
    purchasable when damaged.
  - **Boat Speed** (5 fish, +2 each time): permanently raises boat
    speed by 15px/sec. Capped at 6 purchases (100 up to 190 px/sec).
  - **Hook Range** (5 fish, +2 each time): permanently raises the hook's max cast
    range by 25px; the faint range circle grows to match immediately,
    and the camera eases out slightly to keep it on screen (see Camera
    and minimap below). Capped at 6 purchases — past that, even the
    camera's maximum zoom-out can't keep the circle fully on screen, so
    the shop stops offering it rather than let the circle start clipping
    again.
  - **Hook Speed** (5 fish, +2 each time): permanently raises hook
    cast/return speed by 50px/sec. Capped at 6 purchases (300 up to
    600 px/sec).
  - **Hull** (5 fish, +2 each time, shield icon): a bigger, tougher,
    slower boat. Capped at 5 purchases. Each one:
    - adds 25 max health (100 up to 225), and scales current health up
      by the same ratio so the bar stays at the same fullness (50/100
      becomes 62.5/125);
    - grows the boat 12% (up to 1.6x), hitbox included — so it's easier
      to hit with other players' hooks and harder to squeeze past
      obstacles;
    - multiplies speed by 0.88 (down to ~0.53x). This applies on top of
      Boat Speed upgrades, so a maxed hull with plenty of speed
      upgrades still moves at a pace that looks believable for its size
      (e.g. with 6 speed upgrades: 190 px/s small vs. 100 px/s maxed).
    Other players see your hull level: bigger boat, and a health bar
    scaled to your real max. Once maxed, the button becomes the Fart
    Bomb button (see Fart bombs above). (Planned follow-up: a rock garden with gaps
    only small boats fit through, as a refuge from big ones.)
- The row is right-aligned and lays itself out from however many
  upgrades are defined, so adding more later doesn't need repositioning.
- Clicking anywhere in the top HUD strip (not just on a button) never
  casts the hook, so clicks on the shop can't accidentally do both.

## Multiplayer
- Every player who loads the game shares the same lake and sees every
  other connected player's boat moving in real time — position,
  rotation, and health, synced through Firebase Realtime Database (a
  free hosted service; no server of our own to run or deploy).
- Each tab signs in silently with Firebase Anonymous Auth, and the
  resulting uid is the player ID. It's kept for the life of the tab, so
  refreshing keeps controlling the same boat rather than spawning a new
  one, while a second tab is a second boat. (If sign-in fails, a random
  ID remembered in `localStorage` is used instead.) Your own boat writes its
  state (`nx`, `ny`, `rotation`, `health`, `fishCount`, `sunk`,
  `hookOut`, `hookNx`, `hookNy`, `nickname`) to `/players/{yourId}`
  about 10 times/sec; every other player's boat is rendered directly
  from that same shared path.
- **Positions travel as a fraction of the world (0..1 per axis), not as
  pixels.** This dates from when every player's lake was sized to their
  own window (a phone's far smaller than a desktop's), where a fraction
  was the only way "40% across, 60% down" could mean the same spot for
  everyone. Now that `WORLD_WIDTH`/`WORLD_HEIGHT` is one fixed size
  shared by every player (see Screen / world size), a fraction and a
  raw world-pixel coordinate are equivalent up to a constant scale
  factor — kept as a fraction anyway since rocks/driftwood already use
  the same mechanism, and it meant this code needed zero changes when
  the world stopped being screen-sized. Each client converts to and
  from world pixel space on send/receive (`toLakeFraction()` /
  `fromLakeFraction()`).
- This also means the old trade-off here — relative distances not
  being perfectly identical between a phone and a desktop player, since
  their lakes differed in aspect ratio as well as size — no longer
  applies. Every player now shares the literal same world, so "two
  boat-lengths to the left" means exactly the same thing to everyone.
- Remote boats are plain visuals for now (no physics body, can't be
  bumped into) — a canoe sprite, a floating health bar identical in
  style to your own, and a small label above it so players can tell
  boats apart (your own has no label). Rendered at the same fixed
  `WORLD_OBJECT_SCALE` as your own boat — previously each viewer
  rendered remote boats at their *own* `UI_SCALE`, a per-viewer
  approximation rather than a real synced size, which stopped making
  sense once boats have one actual fixed size in the world. The label
  shows the other player's **nickname** (set on the title screen, see
  Title screen above), or "Player" if they left it blank — including
  for a record synced by an older build with no `nickname` field at
  all, which reads the same as an empty one. A remote boat's texture
  swaps to the sunk sprite once it reports `sunk: true`, the same way
  the local boat does.
- The label's font size starts from a bigger base on touch devices (14
  vs 10) before `TOUCH_UI_SCALE`'s own floor is applied
  (`REMOTE_LABEL_FONT_BASE`) — a nickname is something a player
  actually needs to read, not just decorative HUD chrome, so relying
  on `TOUCH_UI_SCALE`'s floor alone (landing around 9px on a short
  phone screen) wasn't enough once it was reported as too small to
  read in practice. Desktop is unaffected, since the bigger base only
  applies when `IS_TOUCH_DEVICE` is true.
- **Hooks are synced too**: a cast in flight is drawn on every other
  player's screen exactly as it is on the caster's — hook sprite plus
  the rope line back to their boat — so you can see an opponent
  reaching for a fish, or for you. A hook is hidden once its owner
  reports `hookOut: false` or sinks (`sinkBoat()` explicitly clears
  `hookOut`, or a hook caught mid-flight would hang frozen on other
  screens forever). What's *on* the hook isn't synced yet — a remote
  hook dragging a fish or shark home looks like a bare hook.
- If a player's tab closes or loses connection, Firebase's
  `onDisconnect()` removes their entry automatically, and their boat
  disappears for everyone else. Restarting your own boat (R, or a
  fresh sink) cleans up and re-registers the same player ID rather than
  leaving a duplicate behind.
- **Fish and sharks are a shared pool, synced with almost no ongoing
  network traffic** — the same "compute position from `serverNow()`"
  trick driftwood uses above, applied to something that gets created
  and destroyed instead of just moving forever. Only two events ever
  touch Firebase: a fish's *spawn* (its orbit center, direction,
  starting angle, and spawn time are pushed once, when it's born) and
  its *catch* (the record is deleted once, when a hook reaches it). Its
  live position in between is never written or read — every client
  independently computes the identical position from those spawn
  parameters plus elapsed wall-clock time, exactly like driftwood.
  Every connected player's spawn timers keep running and independently
  check the *shared* population against the cap before adding one —
  there's no single elected "spawner" — which converges to effectively
  one spawner in practice, since a push echoes back to every client
  (including whoever sent it) fast enough that the next timer tick
  already sees the top-up'd count. A brief double-spawn right at the
  cap boundary, or right as a new player's listener is still catching
  up, is possible but rare, harmless, and self-correcting (nothing
  but a catch ever removes a fish) — an accepted trade-off rather than
  something worth a leader-election scheme. Catching is optimistic too:
  claiming a fish just deletes its record, without a transaction, so a
  genuinely simultaneous catch by two players could in theory let both
  register locally — same low-stakes risk tolerance as the hit/steal
  system below. Restarting your own boat never deletes shared fish
  data (only your own `/players` record) — the pool is nobody's to
  own, and a restarting or newly-joining client just re-syncs its
  local sprites from whatever's already there, the same way it already
  recovers every other connected player's boat on load. Fish *count*
  (your own catches) is also synced separately (see Battling below),
  purely so opponents know how much they stand to steal.
- **Rocks and driftwood are synced too, without writing their own state
  to Firebase at all** (see Hazards above for what they look like).
  Rocks are placed at fixed lake *fractions* — the exact same `nx`/`ny`
  trick used for player and hook positions above — so every player's
  independently computed layout lands in the same relative spot without
  writing anything to the database, since a rock that never moves has
  nothing to keep in sync at runtime. Driftwood extends the same trick
  to something moving: its position is a fraction that's a deterministic
  function of `serverNow()` (see below) rather than a fixed constant, or
  "time since this client's own scene started" (which differs by
  whenever each player happened to load the page or last restart) — no
  writes, no reads of driftwood's own data, no latency to hide with
  interpolation. The trade-off: it only works because driftwood's motion
  is simple and fully predictable (constant speed, constant direction,
  no player input involved) — this approach couldn't sync something
  whose path depends on what a player
  does, the way boats and hooks do, which is exactly why those still
  go through Firebase instead.
- **`serverNow()`, not raw `Date.now()`, is what driftwood and fish
  actually use for "now."** Every wall-clock-deterministic formula above
  assumed every device's clock read the same real moment — true enough
  for two browser tabs sharing one computer's system clock (which is
  all that was tested at first), but false across genuinely different
  devices, confirmed by a real phone and a real computer rendering the
  same drifting log in visibly different places. Firebase's Realtime
  Database exposes a live `.info/serverTimeOffset` path — this client's
  clock's own difference from the server's — and `serverNow()` is just
  `Date.now()` corrected by that offset. Every device's own bias cancels
  out of the elapsed-time formulas once both the spawn timestamp and
  "now" are measured against the same server clock instead of each
  device's own. This is the one place these "zero ongoing traffic" sync
  tricks read from Firebase at all — a single small live value, not
  driftwood/fish's own position data.
- **Remote boats smoothly interpolate rather than snapping.** Boat
  positions sync ~10x/sec (`NETWORK_SYNC_INTERVAL_MS`), and directly
  jumping the sprite to each new position on arrival read as visibly
  choppy. A synced update now just records a target position/rotation;
  every frame, the sprite eases toward that target (`Phaser.Math.Linear`
  for position, the angle-aware `Phaser.Math.Angle.RotateTo` for
  rotation, so a boat turning past ±180° takes the short way around).
  Everything anchored to "where the boat visually is" — its nickname
  label, health bar, hook/rope — is redrawn from the sprite's current
  eased position each frame too, so it stays visually attached to the
  gliding boat instead of jumping ahead of it.
- Database access is locked down by `database.rules.json` (see
  Backend below): only signed-in players can read or write, and each
  player can only change their own boat.

## Bots
- So the lake never feels empty, computer-controlled boats fill it up to
  6 boats in total (you + real players + bots). When a real player
  joins, a bot leaves; when they go, it comes back.
- Bots exist only in your own game: they aren't in the shared database,
  so each player has their own crew and other players never see yours.
  Their names (fishing puns like "Salty Sam", "Bobber Bob") are shown in
  light blue, on their boats and on the leaderboard.
- Each bot starts with a random boat (hull level 0-3: rowboat or skiff,
  with the matching gear) and fishes like a player: sails to a nearby fish,
  steering around rock clusters and staying out of the rock gardens,
  casts, and sometimes misses (70% catch chance, a 2.5-5s pause between
  casts — roughly a human's pace). A fish a bot catches disappears only
  in your game and swims back after 30 seconds; the shared fish pool is
  never touched.
- Bots spend their fish in the same shop as you (same prices, +2 per
  purchase, same caps), at most one purchase every 1.5 seconds: a repair
  first if they're under half health, otherwise they save up for one
  upgrade, buy it, then pick the next. Each bot has a personality that
  weights its picks: anglers favor hook range and hook speed,
  speedsters boat speed, tanks the hull, balanced bots spread out. The
  upgrades really apply (a bot that buys enough hull becomes the
  warship and fires harpoons), and a light blue "Hull ↑" style popup
  over the bot shows each purchase. Once a bot's hull is maxed it can
  also spend 30 fish on a fart bomb, dropped secretly (no popup). A sunk
  bot comes back like a new
  player: no fish, no upgrades, a random starting hull.
- About half the bots are aggressive: every 8-14 seconds, if you're in
  range, they hook you like a real player would (10 damage, steal up to
  2 fish). You can hook any bot back to steal its fish; enough hits sink
  it, and it returns 5 seconds later somewhere else, empty-handed.

## Battling
- Hooking another player's boat (instead of a fish) deals 10% damage
  and steals up to 2 of their caught fish — piracy, not fishing.
- Detection is entirely client-side on the attacker: since every
  player's boat position is already synced (see Multiplayer above),
  the attacker's own hook checks its distance to each remote boat the
  same way it checks for fish, and turns back the instant it's close
  enough to one — one hit per cast, same as catching a fish, and nothing
  rides back on the hook (a hit is a tag, not a catch).
- Ownership stays with the victim: rather than the attacker directly
  editing the victim's health/fish count in the shared database (which
  would fight with the victim's own periodic self-sync), the attacker
  drops a message in the victim's personal "hits" inbox saying how many
  fish it's taking. The victim applies the damage and fish loss to
  their own state the next time they're connected, and shows the
  "Ouch" callout above their own boat — the same "you own your own
  data" model as everything else each player syncs about themself. A
  sunk boat can't be hit (no health or fish left to take).
- The fish-steal amount is decided from the victim's last-known synced
  fish count, since the attacker only has that, not real-time access
  to the victim's true count — a small window for imprecision under
  simultaneous multi-attacker edge cases, acceptable for a casual game
  rather than something worth a full request/response handshake over.
- If the victim is offline when hit, the message just waits in their
  inbox and gets applied automatically next time they reconnect.

## Mobile / touch controls
- Detected once at load (`IS_TOUCH_DEVICE`, based on
  `navigator.maxTouchPoints`/`ontouchstart`) — a touch device gets a
  virtual joystick and a hook button in place of WASD and click-to-aim;
  a mouse/desktop browser sees neither and plays exactly as before.
- **Joystick** (bottom-left): a translucent base ring plus a stick that
  follows the drag, clamped to the base's radius. Only provides a
  *direction*, the same way WASD does — dragging further doesn't move
  the boat any faster, it's not an analog throttle. A small deadzone
  near the center avoids jitter from an almost-still thumb. Supports
  one active touch at a time; a second finger on the joystick's own
  base is ignored (tracked by that first touch's pointer id) until the
  first lets go.
- **Hook button** (bottom-right): casts using the same nearest-thing-
  in-range auto-aim as the spacebar (see Hook above) — there's no
  precise "point and click" equivalent on a touchscreen, so the button
  just fishes at whatever's closest, fish/shark/other-player boat
  alike. Does nothing if nothing's in range.
- Both are real Phaser objects drawn on the canvas at a fixed screen
  position (same convention as the rest of the HUD), not HTML/CSS
  elements, and support simultaneous multi-touch (joystick held down
  while tapping the hook button) via `activePointers: 3` in the Phaser
  config.
- **Landscape only**: a full-screen "please rotate your device"
  overlay blocks play in portrait. Above the text, an animated phone
  icon turns a quarter-turn sideways next to a curved arrow, so the
  instruction is clear at a glance (the animation is skipped for
  players with reduced motion turned on). It's shown via a CSS media query that
  only matches touch-primary devices (`hover: none` and
  `pointer: coarse`), so a narrow desktop browser window never
  triggers it. Since WIDTH/HEIGHT are captured once at load (see
  Screen / world size below) and a phone will almost always load the
  page in portrait first, the page reloads itself the moment the
  device is actually rotated to landscape, rather than trying to
  live-resize the already-running game with the wrong dimensions.
- **Scaling for small screens — HUD only now**: every fixed-pixel HUD
  size (buttons, joystick, font sizes...) was originally tuned looking
  at a normal desktop browser window. A phone in landscape is much
  shorter, so without any correction those same fixed sizes eat a far
  bigger fraction of the smaller screen. `UI_SCALE` (computed once from
  `HEIGHT` against an 800px reference, capped at 1) scales HUD sizing
  down so a short screen keeps the same *proportions* a normal desktop
  window already has. Capping at 1 means a normal-height desktop window
  is completely unaffected. This used to apply to the boat/rock/fish/
  hook/border too, back when the visible lake *was* the screen (see
  Screen / world size and Camera and minimap) — now that the world is a
  fixed size shared by everyone, those all use a fixed
  `WORLD_OBJECT_SCALE` instead (always 1, the same for every player
  regardless of screen), and `UI_SCALE`/`TOUCH_UI_SCALE` are reserved
  for genuinely screen-space HUD.
- The baked pixel art itself (boat, rock, fish, shark, hook — anything
  `generateTexture()`s a hand-drawn shape) is never regenerated at a
  different resolution; several of those have hand-tuned absolute
  offsets internally (e.g. the canoe hull's points) that would distort
  if the drawing math were scaled but the offsets weren't. Instead each
  sprite is displayed via `.setScale(WORLD_OBJECT_SCALE)`, and the
  matching Matter physics body (hitbox rectangle, rock's collision
  circle) is separately sized by the same factor so the (invisible)
  collision area lines up with the sprite.
- The lake background is a small repeating water tile (a `TileSprite`)
  plus a land ring (border/beach/grass, with pine trees) drawn directly
  into the scene rather than baked to a texture — see Screen / world
  size and the code comments on `createWaterTileTexture()`/
  `createBorderGraphics()` for why a world this size can't be one
  baked image the way the old screen-sized lake was (a `WORLD_WIDTH` x
  `WORLD_HEIGHT` raster texture would be tens of MB, a real risk on
  lower-end mobile GPUs). Border/beach thickness is a fixed world
  constant now, not `UI_SCALE`'d, since the border no longer needs to
  shrink to fit a smaller screen — the screen is just a window into the
  same-sized-for-everyone world.
- **`TOUCH_UI_SCALE`**: a second scale factor, used only for the things
  a finger actually has to repeatedly hit — joystick, hook button,
  restart button, the title screen's Controls button. Plain `UI_SCALE`
  shrinks these right alongside HUD art, which on a short phone screen
  reads as "too small to tap" well before the layout looks crowded (a
  fingertip doesn't get smaller with the screen). It's `UI_SCALE`
  floored at `0.85` on touch devices (`Math.max(UI_SCALE, 0.85)`), so
  it never shrinks past that regardless of how short the screen is;
  non-touch devices get plain `UI_SCALE` (no floor), so desktop sizing
  is unaffected.
- The title screen's whole vertical layout (nickname input, Play,
  "press any key", Controls) is a shrink-to-fit sequential stack — see
  Title screen above for the full explanation and the real-phone bug
  that motivated it.
- The upgrade shop buttons use `TOUCH_UI_SCALE` too, and dropped their
  text label (e.g. "Boat Speed") entirely — the icon alone identifies
  the upgrade. Three stacked elements (icon/label/cost) in a small
  button read as illegible on a phone; two elements (icon/cost) leaves
  room for a properly-sized icon instead. (This used to also need a
  note about the row spilling past a HUD-reserved border on a short
  screen — moot now that the HUD is a fixed screen overlay with no
  world border behind it at all, see Camera and minimap.)

## Out of scope for MVP (future ideas)
- More upgrades beyond the four above.
- Increasing cost per purchase (upgrades are currently a flat price
  every time, not scaling with how many times you've bought them).
- Syncing fish/sharks so all players compete for the same shared pool
  instead of independent copies.
- Syncing what's *on* a remote hook (a caught fish/shark riding it home
  currently shows as a bare hook to other players).
- Smoothing/interpolating remote boat movement between network updates
  instead of snapping directly to the latest reported position.
- A more authoritative/anti-cheat-resistant battling model (currently
  trusts the attacker's client to report an honest steal amount).
- Live-resizing/re-orienting an already-running game instead of
  reloading (see Mobile / touch controls above).
- More obstacle variety (moving rocks, lily pads, obstacles that push
  the boat instead of just damaging it) or other boats as obstacles.
- Day/night cycle or weather affecting water appearance.
- Sound effects (paddle splash, ambient lake sounds) and music.
- Optical camera zoom (currently 1x always — see Camera and minimap;
  the "zoomed in" feeling comes from the world being bigger than the
  viewport, not from magnifying anything).
- Fish/rocks/driftwood on the minimap (currently just the world
  boundary and player dots, by design — see Camera and minimap).
- Proper lake-shaped collision (currently a rectangle inset from the
  world edges, not a natural lake silhouette).
- Score, objectives, or a proper win condition.
- More hazards (multiple rocks, moving obstacles).
- Anything beyond "sink and restart" at 0% health (e.g. a death
  animation, a delay before the restart prompt appears, a score/best-
  time tracker).

## Controls
| Key | Action |
|-----|--------|
| W   | Move up |
| A   | Move left |
| S   | Move down |
| D   | Move right |
| Click | Cast the hook toward the clicked point — catches fish, or hits another player's boat if it's closer |
| Space | Cast the hook at the nearest catchable thing in range (fish/shark/player) automatically |
| H   | Toggle hitbox debug view |
| M   | Mute / unmute the music (same as the speaker button) |
| R   | Restart the game |
| Restart button | Same as R — click/tap it after sinking to restart |

Diagonal movement (e.g. W+D) is supported and normalized so diagonal
speed matches straight-line speed. Controls are disabled once the
boat has sunk (health hits 0) until the player restarts.

On a touch device, the joystick (bottom-left) and hook button
(bottom-right) replace WASD and Click respectively — see Mobile /
touch controls above. Space and H have no touch equivalent (H is a
debug convenience); R's job is covered instead by the Restart button
that appears after sinking (see Sinking / game over above), which
works by tap or click for anyone, not just touch devices. The HTML
hint bar listing these keys is hidden entirely on touch devices, since
every control it names is keyboard-or-mouse only and it otherwise
overlaps the lake on a short screen.

## Screen / world size
- **Viewport vs. world**: `WIDTH`/`HEIGHT` (the actual browser window
  size at load, `window.innerWidth`/`innerHeight`) is the *viewport* —
  what this player can see. It no longer doubles as the lake's size.
  The canvas genuinely fills the screen either way — no letterbox
  bars, no cropping.
- **World**: a single fixed lake size, `WORLD_WIDTH` x `WORLD_HEIGHT`
  (~4200x2800 — `WORLD_REFERENCE_W/H` times `WORLD_SIZE_MULTIPLIER`,
  currently 3.5x), the same for every player regardless of their own
  screen. This is what makes the .io-game feel possible (see Camera
  below) and is also what let multiplayer position sync stay exactly
  as it was — see Multiplayer.
- Land border thickness: 60px, equal on all four sides now. The old
  version had a taller top border specifically to reserve space for
  the HUD baked into the lake texture itself; the HUD is a genuine
  screen-space overlay now (see Camera below), so that reason is gone.
- World-space sizes (boat, hitbox, rocks, driftwood, hook range, fish,
  health bar, etc.) are all **fixed constants**, the same for every
  player — see `WORLD_OBJECT_SCALE` in the code. Previously these used
  `UI_SCALE` (shrinking to fit a short screen) because the world *was*
  the screen; now the world is a fixed size everyone shares, so there's
  nothing to shrink to fit. `UI_SCALE`/`TOUCH_UI_SCALE` still exist and
  are still used, but only for genuinely screen-space HUD (buttons,
  joystick, text, nickname input, title screen).
- Trade-off: sizing happens once at load. Resizing the browser window
  afterward doesn't live-resize the game; reloading the page does. On
  a touch device that loaded in portrait, rotating to landscape
  triggers exactly that reload automatically (see Mobile / touch
  controls above) so this trade-off doesn't leave the game stuck at
  the wrong shape.

## Camera and minimap
- The camera follows the boat around the world (`Phaser.Cameras.Scene2D`,
  `startFollow` with a small lerp for smooth trailing rather than a
  rigid snap), clamped to the world's bounds — .io-game style: the
  player sees only a zoomed-in slice of a much bigger lake, not the
  whole thing at once. The base zoom is 1 (boat size, hitboxes, etc.
  all read the same as before this existed) — the "zoomed in" feeling
  mostly comes from the world being bigger than the viewport, not from
  magnifying anything.
- **Range-triggered zoom-out**: the one exception to "no optical zoom."
  The Hook Range upgrade (see Upgrade shop below) grows `this.hookRange`,
  and its faint range circle is drawn in world pixels — on a world
  bigger than the viewport, a big enough range eventually runs the
  circle off the edge of the screen, worst on mobile where the viewport
  is smallest. `updateRangeZoom()` solves directly for the camera zoom
  that keeps the circle inside the smaller screen dimension (with a
  margin), floored at `MIN_RANGE_ZOOM` (0.5) so a heavily upgraded player
  doesn't zoom the whole game out to nothing. It eases in via Phaser's
  `Camera.zoomTo()` whenever Hook Range is purchased. That same floor is
  why the upgrade is capped at `UPGRADE_RANGE_MAX_PURCHASES` (6, see
  Upgrade shop) rather than repeatable forever — past 6 purchases, even
  the maximum zoom-out can't keep the growing circle fully on screen,
  reported as a real issue on a phone after real-world testing.
- **Two cameras**: `this.cameras.main` follows the boat and is the only
  one that ever zooms; `this.uiCamera` is a second camera added at the
  same viewport, permanently at zoom 1 and never scrolled, dedicated to
  the HUD. This exists because Phaser's `setScrollFactor(0)` only
  cancels a camera's *pan*, not its *zoom* — a scrollFactor(0) object on
  a single zoomed camera still shrinks *and* drifts toward the screen
  center (zoom scales around the camera's center), which broke HUD edge
  alignment the first time range-triggered zoom shipped. Every HUD
  element (fish count, upgrade shop, joystick, hook button, restart
  button, minimap) is claimed by `uiCamera` and hidden from `main`;
  everything else is the reverse. The split for objects that exist from
  the start happens once in `create()`, keyed off `.setScrollFactor(0)`
  (already the existing "this is HUD" marker in this file); objects
  created later at runtime (fish/sharks via `spawnSwimmer()`, remote
  players via `addRemoteBoat()`) call `uiCamera.ignore()` on themselves
  individually right after creation, since they didn't exist for that
  one-time split. One knock-on fix this required: `pointer.worldX/Y`
  reflect whichever camera Phaser last hit-tested the pointer against,
  which with two overlapping full-screen cameras is no longer reliably
  the main one — the desktop click-to-cast handler now asks
  `cameras.main.getWorldPoint(pointer.x, pointer.y)` explicitly instead.
- The HUD (fish count, upgrade shop, joystick, hook button, restart
  button, minimap) is pinned to the screen via Phaser's
  `setScrollFactor(0)` on every HUD element (see "Two cameras" above for
  why that alone isn't sufficient once the camera can zoom), so it stays
  fixed in place and at a constant size while the world scrolls and
  zooms underneath.
- **Minimap**: top-right, stacked below the upgrade-shop row (clear of
  the touch joystick/hook button in the bottom corners). Deliberately
  minimal — the world's boundary plus one dot per player (yours vs.
  everyone else's, in different colors), no fish/rocks/driftwood.
  Hand-drawn (a `Graphics` object cleared and redrawn every frame from
  live positions, the same pattern already used for the health bar and
  hook-range circle) rather than rendering a scaled-down view of the
  world through a third camera — a camera-based minimap would need its
  own explicit "ignore" list of every other game object to hit that same
  minimal scope; drawing exactly what's wanted directly is simpler and
  has no such list to keep in sync as new object types get added later.
  (It's still just claimed by `uiCamera` like the rest of the HUD, same
  as everything above — the "no camera" choice here is specifically
  about not using one to *render the minimap's own content*.)

## Backend
- Firebase Realtime Database (free tier), used purely for player-state
  sync — see Multiplayer above. Config lives inline in `index.html`;
  the API key is a client identifier, not a secret, so it's fine to
  ship in the page source. What actually protects the data is
  `database.rules.json`, pasted into the Firebase console (Realtime
  Database > Rules): sign-in required everywhere, players write only
  their own `/players/{uid}` and read only their own `/hits/{uid}`,
  fish can be created or caught but not edited, and every field is
  type/range-checked. It stops vandalism, not cheating: there's no
  server-side game logic, so a player can still fake their own stats.
- Firebase Authentication with the Anonymous provider enabled (required
  by the rules above).

This doc is the source of truth for scope. When we add a feature, it
should get a line here first so we don't lose track of what "done" means.
