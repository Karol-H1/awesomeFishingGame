# Architecture

## Stack
- **Phaser 3** (loaded via CDN, currently v3.70.0) — handles the game
  loop, rendering, input, and physics.
- **Matter Physics** (Phaser's Matter.js integration) — handles the
  boat's and rock's collision bodies. We migrated to this from
  Phaser's other physics system, Arcade Physics, specifically to get
  rotated rectangular hitboxes (see "Boat hitbox" below).
- **Vanilla JavaScript** — no build step required. Everything currently
  lives in a single `index.html` for simplicity while the project is
  small.

## File structure (current)
```
index.html          - The entire game: HTML shell + Phaser game code
database.rules.json  - Firebase Realtime Database security rules (pasted into the console)
TEXTURES.md          - Art brief: every texture's key, size, facing, and hitbox
tools/               - make_shore_svgs.py: generates the water/shore/corner SVGs
assets/textures/     - Real art files (PNG/SVG), hooked up in TEXTURE_SPECS
assets/audio/        - Music (luster-theme.wav, by Luster)
GAME_DESIGN.md       - What the game is and what's in/out of scope
ARCHITECTURE.md      - This file
TODO.md              - Running list of planned work
README.md            - How to run the project
```

As the game grows, the plan is to split `index.html`'s inline script
into separate files, e.g.:
```
index.html
/src
  main.js            - Phaser config + game bootstrap
  scenes/
    MainScene.js
  entities/
    Boat.js
  assets/            - Real art/audio assets, once we add them
```
This split isn't needed yet — a single file is easier to review and
run for an MVP this size. We'll do the split once there's more than
one scene, or once we bring in real image/audio assets and need a
bundler (e.g. Vite) to serve them.

## How the current code works
- **`MainScene`** is the only Phaser Scene.
- **`preload()`** doesn't load any image files. Instead it procedurally
  draws most sprites (canoe, rock, fish, shark, hook, driftwood, a small
  repeating water tile) using `Phaser.GameObjects.Graphics`, then bakes
  each into a texture with `generateTexture()`. This keeps the MVP
  asset-free while still looking intentional. Swapping these for
  hand-drawn art later just means loading images in `preload()` instead
  — the rest of the code doesn't change. The land border/beach/grass
  ring is the one exception — see Lake background layering below for
  why that one is drawn live instead of baked.
- **`create()`** places the water `TileSprite` and border `Graphics`,
  spawns the boat as a Matter Physics sprite, and — importantly — sets
  the **physics world bounds** to be inset from the *world's* edges
  (`WORLD_WIDTH`/`WORLD_HEIGHT`, not the browser window) by the
  land-border thickness. Matter models this as static invisible walls
  around that inset rectangle, which is what stops the boat from ever
  driving onto land — no manual clamping code needed. It also sets up
  the main camera to follow the boat around that same world — see the
  Camera and minimap section of GAME_DESIGN.md for why the world is a
  fixed size independent of the browser window at all.
- **`update()`** reads WASD state every frame, computes a normalized
  velocity vector (so diagonal movement isn't faster than
  straight-line movement), applies it, and rotates the boat to face
  its direction of travel. It also redraws the hitbox debug outline
  when that view is toggled on.

## Boat hitbox
- `boat.setRectangle(HITBOX_W, HITBOX_H)` gives the boat a rectangular
  **Matter** body sized to the hull (constants at the top of the file,
  next to the texture size they're derived from, so they're easy to
  keep in sync if the art changes). Because Matter tracks body angle
  natively, this rectangle rotates together with the sprite — solving
  the limitation we had under Arcade Physics, where hitboxes were
  always axis-aligned regardless of how the sprite was rotated.
- `boat.setFixedRotation()` stops Matter's own physics (e.g. a
  glancing bump off the rock) from spinning the body on its own. We
  still fully control rotation ourselves each frame in `update()`
  (`boat.rotation = Math.atan2(vy, vx)`) — fixed rotation only blocks
  *physics-driven* spin, not our manual assignment.
- Press **H** at runtime to toggle a red outline showing the current
  hitbox. It's drawn from `boat.body.vertices`, which Matter keeps
  updated in world space as the body rotates — so the outline visibly
  turns with the boat, which is the whole point of this migration.
- One trade-off worth knowing: Matter velocity is expressed **per
  simulation step**, not per second like Arcade's. We divide our
  desired `BOAT_SPEED` (in px/sec) by 60 before calling
  `setVelocity()` to compensate — see the comment in `update()`.

## Health bar
- `boat.health` is a plain number property on the sprite (0-100), not
  a separate class — simplest thing that works at this scale.
- The bar itself is a `Graphics` object cleared and redrawn every
  frame in `drawHealthBar()`, positioned from `boat.x`/`boat.y` plus a
  fixed offset. It's deliberately **not** parented to the boat sprite
  or rotated with it, so it stays level and readable regardless of
  which way the boat is facing.
- Width is capped to `HEALTH_BAR_WIDTH` (currently reuses `HITBOX_W`)
  so it can never visually exceed the boat's own length, per the
  design constraint.

## Sinking / game over / restart
- `sinkBoat()` swaps the boat's texture to `sunkTexture` (fisherman +
  ripples, no hull) via `setTexture()`. This is why `createSunkTexture()`
  reuses the exact same canvas size and `seatX`/fisherman coordinates
  as `createCanoeTexture()` — same anchor, so the swap doesn't cause a
  visual jump. It's the cheapest way to fake "part of the sprite
  disappearing" without needing separate layered sprites.
- `this.gameOver` is a simple flag checked at the top of `update()`
  (early return) to disable movement/rotation once true. The
  hitbox-view and health-bar graphics are also cleared once at sink
  time rather than kept redrawing an irrelevant state.
- Restart uses Phaser's built-in `this.scene.restart()`, which reruns
  the full scene lifecycle (`preload` → `create`) as if starting fresh.
  This is why sinking doesn't need any manual "reset all the state"
  code — a restart just throws away the old scene and builds a new
  one from scratch.

## Obstacles: rocks and driftwood
- Both are **static** Matter bodies (`matter.add.image(...)` +
  `setCircle()`/`setRectangle()` + `setStatic(true)`) — "static" here
  means Matter never moves them under its own physics, not that their
  on-screen position can't change (see driftwood below).
- Rocks: a circular body (`setCircle(ROCK_RADIUS)`), a good cheap fit
  since they never turn. `ROCK_POSITIONS` places 5 of them at fixed
  lake fractions (see Lake background layering's fraction discussion,
  or GAME_DESIGN.md's Multiplayer section for the full reasoning).
- Driftwood: a rectangular body (`setRectangle(...)`), created once at
  a placeholder position and then genuinely repositioned every frame
  in `updateDriftwood()` via `setPosition()` — the standard Matter.js
  technique for a "kinematic" obstacle: a body with infinite mass that
  the *game* moves directly rather than the physics solver, but that
  dynamic bodies (the boat) still collide with correctly at wherever
  it currently is. Its position is computed from `serverNow()` (wall
  clock, corrected for this device's clock skew against Firebase's own
  — see the `.info/serverTimeOffset` note near the Firebase init and
  GAME_DESIGN.md's Multiplayer section), not elapsed scene time — that's
  what keeps it synced across every player without any network traffic
  for its own position data.
- We listen for both `collisionstart` (fires once when contact
  begins) and `collisionactive` (fires every physics step while it
  continues) on `this.matter.world`, and inside the pair list check
  whether the boat and *any* hazard body (every rock's and every
  driftwood piece's body, collected into one `Set` at creation) are
  both involved. Listening to `collisionstart` alone meant a log
  pushing the boat across the lake only ever did damage once, since
  that's one long contact; with `collisionactive` too, sustained
  contact keeps hurting.
- Damage (`hitObstacle()`) is rate-limited by `HIT_COOLDOWN_MS` (1s):
  sustained contact deals damage once per second rather than every
  physics step, and a jittery bump can't double-hit. Shared across
  every hazard type via a single `this.boat.lastHitTime` timestamp, so
  bouncing from a rock straight into driftwood can't double-dip.

## Fish/shark sync
Fish and sharks are a shared pool under Firebase's `/fish` path (see
`setupFishSync()`), following the exact same principle as driftwood
above — sync the minimum needed to let every client compute an
identical result independently, not the result itself:
- `spawnFish()`/`spawnShark()` only decide *whether* a new one should
  exist (checking the population cap against `this.fish`, unchanged
  from before this existed) and, if so, push its spawn parameters —
  orbit center, direction, starting angle, spawn time — via
  `this.fishRef.push(...)`. They no longer create a sprite directly.
- `addFish()`, called from a `child_added` listener, is the single
  place that ever creates a fish sprite — for every client, including
  whoever pushed it. This guarantees one code path, so there's no
  separate "my own fish" vs. "everyone else's fish" logic to keep in
  sync with itself.
- `updateFish()` computes each swimming fish's path angle every frame as
  `orbitAngle0 + dir * kindDef.speed * (elapsed since spawnTime)`,
  measured via `serverNow()` — the same wall-clock-deterministic formula
  `updateDriftwood()` already used — not an accumulated `angle += ...`
  step, which would let two clients' fish drift apart under different
  frame rates. `fishPathOffset(kindDef, angle)` turns that angle into an
  offset from the spawn center for the kind's path shape (`circle`,
  `wobble`, `figure8`), and the fish's facing is the direction to the
  same function sampled `FISH_HEADING_STEP` further along, so new path
  shapes get correct facing for free.
- **Kinds** (`FISH_KINDS`): `pushSwimmer()` picks one via
  `pickFishKind()` (weighted by `weight`) and writes it as `kind` on the
  record; sharks get no `kind` and always use `SHARK_CAUGHT_KIND`
  (bass). `addFish()` resolves an unknown or missing `kind` to bass too,
  so records from before kinds existed still work. Everything
  per-kind (scale, catch radius, caught tint, delivery value, spawn
  margin via `reach`) is read from `fish.kindDef`.
- `catchFish()` claims a fish by deleting its `/fish/{id}` record.
  `removeFish()` (the `child_removed` handler) has to special-case one
  thing: when *you* catch a fish, this fires for your own delete almost
  immediately, well before the hook actually finishes travelling home
  with it — so it checks `swimmer === this.hookedFish` and, if so,
  leaves the sprite alone (just stops tracking its id), letting the
  existing `deliverFish()`/`deliverShark()` destroy it on arrival like
  always. For every other client, the fish just vanishes immediately.
- Cleanup on scene shutdown (`this.fishRef.off()`) mirrors
  `setupMultiplayer()`'s existing pattern, but deliberately does **not**
  also delete the `/fish` data the way a player's own `/players` record
  is removed — fish aren't owned by any one player, so one player
  restarting must never wipe the shared lake for everyone else.

## Fart bombs
- Shared bombs live under `/bombs/{id}`: `{ owner, cx, cy, rot,
  spawnTime }`. `setupBombSync()` listens like `setupFishSync()`;
  `addBomb()` creates a sprite with the catfish texture and pushes it
  into `this.fish` / `this.fishSprites` with `isBomb`, `owner` and
  catfish's `kindDef`, so the hook, auto-aim and bot targeting treat it
  as a catfish. `child_removed` reuses `removeFish()`.
- `updateFish()` skips the orbit for bombs (they only sway around
  `baseRotation`); `spawnFish()` doesn't count them toward `FISH_MAX`.
- Dropping: the Hull shop def has a `becomes` def; `tryPurchase()` swaps
  the button to it (icon and bar too) once Hull is maxed. Its `apply` is
  `dropFartBomb()` -> `dropBomb()`, which pushes the record with an
  `onDisconnect().remove()`. For a bot owner, `dropBomb()` instead calls
  `addBomb()` with a `localbomb-N` id and `isLocal` (never written to
  Firebase). `bombCount(owner)` caps each owner at
  `FART_BOMB_MAX_ACTIVE`.
- Catching: `catchFish()` swaps to `fartBombTexture` and calls
  `consumeBomb()` (Firebase delete, or local removal);
  `removeFish()`'s hooked-fish special case keeps the sprite for
  delivery. `updateHook()` trails `spawnGasPuff()`s; on arrival
  `deliverFartBomb()` sets `stunKind = 'fart'`, `stunnedUntil` and
  `gassedUntil`, spawns `spawnGasCloud()`, and applies
  `maxHealth * FART_BOMB_DAMAGE_FRACTION`. `update()` picks tint and
  callout (`fartText` / `sharkAttackText`) by `stunKind`.
- Others see the cloud through the synced `gassed` boolean:
  `updateRemoteBoat()` spawns a cloud on its false -> true edge. Bots
  set it through `botData()` while `bot.stunnedUntil` is ahead.
- Bots: `updateBot()` treats a hooked bomb like a fish catch: `gasBot()`
  stuns, halves health, and the bomb is consumed (our own shared bomb is
  deleted for everyone; anyone else's only disappears locally).
  `botShop()` adds a `bomb` option (weight in `BOT_PERSONALITIES`) once
  the bot's hull is maxed.
- Expiry: `sweepExpiredBombs()` (every `FART_BOMB_SWEEP_MS`) consumes
  any bomb older than `FART_BOMB_LIFETIME_MS`, whoever owns it, so bombs
  left by a client that never cleaned up still go; `addBomb()` ignores
  already-expired records.

## Music
- `MainScene.startMusic()` (end of the shop setup in `create()`) plays
  `MUSIC_KEY` if it's already in the audio cache, otherwise queues
  `this.load.audio()` on the scene's loader and calls `this.load.start()`
  — after `preload()` has finished, so the 6.5 MB WAV downloads in the
  background instead of holding up the first frame. `playMusic()` reuses
  the existing sound from `this.sound` (the game-wide sound manager), so
  restarts never stack a second copy; a restart mid-download just
  re-queues it.
- Audio is only unlocked by a user gesture; Play is one, and Phaser's
  WebAudio manager queues `play()` until unlocked anyway. Phaser pauses
  sound while the game is blurred/hidden.
- Mute: `toggleMusic()` flips `localStorage.musicMuted` and the sound's
  `mute`; `createMusicButton()`/`drawMusicButton()` draw the speaker
  button left of the shop row (`this.shopStartX`), inside the top HUD
  strip so tapping it never casts. M is bound in `create()`.

## Clock-skew correction (`serverNow()`)
Every "compute position from wall-clock time" trick above (driftwood,
fish) assumed every device's clock reads the same real moment. That
held for two browser tabs sharing one computer's system clock, but not
across genuinely different devices — confirmed by a real phone and
computer rendering the same drifting log in visibly different places.
`serverNow()` (defined right next to the Firebase init, at module scope
so it's available before any scene exists and survives restarts) is
`Date.now()` corrected by `.info/serverTimeOffset`, a live Firebase path
giving this client's own clock's difference from the server's. Every
device's own bias cancels out once both a spawn timestamp and the "now"
used to compute elapsed time are measured against that same corrected
frame — `updateDriftwood()` and `updateFish()` use it for "now", and
`pushSwimmer()` uses it for a new fish's `spawnTime`. This is the only
place these otherwise-zero-Firebase-traffic sync tricks read anything
from Firebase at all — one small live value, not driftwood/fish's own
position data. `serverTimeOffset` starts at 0 and self-corrects within
about a second of connecting; a brief startup transient, not worth
guarding against.

## Remote boat smoothing
`updateRemoteBoat()` used to snap a remote boat's sprite directly to
each new synced position/rotation (`child_changed` fires roughly every
`NETWORK_SYNC_INTERVAL_MS` = 100ms) — visibly choppy. It now only
records the synced value as `remote.targetX/targetY/targetRotation`; a
new per-frame `updateRemoteBoatVisuals()` (called from `update()`) eases
the sprite toward those targets every frame instead:
- Position uses `Phaser.Math.Linear(current, target, REMOTE_BOAT_LERP)`
  — a fraction (0.25) of the remaining distance closed per frame, which
  at 60fps closes most of the gap well within one ~100ms sync interval.
- Rotation uses `Phaser.Math.Angle.RotateTo(current, target,
  REMOTE_BOAT_LERP)` instead of `Linear` — it takes the shortest path
  around the ±180° wrap point, which a plain angle lerp would get wrong.
  Its third argument isn't a 0-1 fraction like `Linear`'s, though — it's
  a fixed max radians turned per call, so reusing the same constant
  means "turn at up to ~0.25 rad/frame" rather than "close 25% of the
  remaining angle." In practice small heading adjustments finish in a
  frame or two and only a sudden, large turn visibly eases in.
- Everything anchored to "where the boat visually is" — the nickname
  label, health bar, hook sprite/rope — moved from `updateRemoteBoat()`
  into `updateRemoteBoatVisuals()` too, now redrawn from the sprite's
  current *eased* position each frame rather than the raw synced one
  `updateRemoteBoat()` received — otherwise they'd visibly jump ahead of
  the now-gliding sprite instead of staying attached to it.
- `addRemoteBoat()`, `removeRemoteBoat()`, the minimap
  (`drawMinimap()`), and the hit-detection scan in `updateHook()` needed
  no changes — they already read `remote.sprite.x/y`/`remote.data`
  directly, so they pick up the smoothed position for free.

## Database security (auth + rules)
- Identity: at script load, `firebase.auth()` signs in anonymously with
  `SESSION` persistence and `playerId` becomes the auth uid. Exposed as
  the `authReady` promise, which never rejects: on failure it logs a
  warning and leaves `playerId` as the old random `localStorage` id, so
  the game still works against open rules. `TitleScene.startGame()`
  waits on `authReady` before starting `MainScene`, since
  `setupMultiplayer()` reads `playerId`.
- Rules live in `database.rules.json` and are deployed by pasting them
  into the Firebase console (no Firebase CLI setup in this repo). They
  mirror the exact shape of every write in `index.html`:
  - `/players/{uid}`: readable by any signed-in player, writable only by
    that uid; must contain the 10 required fields `update()`'s
    `playerRef.set()` writes, plus optional `hullLevel` and `gassed`.
  - `/hits/{uid}/{hitId}`: readable only by `uid`; any signed-in player
    may create a hit, only `uid` may delete one (`handleIncomingHit()`).
  - `/fish/{id}`: readable by any signed-in player; create (from
    `pushSwimmer()`) or delete (from `catchFish()`) only, never edit.
  - `/bombs/{id}`: readable by any signed-in player; created only with
    `owner` equal to the writer's uid, deleted by anyone (catching or
    expiry), never edited.
  - Everything else is denied by default.
- **Constants duplicated in the rules** (JSON has no comments, so they're
  noted here): world size 4200x2800 (`WORLD_WIDTH/HEIGHT`) bounds fish
  `cx/cy`; `hullMaxHealth(UPGRADE_HULL_MAX_PURCHASES)` = 225 bounds `health`
  and `UPGRADE_HULL_MAX_PURCHASES` = 5 bounds `hullLevel`; `PLAYER_HIT_FISH_STEAL_MAX`
  = 2 bounds `fishStolen`; the nickname input's `maxlength` of 16 bounds
  `nickname`; the `FISH_KINDS` names (`minnow`, `bass`, `catfish`) are
  the only accepted fish `kind` values. Changing any of these, or adding a field to a synced
  record, means updating `database.rules.json` and re-publishing it,
  or writes will start failing silently.
- `.info/serverTimeOffset` is a special path that rules don't apply to,
  so `serverNow()` works before sign-in completes.

## Textures (art files and fallbacks)
- `TEXTURE_SPECS` lists every texture key with its exact in-game size
  and an optional `file`. `MainScene.preload()` loads only entries with
  a file (under a temporary `<key>__file` key); `prepareTextures()`, the
  first thing in `create()`, draws each loaded file into a canvas texture
  under the real key at `TEXTURE_RES` times the listed size, then runs
  every `create*Texture()` drawer through `bakeTexture()` (which sets the
  Graphics object's scale to `TEXTURE_RES` before
  `generateTexture()`, so code drawings are rasterized sharp too), each
  skipping its key if a file already filled it. A missing or broken file
  logs a warning and falls back to the drawing.
- Every texture is at the same `TEXTURE_RES`, and every sprite uses
  `WORLD_OBJECT_SCALE` (= 1 / `TEXTURE_RES`), so in-game sizes never
  depend on a file's resolution. HUD images (shop icons, the hook-button
  icon) scale by 1 / `TEXTURE_RES` the same way, and the water
  tileSprite uses `setTileScale(WORLD_OBJECT_SCALE)`.
- Matter bodies: measured that a body created with `setRectangle()` or
  `setCircle()` takes the given size in world units regardless of the
  sprite's current scale, while later `setScale()` calls resize it by
  the *change* in scale. So bodies are created after
  `setScale(WORLD_OBJECT_SCALE)` with plain world sizes (no longer
  multiplied by `WORLD_OBJECT_SCALE`), and the hull's
  `setScale(WORLD_OBJECT_SCALE * hullScale)` still grows them by
  exactly `hullScale`.

## High-density screens (DPR)
- `DPR` = `window.devicePixelRatio`, capped at 3 (`?dpr=N` in the URL
  overrides it, for testing). The Phaser config makes the canvas
  `WIDTH * DPR` x `HEIGHT * DPR` internally with `zoom: 1 / DPR`, so it
  displays at the window's CSS size but draws at the screen's real
  density. Before this the browser stretched a CSS-sized canvas 2-3x on
  phones, which is what made everything look fuzzy.
- All layout stays in CSS pixels (`WIDTH`/`HEIGHT`). Cameras make up
  the difference: the main camera's zoom is `DPR` times the range zoom
  (`updateRangeZoom()`), and screen-space cameras (`uiCamera`, the
  title screen's camera) go through `createUiCamera()`: zoom `DPR`
  with origin (0, 0), so layout (0, 0) stays at the screen's top-left.
- Pointer positions arrive in canvas pixels. Phaser's own hit tests
  (zones, buttons) and `cameras.main.getWorldPoint()` handle that
  through the cameras; the two places that compare a pointer to HUD
  layout directly (the HUD-strip check in the click-to-cast handler,
  and `updateJoystickFromPointer()`) convert with `toScreenPoint()`.
- Text: `this.add.text()` is patched once at load to default its style's
  `resolution` to `DPR`, so text is drawn at screen density too.
- `TEXTURE_RES` = ceil(DPR x 1.6), capped at 5: enough for the largest a
  sprite is ever drawn (a level-5 hull at 1.6x on a 3x screen).
- Textures persist across scene restarts, so files load once per page
  load and drawers run once per key.
- `FILE_TEXTURES` records which keys came from files. Code-drawn fish
  are white and get their caught color from a tint; file art keeps its
  true colors, so `catchFish()` clears the tint instead.
- Boat tiers: `boatTextureKey(hullLevel)` picks from
  `BOAT_TIER_TEXTURES` (levels 0-1, 2-3, 4-5). `applyHullSize()` swaps
  the texture along with the scale; all tiers share one canvas size,
  so the swap never moves the hitbox (verified: 54x18 to 86x29 across
  levels, same as before). Remote boats pick their tier from the synced
  `hullLevel`.
- Fish: one texture per kind (`FISH_KIND_TEXTURES`), drawn at
  `fishKindSize()` (base fish size times the kind's `scale`), so fish
  sprites are no longer scaled at runtime. Sharks swim with the bass
  texture and swap to `sharkTexture` when caught.
- Phaser's loader rejects `data:` URIs (it waits forever on them), so
  `file` must be a real path.

## Fishing gear per boat design
- `hullTier(level)` (0-1, 2-3, 4-5 -> 0, 1, 2) drives both the boat
  texture and `HOOK_GEAR[tier]`: the hook texture, where its point is
  (`originX`), whether it `rotates` along the line, where the line
  leaves the boat (`rod`), the line's color/width/sag, and an optional
  `emptyBoatTexture` to show while the gear is out.
- `castHookToward()` sets the hook's texture/origin and starts it at the
  rod tip; `updateHook()` draws the line via `drawFishingLine(..., gear)`
  and points the hook with `aimGear()`. `updateBoatLook()` (every frame)
  swaps our boat between its normal and empty-launcher textures.
- Remote boats derive the same from the synced `hullLevel` and
  `hookOut` in `updateRemoteBoat()`, so no new synced fields were needed.
- `refreshHookButtonIcon()` (from `applyHullSize()` and touch-control
  setup) keeps the phone hook button's icon on the current gear.

## Bots (local only)
- A bot is an entry in `this.remoteBoats` with `isBot: true` and a `bot`
  state object. `updateBots()` (every frame, before
  `updateRemoteBoatVisuals()`) runs `updateBot()` and feeds the result
  through `updateRemoteBoat(id, botData(bot))`, the same path a Firebase
  `child_changed` takes, so rendering, gear/lines, the minimap, the
  leaderboard, auto-aim and our hook's hit check all treat bots like
  players with no extra code. `removeRemoteBoat()` removes them too.
- Nothing about bots is written to Firebase. `hitOpponent()` handles a
  bot locally (steal its fish, damage it, `sinkBot()`), and a bot hooking
  us goes through `takeHookHit()`, shared with `handleIncomingHit()`.
  A bot's catch hides the fish locally (`fishState = 'botTaken'`) for
  `BOT_CATCH_HIDE_MS`; hidden fish still count toward this client's
  `FISH_MAX` check, so bots never cause extra fish to be pushed to the
  shared pool.
- Upgrades: `resetBotLoadout()` gives a bot `levels`/`costs` mirroring
  the player's shop (a random starting hull priced as already bought);
  `applyBotStats()` derives speed, hook range and hook speed with the
  player's formulas; `botShop()` (each frame, rate-limited by
  `BOT_SHOP_INTERVAL_MS`) repairs under `BOT_REPAIR_BELOW` health,
  otherwise picks a `saveFor` upgrade by `BOT_PERSONALITIES` weights and
  buys it when affordable. Hull purchases keep the health ratio and
  change `hullLevel`, which drives the boat texture and gear like a
  player's.
- `updateBotCount()` (every `BOT_COUNT_CHECK_MS`) keeps us + real
  players + bots at `BOT_LOBBY_TARGET`.
- Movement: no physics. `botBlocked()` rejects points near a rock,
  inside a rock garden's area, or near the shore; steering probes 45px
  ahead along the wanted heading and tries a fan of angle offsets.
  Targets are chosen every `BOT_THINK_MS`; casting is rate-limited by
  `BOT_CAST_COOLDOWN_*` and `BOT_CATCH_CHANCE` (without them, bots caught
  ~1.3 fish/sec each in the first test).

## Shore and water
- Water is one `TileSprite` over the whole world (`waterTileTexture`,
  256x256). The shore ring is four rotated `TileSprite` strips of
  `shoreTexture` (the top edge's strip; grass outward, lake inward),
  each stopping at the `SHORE_DEPTH` (88) corner squares, plus a
  `shoreCornerTexture` image rotated into each corner with its origin
  on the world corner. See `createShore()`. This replaced a live
  Graphics object of a few hundred shapes, which Phaser redraws every
  frame; tiles are cheap however much detail the art has.
- Strip lengths aren't multiples of the tile width, so a strip's pattern
  gets cut off where it meets a corner. The corner texture is bigger
  than its square (120 vs 88) so its trees overhang and hide that cut.
- The shore art paints foam and shallow water `SHALLOW_WIDTH` (28) px
  into the lake. That's purely visual: the physical shoreline is still
  the water rectangle at `BORDER`.
- Tiles are stored at `TILE_RES` (the screen density, max 3) via each
  spec's `res`, not `TEXTURE_RES`; `textureRes(key)` returns whichever
  applies and the tileSprites scale by its inverse.
- Code fallbacks (`createShoreTexture()`, `createShoreCornerTexture()`)
  redraw the original grass/pine/sand look with `seededRandom()`, so
  every player gets the same strip.

## Rock gardens
- Layout is data, not randomness: `GARDEN_WALLS` lists each wall's
  radius from the lake corner (680 outer, 360 inner) and its gap tiers
  in order. `gardenWall()` places boulders on that quarter circle from
  one shore to the other (the first and last touch the shores): tier
  gaps use the exact `GARDEN_GAPS` width as the straight-line edge gap
  between neighbors (converted to an angle with asin), and the leftover
  arc is split into closed gaps, choosing the count whose gap is
  closest to `GARDEN_CLOSED_TARGET` within -12..8 px (negative =
  overlapping boulders; anything under 18 blocks every hull). Currently
  2.9 px on the outer wall, -5.3 on the inner. Closed gaps are spread
  into the slots around/between the tiers from both ends inward.
  `buildRockGardens()` adds `GARDEN_DECOR` (polar), assigns each boulder
  one of `GARDEN_ROCK_TEXTURES` (index mod 3), and mirrors everything
  into the two corners. Computed once at load as `ROCK_GARDENS`
  (`rocks`, and square `bounds` for spawn exclusion). Everyone builds
  the identical gardens, nothing synced.
- `GARDEN_GAPS` tiers are midpoints between `hullWidth()` of adjacent
  levels, so retuning hull scaling keeps the tiers meaning the same
  thing. Changing a pattern changes that arm's length — re-check the
  driftwood clearance (currently 130px minimum) if you do.
- Boulders are plain images, **not Matter bodies**. Measured before
  building: with Matter, the boat's rectangle is far wider than its hull
  at any angle (even level 0 needs near-perfect aim through a tight gap),
  and Matter lets a body 2-3px too wide squeeze between two round rocks
  (a whole hull level). Instead `resolveGardenCollisions()` runs right
  after the physics step each frame and keeps the boat's center outside
  a circle of radius `GARDEN_ROCK_RADIUS + hullWidth()/2` around each
  boulder: one overlap → radial push-out; two → snap to the nearer
  intersection point of the two circles (the gap's mouth; pushing out of
  each in turn let boats creep through gaps one level too narrow); still
  overlapping → back to `lastGardenSafePos`.
- The H hitbox view draws this circle in teal alongside the red Matter
  rectangle.

## Lake background layering
Two pieces, both sized to the world (`WORLD_WIDTH`/`WORLD_HEIGHT`), not
the browser window:
- `createWaterTileTexture()` bakes a small (128x128) repeating tile
  with the wave-ripple pattern, used via a `TileSprite` sized to the
  whole world. A single texture baked at the world's actual size would
  be tens of MB of GPU memory — a real risk on lower-end mobile — so
  the repeating pattern is tiled instead of rasterized once at full size.
- `createBorderGraphics()` draws the land ring (grass with pine trees,
  then a sand beach ring) as four explicit strips per layer (top/
  bottom/left/right) directly into the scene, *not* baked with
  `generateTexture()` like every other texture in this file — same
  memory reasoning as the water, and unlike the water's ripples this
  content is a modest, one-time number of shapes (a few hundred grass
  patches/trees/sand speckles), cheap enough to redraw live. It's built
  as explicit ring strips rather than "fill the whole world with grass,
  then let something paint over the middle" the way the old
  screen-sized version worked, since the water is a separate object
  now and filling underneath it would be wasted, invisible work.
`BORDER` is the full grass+beach depth (used for the physics water
bounds and now equal on all four sides — see GAME_DESIGN.md's Screen /
world size); `BEACH` is how much of that is sand.

## Adding a new mechanic — suggested pattern
1. Add a line to `GAME_DESIGN.md` describing the mechanic and its scope.
2. If it's a new visual, add a `createXTexture()` method (following the
   existing pattern) or load a real asset if we've moved to using art.
3. If it's a new behavior, wire it into `update()` or, once the file
   gets large, split it into its own class/module.
4. Move the item from `TODO.md` to done, and note anything deferred.
