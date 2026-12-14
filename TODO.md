# TODO

## Done (MVP v1)
- [x] Project skeleton (Phaser 3 + JS, single-file HTML)
- [x] Procedurally-drawn lake background with land border + trees
- [x] Procedurally-drawn canoe + fisherman sprite
- [x] WASD free movement, normalized diagonal speed
- [x] Canoe rotates to face movement direction
- [x] Boat is confined to the water area (can't enter land)

## Done (v2)
- [x] Fisherman redrawn seated inside the hull silhouette
- [x] Clear front/back on the canoe: asymmetric hull + fisherman
      facing the bow
- [x] Sand beach band added between water and grass
- [x] Explicit hitbox on the boat, sized to the hull, with an H-key
      debug toggle to view it

## Done (v3)
- [x] Removed the paddle/rod stick jutting out of the boat
- [x] Floating health bar under the boat, capped to the boat's length,
      color-shifts as health drops
- [x] Rock hazard in the middle of the lake; colliding costs 5% health
      per hit (with a cooldown so resting on it doesn't melt health)
- [x] Boat now spawns off-center so it doesn't start on top of the rock

## Done (v4)
- [x] Boat "sinks" at 0 health: hull disappears (texture swap),
      fisherman remains floating in ripples
- [x] Controls disabled once sunk
- [x] Game-over message + press R to restart (full scene restart)

## Done (v5)
- [x] Migrated boat/rock physics from Arcade to Matter
- [x] Boat hitbox is now a true rotated rectangle (rotates with the sprite)
- [x] H-key debug view now draws the actual rotated hitbox polygon
- [x] Fixed velocity units for Matter (per-step, not per-second)

## Done (v6)
- [x] Hook mechanic: click to cast toward the cursor, auto-returns to
      the boat's current position; one hook active at a time; no range
      limit yet

## Done (v7)
- [x] Fish: up to 10 swimming at once, each circling a fixed point at
      a radius ~1/32 the lake's width, drawn as translucent underwater
      silhouettes
- [x] Catching: hook passing near a swimming fish snags it, turns it
      opaque, and immediately heads back to the boat with it
- [x] Fish population tops back up over time (capped at 10) as fish
      are caught and delivered
- [x] Fish-count HUD box in the top-left corner

## Done (v8)
- [x] Fixed fish texture facing backwards (head/tail were swapped
      relative to the direction of travel)
- [x] Top land border enlarged (50px -> 100px) to reserve HUD space
- [x] Shop box reserved in the top-right corner (no upgrades wired up yet)
- [x] Hook range limited to a fixed distance from the boat, with clicks
      beyond it clamped to the edge instead of ignored
- [x] Faint circle around the boat shows the current hook range

## Done (v9)
- [x] Halved hook range (250px -> 125px) — deliberately short so
      "increase hook range" has room to be a real upgrade later
- [x] Slowed boat speed (200 -> 140 -> 100 -> 75) and hook cast/return
      speed (500 -> 300px/sec), both deliberately modest for the same reason
- [x] Fixed bug: casting toward where the boat came from let the hook
      trail outside the range circle as the boat moved away, since the
      range was only checked once at cast time. Now checked every
      frame — the hook turns back the instant it hits the range edge.
- [x] Fish now render below the boat (explicit depth ordering) instead
      of on top of it when they overlap
- [x] Game now scales to fill the browser window (Phaser Scale Manager,
      FIT + CENTER_BOTH) instead of rendering at a fixed 800x600 px
      block. Internal resolution and all coordinates are unchanged;
      Phaser translates pointer input automatically.
- [x] FIT still letterboxed on wide monitors (pillarboxed to preserve
      4:3). Replaced it: WIDTH/HEIGHT are now set from the actual
      window size at load, so the world itself matches the screen's
      shape and genuinely fills it edge to edge, no bars. Sizing is
      still one-shot at load, not live-reactive to later window resizes.

## Done (v10)
- [x] Upgrade shop: row of labeled icon buttons along the top-right of
      the HUD, bought with caught fish. Three upgrades so far — Repair
      (restores full health, only when damaged), Boat Speed (+15px/sec,
      repeatable), Hook Range (+25px, repeatable, range circle updates
      immediately). Buttons dim when unaffordable/unavailable. Defined
      as a list of {cost, apply} entries so adding more later is a
      one-entry change, and the row stays right-aligned automatically.
- [x] Clicks anywhere in the top HUD strip no longer cast the hook,
      so clicking the shop can't also fire a cast.

## Done (v11)
- [x] Hook Speed upgrade (5 fish, +50px/sec, repeatable) — 4th shop
      button, HOOK_SPEED converted to mutable this.hookSpeed
- [x] Sharks: swim identically to fish (same texture/behavior, share
      the fish array via an isShark flag), capped at 2 concurrently
      (independent of the 10-fish cap), spawn timer every 30s. Catching
      one swaps it to a much larger red shark sprite; delivering it to
      the boat deals 20% damage and stuns the boat (locked controls,
      red tint) for 1 second — no fish awarded. hitRock()'s damage
      logic factored into a shared applyDamage() used by both.
- [x] Verified end-to-end via injected scene access: shark cap holds
      at 2, catch swaps texture/size correctly, delivery damages and
      stuns, boat position genuinely frozen during the stun window and
      resumes after, swimming sharks are pixel-identical to fish.

## Done (v12)
- [x] "Shark Attack" callout above the boat for the duration of the
      shark stun — shows/hides in lockstep with the same stun check
      already driving the tint, positioned relative to the boat each
      frame like the health bar.

## Done (v13)
- [x] Title screen (new `TitleScene`, runs before `MainScene`): game
      title, tagline, pulsing "Play" button, click or press-any-key to
      start. HTML hint bar hidden until gameplay actually begins.
- [x] Verified by serving the file over a local HTTP server rather
      than opening it directly — the file:// preview used throughout
      this session turned out to be a permanently cached snapshot for
      this path (state and scene never reset across "reloads"), which
      made the title screen impossible to observe until switched to
      a real served page.

## Done (v14)
- [x] Multiplayer (shared presence): Firebase Realtime Database syncs
      every connected player's boat position/rotation/health live, no
      server of our own to host. Random per-browser player ID
      persisted in localStorage; own boat writes to `/players/{id}`
      ~10x/sec, remote boats render from the same shared path (canoe
      sprite + health bar + a "Player" label, no physics body yet).
      onDisconnect() cleans up a player's entry if their tab closes.
      Fish/sharks/hooks/upgrades stay local per-player for now — this
      is the foundation the next feature (battling) builds on.
- [x] Verified with two simultaneous browser tabs (forced distinct
      player IDs via localStorage, since tabs on the same origin
      normally share it) served over the local HTTP server, same
      workaround as v13's file:// caching issue. Moving the boat in
      one tab showed up live as a labeled remote boat with an updating
      health bar in the other, in both directions.

## Done (v15)
- [x] Battling: hooking another player's boat instead of a fish deals
      10% damage and steals up to 2 of their fish. Attacker detects the
      hit client-side (their hook checking distance to each already-
      synced remote boat, same as the fish-catch check); one hit per
      cast, hook turns back immediately, nothing rides home on it.
      Victim's own fish count is now synced too (alongside position/
      health/sunk) purely so attackers know how much is worth stealing.
- [x] "Hits" are delivered via a per-victim Firebase inbox rather than
      the attacker writing directly to the victim's record — the
      attacker pushes `{fishStolen}`, the victim applies the damage/
      fish loss to their own authoritative state and shows "Ouch"
      above their boat, then deletes the processed entry. Keeps every
      player owning writes to their own state, and means a hit lands
      correctly even if the victim was offline at the moment of impact.
- [x] Verified live with two browser tabs acting as separate players:
      point-blank hit dealt exactly 10% damage; forcing the hit-detection
      tick directly confirmed the fish steal is exactly
      `min(2, victim's last-synced fish count)`; repeated hits (used
      while debugging) correctly stacked damage and drained the
      victim's fish count to exactly 0 without going negative; every
      hit set the victim's "Ouch" timer. Testing surfaced two quirks
      worth remembering for next time, neither of which is a bug in
      the feature itself:
      (1) a backgrounded/non-fronted browser tab in the preview tool
      stops ticking Phaser's update loop entirely (so its own periodic
      Firebase sync pauses) but *keeps processing incoming Firebase
      events*, since those ride the WebSocket connection rather than
      requestAnimationFrame — worth remembering when a "player" seems
      unresponsive during two-tab testing;
      (2) two tabs of the same browser truly share one `localStorage`,
      so setting a distinct player ID on one tab and then immediately
      switching to set a different ID on another, before the first has
      reloaded and locked its ID into memory, silently overwrites both
      to the same value — set-and-reload one tab fully before touching
      the next.

## Done (v16)
- [x] Spacebar auto-aim: casts the hook at the nearest swimming
      fish/shark or other player's (non-sunk) boat that's within hook
      range, doing nothing if none qualify. Refactored the click
      handler's cast logic into a shared `castHookToward()` so both
      input methods stay in sync automatically.
- [x] Verified by full code read-through rather than a live browser
      test — the Browser preview pane was hidden/non-composited
      client-side for this entire session (see the v15 note on this),
      so Phaser's loop never ran long enough to click through a game
      session. The new code is a thin wrapper reusing the already
      hand-tested cast/catch/hit-detection path, so risk is low, but
      worth an actual playtest before fully trusting it.

## Done (v17)
- [x] Mobile support: a touch device (`IS_TOUCH_DEVICE`, detected via
      `navigator.maxTouchPoints`/`ontouchstart`) gets a virtual joystick
      (bottom-left, direction only, not analog speed) and a hook button
      (bottom-right, casts via the same nearest-thing-in-range auto-aim
      as spacebar) instead of WASD/click. Both are Phaser objects drawn
      on the canvas, not HTML overlays. Desktop/mouse is unaffected —
      neither control exists there, and click-to-aim is now gated to
      `!IS_TOUCH_DEVICE` specifically so a stray tap while dragging the
      joystick can't also fire a cast.
- [x] Landscape-only: a full-screen "please rotate your device" prompt
      blocks portrait via a CSS media query scoped to touch-primary
      devices (`hover: none` + `pointer: coarse`), so a narrow desktop
      window is never affected. Since WIDTH/HEIGHT are only computed
      once at load, and a phone will almost always open the page in
      portrait first, rotating to landscape triggers a full page
      reload (rather than trying to live-resize the running game) so
      the world ends up the right shape.
- [x] Added a `<meta viewport>` tag and `touch-action: none` so mobile
      browsers don't pinch-zoom/scroll/pull-to-refresh during play.
      `activePointers: 3` added to the Phaser config so the joystick
      and hook button work as genuinely simultaneous touches.
- [x] Verified what this environment could actually verify: the
      desktop/mouse experience is unchanged (regression-tested live —
      WASD, click-to-cast, upgrade buttons all still work); the new
      joystick math (direction, magnitude clamping, deadzone, no
      divide-by-zero at dead center) and the hook button's wiring
      (no-op with nothing in range, casts correctly with something in
      range) were verified directly via the debug scene handle; the
      rotate-prompt overlay was confirmed to render and cover the
      screen correctly. **Not verified**: an actual touchscreen device
      or genuine touch/mobile emulation — this testing tool only
      resizes the viewport, it doesn't set `navigator.maxTouchPoints`
      or the touch media features, so `IS_TOUCH_DEVICE` and the
      rotate-prompt media query itself could never actually be
      triggered here. This needs a real phone (or real device-emulation
      dev tools) test before fully trusting it.

## Done (v18)
- [x] Fixed the v17 mobile layout looking oversized/constrained on a
      real phone (reported directly from a phone screenshot: joystick
      and hook button each ate roughly a third of the screen height,
      border+HUD left only a thin strip of visible lake). Root cause:
      every fixed-pixel size in the file (border thickness, buttons,
      joystick, hitboxes, hook reach...) was tuned looking at a normal
      desktop window, so on a much shorter phone-landscape screen the
      same absolute sizes ate a far bigger fraction of it.
- [x] Added `UI_SCALE` — computed once from `HEIGHT` against an 800px
      reference, capped at 1 so a normal desktop window is completely
      unaffected — and applied it to every spatial constant: border/
      beach thickness, hitboxes, hook range/catch radii, upgrade
      buttons and their internal icon/label/cost layout, the fish-count
      HUD box, joystick and hook button sizing, and the boat's spawn
      offset. Baked pixel art (boat/rock/fish/shark/hook textures) is
      deliberately left at full resolution — several have hand-tuned
      absolute offsets that would distort if scaled — and instead each
      sprite is shown via `.setScale(UI_SCALE)`, with the matching
      Matter physics body (hitbox, rock's collision circle) scaled by
      the same factor separately so the invisible hitbox still lines up.
      The lake background's pine-tree decoration needed its own fixed
      offsets (reach, spacing) scaled the same way, since a thinner
      border ring would otherwise make the trees overflow past it.
- [x] Verified live: at a genuinely short window height (844x390,
      matching a real phone's landscape resolution — this environment
      can control window size even without genuine touch emulation,
      and UI_SCALE only depends on height), border+HUD now occupy the
      same ~19% of screen height as they do on a normal desktop window
      (previously ~37% unscaled), movement/hook-casting still function
      correctly at the smaller scale, and the joystick/hook button
      (manually instantiated via the debug scene handle, since
      IS_TOUCH_DEVICE can't be forced here) render at a proportional,
      no-longer-dominating size. Border decoration (pine trees) checked
      visually for overflow at this size — none found. Normal desktop
      window height confirmed to produce UI_SCALE exactly 1 (byte-for-
      byte the original constants), so this shouldn't have touched the
      desktop experience at all.

## Done (v19)
- [x] Restart button: appears (and only responds to clicks/taps once
      actually game over) beneath the "Your boat sank!" message,
      alongside the existing R key — added because mobile players have
      no keyboard and couldn't restart at all after sinking. Works for
      everyone (mouse click or touch tap), not touch-gated like the
      joystick/hook button, since it's a plain convenience rather than
      a replacement for a desktop control.
- [x] Verified live: forced the boat to sink via the debug scene
      handle, confirmed the button renders in the right place beneath
      the message, and clicking it correctly restarts the scene (fresh
      health/position, fish pool refreshed, message/button hidden
      again). No console errors.

## Done (v20)
- [x] Fixed cross-device position sync (reported from a phone: "on
      mobile the player is restricted to the top left of the full lake
      compared to desktop"). Root cause: each player's lake is sized to
      their own window (a phone's ~796x317 vs a desktop's ~1180x750),
      but positions were synced as **absolute pixels** — so a phone
      player roaming their whole lake landed in the top-left corner of
      a desktop player's bigger one, and a desktop player was usually
      outside the phone's lake entirely and invisible. Positions now
      travel as a fraction of the lake (0..1 per axis) via
      `toLakeFraction()`/`fromLakeFraction()`, so "40% across, 60%
      down" means the same place for everyone regardless of screen size.
- [x] Hooks are now synced (`hookOut`/`hookNx`/`hookNy`): a cast in
      flight renders on every other player's screen as hook sprite plus
      rope line, same as the caster sees it. `sinkBoat()` explicitly
      clears `hookOut` so a hook caught mid-flight doesn't hang frozen
      on other screens forever. What's *on* the hook isn't synced —
      a remote hook carrying a fish/shark still looks bare.
- [x] Hint bar (WASD/click/H/R) hidden on touch devices — every control
      it lists is keyboard-or-mouse only, and it overlapped the lake on
      a short screen.
- [x] Verified live with two clients that happened to have genuinely
      different lake sizes (644x564 vs 796x317 — the phone-vs-desktop
      case exactly). Caster's hook at local pixel y=533 published as
      fraction 0.7908 and rendered on the other client at y=300, which
      is exactly `WATER_TOP + 0.7908 * LAKE_H` for that client; boat
      positions matched to the pixel the same way. Under the old
      scheme y=533 would have drawn at y=533 on a lake ending at
      y=366 — 167px below the water, invisible, which is the reported
      bug. Also confirmed the write path carries the hook (8 sampled
      syncs with `hookOut` true, tracking out and back), and confirmed
      visually that a remote boat renders its rope and hook.

## Done (v21)
- [x] Added a "Controls" button beneath Play on the title screen, since
      desktop and mobile players have completely different controls and
      neither had any way to learn them beforehand. Opens a dismissable
      "How to Play" overlay (tap outside the panel or its Close button
      to dismiss) listing WASD/Click/Space/H/R on desktop, or the
      joystick/hook button on touch (`IS_TOUCH_DEVICE`) — plus one line
      each on battling and buying upgrades regardless of device.
- [x] Both the Play button and "press any key to start" are now guarded
      by `this.controlsOpen`, so a keypress or click while the panel is
      open can't accidentally start the game out from under the player
      reading it.
- [x] Verified live on desktop: Controls button opens the panel with
      correct desktop-specific text, wraps long lines without
      overlapping neighbors, a keypress while open does nothing (still
      on the panel), Close dismisses it cleanly back to the title
      screen, and the game starts normally afterward via keypress. The
      touch-specific text branch wasn't separately live-tested (same
      constraint as v17/v18 — no genuine touch emulation here), but
      reuses the identical, already-verified rendering path with just a
      different string list, so risk is low.

## Done (v22)
- [x] Fixed the v21 Controls button running off the bottom of the screen
      on mobile: it sat a fixed gap below the (fixed-size) Play button,
      which on a short phone-landscape screen could push it past the
      visible edge. `createControlsButton()` now clamps its own `y` to
      `HEIGHT - btnH - margin`, only moving up from its normal spot when
      a short screen actually requires it — reported via a real-phone
      screenshot after v21.
- [x] Added `TOUCH_UI_SCALE` — `UI_SCALE` floored at 0.85 on touch
      devices only (`Math.max(UI_SCALE, 0.85)`, non-touch unaffected) —
      and switched the joystick, hook button (+ its icon), restart
      button, and the title-screen Controls button to it instead of
      plain `UI_SCALE`. These are the things a finger has to repeatedly
      hit, and plain `UI_SCALE` was shrinking them right alongside HUD
      art, reading as "too small for chunky fingers" per the user's
      report, well before the layout looked crowded. Deliberately left
      the upgrade shop buttons and the Play button unscaled — not part
      of what was reported, and the upgrade buttons already have a
      known follow-up (see Next up) since enlarging them risks
      overlapping the HUD border, which needs its own pass.
- [x] Verified the Controls-button cutoff fix live via a temporary debug
      handle (`window.__debugScene`, removed before commit) at two short
      landscape sizes (780x330 and 700x280 innerHeight): confirmed the
      button's box, text, and click zone all stay in sync and fully
      on-screen, and that the clamp only engages (moves the button up
      from its normal position) when the screen is actually short enough
      to need it. Screenshots weren't available this session (Browser
      pane stayed non-composited/`document.hidden` throughout), so this
      relied on reading Phaser's own object geometry instead — same
      fallback used for touch-gated code in earlier sessions. The
      `TOUCH_UI_SCALE` size increases themselves weren't visually
      confirmed for the same reason this tool can't emulate genuine
      touch capability (`IS_TOUCH_DEVICE` is fixed at page load from
      real touch support) — verified by arithmetic/code review instead.

## Done (v23)
- [x] Upgrade shop buttons now use `TOUCH_UI_SCALE` too (icon and cost
      text were previously stuck at plain `UI_SCALE`, shrinking to a
      ~5px font / 14px icon on a short phone screen — reported as "hard
      to tell what is on the buttons").
- [x] Dropped the text label under each icon (e.g. "Boat Speed") — with
      three stacked elements (icon/label/cost) a small button had no
      room for a legible icon; with two (icon/cost) the icon gets most
      of the button. The icon alone identifies the upgrade, same as it
      always did for anyone who'd already learned the four icons.
- [x] Since the button row can now be taller than `TOP_BORDER` on a
      short touch screen, let it spill slightly past the top of the
      water rather than growing `TOP_BORDER` to fit it — growing the
      border would shrink the lake for every player, touch or not,
      just to make room for a HUD element. Gave the row's Graphics/
      icon/text `DEPTH_TOUCH_UI` so fish/boats swimming underneath
      render behind the buttons instead of on top, which wasn't a
      concern before since the row always stayed fully inside the
      border.
- [x] Verified live on desktop (unaffected — `TOUCH_UI_SCALE` equals
      plain `UI_SCALE` for non-touch): icons render clearly with just
      the cost underneath, purchase click still works, no console
      errors. The `TOUCH_UI_SCALE` floor's actual effect on a touch
      device — bigger icon, row spilling into the water, depth
      ordering against a fish/boat passing underneath — couldn't be
      visually confirmed for the same reason as v22 (no genuine touch
      emulation available here); checked by arithmetic instead (at a
      390px-tall touch screen the row's bottom edge lands ~14px past
      `WATER_TOP`, confirming the spill and the need for the depth fix).

## Done (v24)
- [x] Nickname field on the title screen, between the tagline and Play.
      A real HTML `<input>` positioned over the canvas (Phaser has no
      built-in editable text widget) — optional, capped at 16 chars,
      persisted in `localStorage` so it's remembered next visit. Other
      players now see it as the label above your boat instead of the
      generic "Player"; leaving it blank keeps the old "Player" label
      exactly as before.
- [x] `nickname` added to the periodic Firebase sync payload;
      `MainScene` reads it from `localStorage` fresh on every `create()`
      (not from Phaser scene-start data) so it survives a scene restart
      (R key, the Restart button) too, since neither goes back through
      `TitleScene` to re-read the input.
- [x] Guarded the two ways typing could misfire: the page-wide "press
      any key to start" handler now skips keydowns while the nickname
      field has focus (Phaser's keyboard manager sees every keydown
      regardless of DOM focus, so without this, typing a single letter
      would launch the game); Enter in the field starts the game
      directly, same as clicking Play.
- [x] The Play button's position stays exactly the fixed screen-height
      fraction it always was on any normal screen — it only shifts
      lower if a short screen genuinely doesn't leave the input room
      above it, same "don't move things unless actually necessary"
      approach as v22's Controls-button clamp.
- [x] The nickname input is a real DOM element layered above the canvas,
      so it's explicitly hidden (via `visibility`, restored on close)
      whenever the Controls overlay is open — otherwise it would float
      on top of that overlay's dim background instead of being covered
      by it like everything else on the title screen.
- [x] Verified live with two real browser tabs (distinct `playerId`s,
      same careful set-and-reload-one-tab-first methodology as earlier
      multiplayer testing, since tabs on one origin share
      `localStorage`): typed a nickname, confirmed typing didn't
      trigger "press any key," confirmed the value survived a page
      reload (pre-filled from `localStorage`), and confirmed each tab's
      boat showed the *other* tab's live nickname as its label — one of
      the two started from an old test record with no `nickname` field
      at all, and correctly showed "Player" until its next sync brought
      the real value, confirming the fallback path. Also drove
      `showControlsPanel()`/its close handler directly via a temporary
      debug handle to confirm the input hides and restores correctly
      around the Controls overlay. No genuine touch input was involved
      in any of this (typing/clicking only), so unlike v17–v23 there's
      no touch-emulation caveat on this feature specifically.

## Done (v25)
- [x] Replaced the single centered rock with 5 rocks scattered across
      the lake (`ROCK_POSITIONS`) — still static Matter circle bodies,
      still the same 5% damage on collision, just more of them and
      spread out instead of one obstacle to memorize and avoid.
- [x] Added 2 driftwood pieces (one drifting horizontally, one
      vertically, so their paths cross) that move in a straight line
      and wrap to the entering edge once they cross the opposite one —
      "reach the edge and respawn on another edge" is really the same
      straight line, seamlessly continued via modulo arithmetic on the
      lake fraction. Same 5% damage as a rock on contact, same shared
      cooldown (`this.boat.lastHitTime`, one timestamp for every hazard
      type, so bouncing rock-to-driftwood can't double-dip).
- [x] Renamed `hitRock()` to `hitObstacle()` and generalized the
      collisionstart handler to check against a `Set` of every rock's
      and every driftwood piece's body, rather than one hardcoded rock
      reference — adding a future obstacle type just means adding its
      bodies to that same set.
- [x] Both are synced across every player **with zero network
      traffic**, per the user's explicit "obstacles should be synced
      for each player" ask: rocks via fixed lake *fractions* (the same
      `nx`/`ny` trick already used for player/hook positions — every
      client's independent computation lands in the same relative
      spot since nothing ever changes), driftwood the same way but
      with its moving fraction computed from `Date.now()` (wall-clock
      time) instead of a fixed constant, so every connected player's
      clock reads roughly the same real moment and lands on the exact
      same position with no Firebase writes/reads and no interpolation
      needed to hide latency. This only works because driftwood's
      motion is fully predictable (constant speed/direction, no player
      input) — deliberately different from how boats/hooks sync, which
      genuinely do need Firebase since a player's own movement isn't
      predictable to anyone else.
- [x] Driftwood is a **static** Matter body (like the rocks) manually
      repositioned every frame via `setPosition()` rather than actually
      simulated — the standard Matter.js way to give a "kinematic"
      obstacle real physical presence (the boat is still correctly
      pushed out of it) without fighting the physics solver over
      something whose motion needs to be a deterministic function of
      time, not forces.
- [x] Verified live: 5 rocks and both driftwood pieces render with
      correct textures/orientations (confirmed via a temporary debug
      handle that each driftwood body's bounding box and angle
      correctly swap for the horizontal vs. vertical piece — this
      caught and fixed a real bug during development, where rotating
      the sprite *and* pre-swapping the body's rectangle dimensions
      would have doubly-transformed the vertical piece's hitbox back
      to sideways); confirmed driftwood's on-screen position matches
      the `Date.now()`-based formula to within ~0.2px by computing it
      independently and comparing; confirmed rock collision deals
      exactly 5% damage and physically pushes the boat out (teleported
      the boat onto a rock via the debug handle and read health/
      position before and after); confirmed driftwood collision deals
      the same 5% damage after the shared cooldown expired; confirmed
      the same relative driftwood position (as a lake fraction) is
      computed independently by two separate browser tabs at the same
      wall-clock instant — one of the two initially looked wrong
      because backgrounding a browser tab pauses its own render loop
      in this testing tool (a known artifact from earlier sessions,
      not a real bug — confirmed by re-fronting that tab and seeing it
      immediately snap back in sync).

## Done (v26)
- [x] Remote player nickname labels were reported unreadably small on
      mobile (real-phone report, after v24 added nicknames). Root
      cause: the label's font size used plain `UI_SCALE`, the same
      factor baked HUD art shrinks by — on a short phone screen that
      landed around 5px. Switched to `TOUCH_UI_SCALE` (the 0.85 floor
      already used for the joystick/hook/restart buttons), but that
      alone only reaches ~9px, still small for reading a name — so
      also added a bigger base size specifically for touch
      (`REMOTE_LABEL_FONT_BASE`, 14 vs 10), landing around 12px on a
      short touch screen. Desktop is completely unaffected either way
      (verified the formula reduces to the exact same value non-touch
      computed before this change).
- [x] `REMOTE_LABEL_OFFSET_Y` (how far the label floats above the
      boat) also switched from `UI_SCALE` to `TOUCH_UI_SCALE`, so the
      now-bigger label gets proportionally more clearance instead of
      crowding the boat sprite.
- [x] Verified live on desktop (unaffected, confirmed via the actual
      computed constants: `TOUCH_UI_SCALE` equals plain `UI_SCALE` for
      non-touch, `REMOTE_LABEL_FONT_BASE` stays 10, so the formula is
      mathematically identical to the pre-change code) — no console
      errors. The touch-specific size increase itself couldn't be
      visually confirmed for the same reason as v22/v23/v25 (no
      genuine touch emulation available here) — checked by arithmetic
      instead (14 × 0.85 floor ≈ 12px, vs. 5px before).

## Done (v27)
- [x] Fixed a real-phone-reported bug: the title screen's Controls
      button rendered on top of the Play button, blocking it entirely
      (Play was unclickable — a critical bug, not cosmetic). Root
      cause: v24 added the nickname input above Play and made Play's
      position `Math.max(0.55*HEIGHT, ...)` to leave it room, which on
      a short screen pushes Play *lower* than before; v22's Controls-
      button clamp only checked "does Controls fit below its own
      natural position," not "does the clamped position still stay
      below Play" — so on a short *touch* screen specifically (where
      `TOUCH_UI_SCALE`'s 0.85 floor makes the nickname block taller
      than it is on non-touch, which is all this session could
      actually test at the time), the clamp pulled Controls up far
      enough to land on Play.
- [x] Rebuilt the whole vertical stack (nickname input, Play, "press
      any key", Controls) as a single sequential layout computed once
      in `TitleScene.create()` — each block's position is the previous
      block's bottom edge plus a gap, so blocks can never overlap each
      other by construction. Block heights stay full-size always
      (shrinking those would undo their own legibility fixes from
      v22/v24); if the full-size stack doesn't fit a short screen,
      every gap shrinks by the same factor (floored at 0.35) until it
      does. `createControlsButton()` no longer does its own clamping —
      it just draws at the position it's given, since the caller now
      has full context of everything above it.
- [x] Verified far more rigorously than the bug that slipped through
      last time: reimplemented the exact formula standalone in Node
      and swept screen heights from 200–900px (5px steps) at both the
      touch floor (0.85) and the uncapped desktop scale, asserting no
      two blocks ever overlap and "press any key" always lands
      strictly between Play and Controls — zero failures. Then cross-
      checked several of those predictions against the actual
      `y`/position values on the live-rendered title screen via a
      temporary debug handle — exact match on every value. Confirmed
      live that Play is genuinely clickable again (starts the game)
      and the Controls panel still opens/closes cleanly, at both a
      short simulated height and normal desktop size, no console
      errors either way.

## Done (v28)
- [x] Fixed a second real-phone-reported title-screen bug, found right
      after v27 fixed the Controls-on-top-of-Play overlap: the title
      itself, at a fixed 56px font never scaled by anything, could eat
      over a sixth of a short phone screen's height on its own — v27's
      fix correctly stopped anything from *overlapping*, but didn't
      stop the un-shrinking title from crowding everything below it
      into a cramped strip. User's own suggested fix ("move the title
      up so there's more room") was exactly right.
- [x] Title and subtitle font size now scale down with `UI_SCALE` on a
      short screen (previously always fixed at 56px/18px, unlike
      everything else on this screen). Folded them into the *same*
      sequential stack v27 built for the interactive elements below,
      rather than keeping them on their own separate fixed-fraction
      positioning — so the whole title screen, top to bottom, is one
      shrink-to-fit stack instead of two independently-computed pieces
      that could still conflict with each other.
- [x] The title's vertical anchor still reproduces the *exact* original
      "center at `HEIGHT * 0.32`" position whenever the stack fits
      without shrinking — verified `titleY === HEIGHT * 0.32` exactly
      at a window tall enough not to need shrinking, and font size
      exactly 56px at a full 800px-tall window — so desktop is
      completely unaffected. It only moves higher, along with every
      other gap in the stack, once a short screen genuinely needs the
      room back.
- [x] Title/subtitle heights are now measured from the real rendered
      Phaser text objects (`.height`) instead of estimated — created
      early (at a placeholder position) specifically to measure them
      before the rest of the stack's math runs, then repositioned once
      the full layout is computed. Removes a whole category of
      "estimated vs. actual" mismatch risk that contributed to both
      real-phone bugs this session.
- [x] Verified more thoroughly than v27: same reimplement-the-formula-
      standalone sweep from 200–900px (zero overlaps), but this time
      cross-checked against *real* measured title/subtitle heights
      pulled live from the browser at three different heights (300,
      380, 800) — not just the touch-only blocks like last time, since
      title/subtitle scale via plain `UI_SCALE`, which (unlike
      `TOUCH_UI_SCALE`) behaves identically whether `IS_TOUCH_DEVICE`
      is true or not, so this part could be verified exactly, not just
      by arithmetic. At H=300 (shorter than the reported bug screen-
      shot) Controls now fits with ~41px to spare, previously the
      exact scenario that clipped/overlapped. Confirmed Play remains
      clickable (`startGame()` still fires cleanly) and the Controls
      panel still opens/closes correctly, hiding and restoring the
      nickname input as expected.

## Done (v29)
- [x] **Big pivot, requested by the user**: the game now feels closer to
      agar.io/slither.io — a camera follows the boat around a world
      significantly bigger than any one screen (`WORLD_WIDTH`/
      `WORLD_HEIGHT`, ~4200x2800, a fixed size shared by every player
      independent of their own window), rather than the whole lake
      always being visible at once. A minimap (top-right, below the
      upgrade shop) shows the world's boundary plus a dot for every
      player so you can still see where you and everyone else are.
      Deliberately no optical camera zoom, per the user's choice — the
      "zoomed in" feeling comes purely from the world being bigger than
      the viewport; boat size, hitboxes, and hook range all stay
      pixel-identical to before.
- [x] The whole `WIDTH`/`HEIGHT`-as-world-size assumption this game was
      built on since day one is gone: `WIDTH`/`HEIGHT` are now purely
      the viewport (used only for HUD placement), and every world-space
      size (boat, hitboxes, rocks, driftwood, hook range, fish, health
      bar) switched from the old per-viewer `UI_SCALE` to a fixed
      `WORLD_OBJECT_SCALE` (always 1) — the world and everything in it
      is the same size for every player now, not shrunk to fit each
      player's own screen. `UI_SCALE`/`TOUCH_UI_SCALE` still exist,
      narrowed to genuinely screen-space HUD only.
- [x] A real correctness fix fell out of this: remote boats/hooks
      previously rendered at the *viewer's own* `UI_SCALE` (already
      flagged in an old comment as "a per-viewer choice, not synced")
      — now they render at the same fixed `WORLD_OBJECT_SCALE` as your
      own boat, a real synced size instead of an approximation.
- [x] Multiplayer position sync needed **no code changes** — a nice
      confirmation of how it was built. It already synced as a fraction
      of the lake specifically because every player's lake used to be a
      different size; now that the world is one fixed size for
      everyone, the same fraction math (`toLakeFraction`/
      `fromLakeFraction`) keeps working unchanged, and it incidentally
      fixed a previously-documented trade-off (relative distances
      weren't perfectly identical across differently-shaped screens)
      for free, since every player now shares the literal same world.
- [x] Driftwood switched from a fixed crossing *time* to a fixed
      crossing *speed* (`DRIFTWOOD_SPEED`, world px/sec) — with a world
      ~3.5x bigger per axis, a fixed time would have made driftwood
      cross it just as fast as it used to cross the old screen-sized
      one, i.e. noticeably faster in absolute terms. Also added more
      rocks (5→12) and driftwood (2→4), and raised the fish/shark caps
      (10→30, 2→5) so the ~12x bigger world doesn't feel emptier.
- [x] The lake background (previously one `Graphics.generateTexture()`
      baked at screen size) had to change — baking that at the world's
      actual size would be a raster texture tens of MB in size, a real
      risk on lower-end mobile GPUs. Water is now a small repeating
      tile via `TileSprite`; the land/beach/grass ring is drawn live
      (not baked) directly into the scene, since unlike the water's
      ripples it's a modest, one-time number of shapes. Border
      thickness is symmetric on all sides now and a fixed world
      constant — the old taller top border existed only to reserve
      space for the HUD, and the HUD is a genuine screen-space overlay
      now (every HUD element uses `setScrollFactor(0)` so it stays
      fixed while the world scrolls underneath).
- [x] Minimap is hand-drawn (a `Graphics` object redrawn every frame
      from live positions, the same pattern already used for the health
      bar and hook-range circle), not a second Phaser camera — the
      scope is deliberately minimal (boundary + player dots only, no
      fish/rocks/driftwood, per the user's choice), and a camera-based
      minimap would need an explicit "ignore" list of every other game
      object to hit that same scope; drawing exactly what's wanted
      directly has no such list to maintain as new object types get
      added later.
- [x] Planned with the user before writing any code, given the size of
      the change (touches nearly every subsystem) — see the questions
      asked about world size, optical zoom, and minimap scope, all
      reflected in the choices above.
- [x] Verified thoroughly via direct state inspection rather than just
      watching it play out, since this session's Browser pane hit its
      well-known "reports visible but `requestAnimationFrame` never
      fires" quirk partway through (confirmed independently of any of
      this session's code — even a freshly-scheduled, unrelated `rAF`
      callback never ran). Worked around it by calling
      `camera.preRender()` directly in a loop to force the follow-lerp
      to converge deterministically instead of waiting on the frozen
      loop: confirmed the camera clamps exactly to the world's bounds
      at the boat's spawn corner, and converges to *exactly* the boat's
      position (matched to sub-pixel precision) once far enough from
      any edge to be unclamped. Also confirmed live: correct rock/
      driftwood counts, positions, and (for a rotated piece) body angle;
      the minimap's dot position and world-boundary aspect ratio match
      the math exactly; and a full two-tab multiplayer test (existing
      distinct-`playerId` methodology) showing a remote boat at the
      exact synced world position, at the correct fixed scale, as a
      correctly-colored second dot on the minimap. No console errors
      throughout. What this session could *not* verify — genuine touch
      input against the new camera-relative HUD, and real-device
      memory/performance of the new tiled-water/live-border background
      — needs a real-phone look, flagged below.

## Done (v30)
- [x] Fixed fish swimming too fast in too big a circle — a real bug left
      over from v29's world-size pivot, reported after a real-phone test
      of that change. `FISH_CIRCLE_RADIUS` used to be `LAKE_W / 32`, which
      made sense when the lake was screen-sized, but once `LAKE_W` became
      the ~3.5x-bigger fixed world width, the orbit radius (and therefore
      the fish's actual px/sec speed at the same angular rate) grew right
      along with it — nothing about a fish's own swim circle should scale
      with how big the lake is. `FISH_CIRCLE_RADIUS` is now a fixed 30px
      world-space constant (same fixed-regardless-of-world-size treatment
      already given to the boat/rocks/hitboxes via `WORLD_OBJECT_SCALE` in
      v29), and `FISH_ANGULAR_SPEED` was also slowed (π/2 → π/3 rad/sec,
      a 6s loop instead of 4s) for a calmer swim on top of that.
- [x] Raised `FISH_MAX` 30 → 120. Root cause of "too few fish": v29 scaled
      the fish cap by `WORLD_SIZE_MULTIPLIER` (3.5x, a *linear* dimension)
      to match the bigger world, but the world's *area* actually grew by
      3.5² ≈ 12.25x — so fish density had quietly dropped to under a third
      of the original screen-sized lake's. 120 (10 original × ~12.25x
      area) restores that original density across the bigger world.
- [x] Added "different fish types with different swim patterns/speeds" to
      Next up, per the user's ask, for whenever variety is wanted beyond
      the current one-size-fits-all fish/shark orbit behavior.
- [x] Verified via direct scene inspection (`window.__debugScene`, removed
      before commit): confirmed exactly 120 fish spawn; manually stepped
      `updateFish()` with real millisecond deltas and confirmed a fish's
      orbit radius measures exactly 30px and its angle advances at exactly
      π/3 rad/sec; confirmed the nearest fish to a fresh spawn (worst-case,
      a corner of the world) was ~344px away — about 4.6s of travel at
      base boat speed, comfortably inside the "never more than 10s without
      a fish" target. `node --check` passed throughout.

## Done (v31)
- [x] Raised `FISH_MAX` 120 → 200 per direct request for noticeably more
      fish, past the area-density-matching baseline v30 established.
- [x] Raised `BOAT_SPEED` (the starting/base speed, before any Boat Speed
      upgrades) 75 → 100, reported as a little slow.
- [x] Verified via direct scene inspection (`window.__debugScene`,
      removed before commit): confirmed exactly 200 fish spawn and
      `scene.boatSpeed` reads 100 on a fresh game. `node --check` passed.

## Done (v32)
- [x] Camera now zooms out slightly as the (repeatable, uncapped) Hook
      Range upgrade grows — fixes the range circle running off the edge
      of the screen on a big enough range, reported worst on mobile
      where the viewport is smallest. `updateRangeZoom()` solves directly
      for the zoom that keeps the circle inside the smaller screen
      dimension (with a margin), so it adapts to whatever screen it's
      running on rather than a fixed zoom-per-purchase guess; floored at
      `MIN_RANGE_ZOOM` (0.5) so a heavily upgraded player doesn't zoom
      the whole game out to nothing. Eases in via Phaser's built-in
      `Camera.zoomTo()` on purchase; set once (non-animated) at the end
      of `create()` too, so it's correct from the start on any screen.
- [x] The range circle itself (`drawHookRange()`) needed no changes — it
      already draws in world pixels, so it automatically renders smaller
      once the camera zooms out.
- [x] Known, accepted trade-off: this game has one camera, and every HUD
      element (fish count, shop row, joystick, hook button, restart
      button, minimap) is pinned to it via `setScrollFactor(0)`. Scroll
      factor only cancels a camera's *pan*, not its *zoom* — so the HUD
      shrinks by the same modest factor as the world when this triggers.
      Accepted since the requested zoom is meant to be slight and this
      avoids a much bigger change (a dedicated second UI camera, with
      its own "which objects belong to which camera" bookkeeping for
      every object created at runtime — fish, sharks, remote players).
      Flagged below for a real-phone look; a UI camera is the documented
      fallback if the HUD shrink turns out to matter in practice.
      **Update**: it mattered — a real-phone test showed the HUD visibly
      misaligned from the screen edges, not just shrunk (zoom scales
      around the camera's center, so a "fixed" element actually drifts
      toward the middle, not just shrinks in place). Fixed in v33 below.
- [x] Verified via direct scene inspection (`window.__debugScene`,
      removed before commit): at the starting `HOOK_RANGE` (125) zoom
      computed as 1 on a normal-sized viewport (and correctly <1 on a
      deliberately tiny 313x554 test viewport, confirming the formula
      adapts rather than assuming a fixed screen size); simulated 8
      successive range purchases and confirmed zoom decreases each time
      and clamps at exactly `MIN_RANGE_ZOOM` from the 4th purchase
      onward; manually stepped Phaser's internal loop
      (`game.loop.step()`, same rAF-freeze workaround as v29) to confirm
      the `zoomTo()` tween actually eases from 1 to the exact target
      zoom rather than snapping or stalling partway. Confirmed visually
      in the Browser pane: boat/fish/HUD all render proportionally
      smaller at a reduced zoom, HUD icons/text stay legible. `node
      --check` passed throughout.

## Done (v33)
- [x] Fixed a real bug reported right after a real-phone test of v32: the
      HUD wasn't just shrinking at reduced zoom, it was visibly
      misaligned from the screen edges even with no upgrades bought,
      and badly so after a couple of purchases. Root cause turned out
      worse than v32's own documented trade-off assumed — Phaser's
      `setScrollFactor(0)` cancels a camera's *pan* but not its *zoom*,
      and zoom scales around the camera's *center*, so a "fixed" HUD
      element on a zoomed main camera doesn't just shrink in place, it
      visibly drifts toward the center of the screen. That's the
      misalignment the user saw.
- [x] Fix: a second camera, `this.uiCamera`, added at the same viewport,
      permanently at zoom 1 and never scrolled. Every existing HUD
      element (already marked `.setScrollFactor(0)`, which was already
      this file's "this is HUD" convention) is claimed exclusively by
      `uiCamera` via `.ignore()`; everything else is claimed exclusively
      by `this.cameras.main`. The one-time split for objects that exist
      from scene start happens once at the end of `create()`, filtering
      `this.children.list` by `scrollFactorX/Y === 0` — no per-element
      code changes needed at any of the ~20 existing `.setScrollFactor(0)`
      call sites. Objects created later at runtime aren't covered by that
      one-time split, so `spawnSwimmer()` (fish/sharks) and
      `addRemoteBoat()` (remote players) each call `uiCamera.ignore()` on
      their own new objects right after creating them.
- [x] One knock-on fix this required: `pointer.worldX/worldY` reflect
      whichever camera Phaser most recently hit-tested the pointer
      against, and with two overlapping full-screen cameras that's no
      longer reliably the main one. The desktop click-to-cast handler now
      calls `this.cameras.main.getWorldPoint(pointer.x, pointer.y)`
      explicitly instead of trusting the ambient `pointer.worldX/Y`.
- [x] Verified via direct scene inspection (`window.__debugScene`,
      removed before commit) and screenshots at multiple zoom levels:
      confirmed the upgrade shop row, minimap, and fish-count box stay
      flush against the screen edges at both zoom 1 and the 0.5 floor
      (previously drifted toward center); confirmed a *real* click on the
      Hook Range button correctly registered through the new two-camera
      setup (`hookRange` and fish count both updated correctly); proved
      the `pointer.worldX/Y` risk concretely by simulating Phaser
      updating the pointer against each camera in turn — against
      `uiCamera` it read back raw screen coordinates (wrong), against
      `main` (and via the new explicit `getWorldPoint()` call) it matched
      the correct scrolled/zoomed world position. `node --check` passed
      throughout.

## Done (v34)
- [x] Capped the Hook Range upgrade at 6 purchases (new
      `UPGRADE_RANGE_MAX_PURCHASES` constant + a `this.hookRangeUpgrades`
      counter). Real-phone feedback after v33's HUD fix: even with the
      camera correctly zooming out and the HUD correctly staying put, the
      range circle itself starts running off the screen again after 6
      purchases — `MIN_RANGE_ZOOM` (0.5) is a hard floor on how far the
      camera will zoom out, so past a certain `hookRange` no amount of
      zooming can keep pace with it. Capping the upgrade is simpler than
      chasing a lower zoom floor, which would shrink the world (and HUD)
      even further just to accommodate an extreme edge case. The button
      dims via the existing `isAvailable()`/alpha mechanism already used
      by Repair when at full health — no new UI code needed.
- [x] Fixed the fish-count HUD text (and its box) being unreadably small
      on a real phone — it used plain `UI_SCALE`, not `TOUCH_UI_SCALE`,
      so it never got the 0.85 floor that protects every other touch HUD
      element (joystick, hook/restart buttons, remote nickname labels)
      from shrinking all the way down with a short screen. Same root
      cause and same fix as v22/v23/v26's versions of this exact bug.
- [x] Verified via direct scene inspection (`window.__debugScene`,
      removed before commit): simulated 8 Hook Range purchases through
      the real `tryPurchase()` path — confirmed exactly 6 succeed
      (`hookRange` stops at 275), the button correctly dims to 0.4 alpha
      and `isAvailable()` reads false from the 6th purchase on, and
      further attempts are silent no-ops that don't spend fish. Confirmed
      the font-size formula: in this environment's tiny non-touch test
      viewport (no 0.85 floor applies) it read as small as 4px, and
      recomputing with the touch floor applied (as it would be on the
      user's real phone) gives 13px — matching the same fix already
      proven out in v22/v23/v26. `node --check` passed throughout.

## Done (v35)
- [x] **Shared fish/shark pool across every connected player**, requested
      as the next feature after the camera/HUD work settled. Previously
      fish and sharks were fully local per-player state — two people
      "playing together" each had their own independent 200-fish lake,
      so there was nothing to actually compete over despite the game
      already having boat-vs-boat battling. Now there's one shared pool:
      everyone sees the same fish at the same positions, and catching
      one removes it for everyone else too. `FISH_MAX`/`SHARK_MAX` are
      now global caps, not per-player — a felt gameplay change, not just
      a technical one, flagged for awareness.
- [x] Reused the exact trick `updateDriftwood()` already established for
      "every client must independently compute the same result for a
      moving thing, with zero ongoing network cost": sync only the
      *spawn* event (orbit center, direction, starting angle, spawn
      time, pushed once under `/fish`) and the *catch* event (the record
      deleted once), never the live position. Every client computes a
      fish's current position each frame as
      `angle0 + dir * FISH_ANGULAR_SPEED * (elapsed since spawnTime)` —
      also replacing the old per-frame `angle += ...` accumulation,
      which could theoretically drift between clients at different frame
      rates even before sharing was a goal.
- [x] `spawnFish()`/`spawnShark()` now only decide whether a new fish
      should exist (same population-cap check as before, just now
      checking the shared count) and push its parameters; `addFish()`
      (new, modeled on `addRemoteBoat()`) is the single place that ever
      creates a sprite, invoked via a `child_added` listener for every
      client including whoever pushed it — so there's exactly one
      spawn-a-fish code path, not a separate "mine" vs. "theirs."
      `spawnSwimmer()` is retired.
- [x] No leader election for spawning — every connected client's
      existing timers keep independently checking the shared count
      before adding one, which converges to effectively one spawner in
      steady state (a push echoes back fast enough that the next timer
      tick already sees the top-up'd count). A brief over-cap race at
      the boundary, or while a newly-joined client's listener is still
      catching up, is possible but rare, self-correcting, and accepted
      — consistent with this project's existing tolerance for this class
      of trade-off elsewhere (driftwood/rocks' own no-leader-election
      design, the optimistic non-transactional catch below).
- [x] Catching claims a fish by deleting its record, non-transactionally
      — a genuinely simultaneous catch by two players could in theory
      let both register locally before either's delete propagates. Rare
      and low-stakes, same risk tolerance already accepted for the
      hit/steal system.
- [x] The one-time initial population burst (used to be an unconditional
      `for` loop spawning `FISH_MAX` fish at the very start of every
      single player's `create()`) moved into `setupFishSync()`, gated on
      the initial Firebase snapshot actually arriving first — spawning
      blind at t=0 like before would have made every newly-joining
      player redundantly re-fill an already-full shared lake. A restart
      or a new join now correctly tops up only the gap, if any (usually
      none, since the pool persists in Firebase across sessions once
      any player has ever filled it).
- [x] Verified via direct scene inspection and a genuine two-tab test
      (distinct `playerId` per tab, the established methodology):
      confirmed exactly 200 fish spawn to Firebase on a cold-start empty
      pool and the cap holds under repeated forced `spawnFish()` calls;
      confirmed the elapsed-time position formula matches a live sprite
      to sub-pixel precision; confirmed both tabs compute the *exact*
      same position (matched bit-for-bit at a shared timestamp, not just
      "close") for the *same* fish id rather than independent sets;
      confirmed catching a fish in one tab made it vanish in the other
      within about a second; confirmed restarting one tab did not clear
      the other tab's fish or Firebase's `/fish` data, and the restarted
      tab correctly re-synced its full local sprite set from the
      still-existing shared pool instead of re-populating from scratch.
      No console errors in either tab throughout. `node --check` passed.

## Done (v36)
- [x] Fixed a real cross-device bug found testing v35 (a phone and a
      computer playing at the same time): driftwood rendered in visibly
      different places on each device. Root cause: driftwood's (and
      fish's) "zero ongoing network traffic" sync computes position from
      `Date.now()`, which silently assumed every device's clock reads
      the same real moment — true enough for two browser tabs sharing
      one computer's system clock (all that had been tested), false
      across genuinely different physical devices, which can disagree by
      real seconds.
- [x] Added `serverNow()`, next to the Firebase init: `Date.now()`
      corrected by Firebase's own `.info/serverTimeOffset` (a live path
      giving this client's clock's difference from the server's).
      `updateDriftwood()`, `updateFish()`, and `pushSwimmer()`'s
      `spawnTime` all switched from raw `Date.now()` to `serverNow()`,
      so every device's own clock bias cancels out of the elapsed-time
      formulas instead of compounding into a visible position mismatch.
- [x] Also fixed, in the same pass since it touches overlapping code:
      remote player boats snapping directly to each new synced position
      (~10x/sec) instead of moving smoothly, reported as choppy.
      `updateRemoteBoat()` now only records a target position/rotation;
      a new per-frame `updateRemoteBoatVisuals()` eases the sprite
      toward it (`Phaser.Math.Linear` for position, the angle-aware
      `Phaser.Math.Angle.RotateTo` for rotation so a boat turning past
      +-180 degrees takes the short way around) and redraws the
      label/health bar/hook-rope from the sprite's current eased
      position each frame, so they stay visually attached to the
      gliding boat instead of jumping ahead of it.
- [x] Verified via direct scene inspection: forced a nonzero
      `serverTimeOffset` and confirmed `updateDriftwood()`/`updateFish()`
      positions shift accordingly, proving the call sites genuinely use
      it; a real two-tab test computed driftwood's position in both tabs
      at the same `serverNow()` instant and got movement that exactly
      matched `DRIFTWOOD_SPEED * elapsed` (188.9px for a 3.778s gap in
      both, to the same decimal), confirming both tabs now agree via the
      corrected clock. For the boat smoothing, patched
      `updateRemoteBoatVisuals()` to log samples and captured a real
      cross-tab position sync: the remote sprite eased 2500 to 500 over
      many frames, closing ~25% of the remaining distance each step
      (2500, 2000, 1625, 1343.75, ...), not snapping; confirmed the
      label stayed pixel-matched to the sprite's x throughout. No
      console errors in either tab. `node --check` passed throughout.

## Done (v37)
- [x] Database security rules, prompted by Firebase's repeated
      "insecure rules" emails about the open test-mode rules. New
      `database.rules.json` (pasted into the Firebase console's Realtime
      Database > Rules tab — not deployed automatically): every
      read/write requires sign-in; a player can only write their own
      `/players/{uid}` and read their own `/hits/{uid}` inbox; anyone
      signed in can push a hit to another player's inbox, but only the
      owner can delete from it; fish records can only be created or
      deleted (caught), never edited; every record's fields are
      type/range-checked and unknown fields rejected; everything outside
      `/players`, `/hits`, `/fish` is denied.
- [x] Identity now comes from Firebase Anonymous Auth (signed in
      silently at page load, SESSION persistence: a refresh keeps the
      same uid/boat, a second tab gets its own) instead of a random
      `localStorage` id the rules couldn't verify. The old `localStorage`
      id stays as a fallback if sign-in fails, so the game keeps working
      under the old open rules until Anonymous sign-in is enabled in the
      console. Play waits on sign-in (`authReady`) before starting
      `MainScene`.
- [x] Verified locally on the fallback path (Anonymous sign-in not yet
      enabled: `auth/configuration-not-found`, warning logged, game
      started and synced normally); the synced `/players` record has
      exactly the 10 fields the rules require.
- [x] Console setup done and rules published. Anonymous sign-in needed
      two settings (the project was upgraded to Identity Platform for
      30-day anonymous-account cleanup): the Anonymous provider enabled
      AND Authentication > Settings > User actions > "Enable create
      (sign-up)" checked. Missing either one fails with
      `auth/admin-restricted-operation`.
- [x] Verified after publishing: unauthenticated REST reads and writes
      are denied; the game signs in anonymously, syncs its boat record,
      and sees the shared fish pool (205 fish incl. 5 sharks); writing
      another player's boat and editing an existing fish are both
      rejected with PERMISSION_DENIED.
- [ ] Two ghost boats left over from the switch (old `p-...` ids,
      `p-lukmqhq1` and `p-tb1qskla`) are stuck in `/players`. No
      signed-in player owns those ids, so no client can remove them —
      delete them by hand in the Firebase console.
- Not prevented (no server-side game logic): a determined player can
      still edit their own boat's stats or spam hits/fish within the
      validated ranges. The rules stop vandalism (wiping or rewriting
      other players' data, dumping junk into the database), not cheating.

## Done (v38)
- [x] Random spawn point instead of every player starting on the same
      bottom-left coordinate. New `pickSpawnPoint()` rejection-samples
      a point in the water at least `SPAWN_SHORE_MARGIN` (90px) from
      the shore and `SPAWN_CLEARANCE` (40px) clear of the boat's hull
      to every rock and every driftwood lane, falling back to the old
      fixed spot after `SPAWN_MAX_ATTEMPTS` (50). Re-rolled on every
      restart since it runs in `create()`. Other players' boats aren't
      avoided (not loaded yet when it runs).
- [x] Verified: 2000 sampled picks never violated any clearance (closest
      rock 88.2px vs. 87 required, closest lane exactly the 75 required,
      closest shore exactly 90), spread across the whole lake, and never
      hit the fallback. In the real game, a start plus three restarts
      gave four different spawn points, each at full health (no instant
      collision), with the camera already centered on the boat and the
      position synced to Firebase.
- [x] Confirmed working on a real phone.

## Done (v39)
- [x] Animated rotate-your-phone picture on the portrait overlay
      (`#rotate-prompt`): an inline SVG phone outline turns a
      quarter-turn counterclockwise (CSS keyframes, holds sideways,
      then resets) beside a curved arrow pointing the same way, with
      the existing text underneath. `prefers-reduced-motion` disables
      the animation.
- [x] Verified at a phone-sized portrait viewport with touch emulated:
      overlay shows, animation runs, screenshots frozen at the start
      and middle of the cycle show the phone upright and then sideways.
      Still hidden on desktop.
- [x] Confirmed working on a real phone.

## Done (v40)
- [x] Three fish kinds (`FISH_KINDS`): minnow (50% of spawns, small,
      fast darting wobble loop, 11px catch radius, worth 1), bass (40%,
      the original fish, worth 2), catfish (10%, big, slow wide
      figure-eight, 24px catch radius, worth 5). All look like the same
      dark shadow while swimming; kind shows through size and movement,
      then its own color once caught. A "+N" popup floats up from the
      boat on delivery. Sharks still swim and look exactly like a bass.
- [x] Kind is stored on the shared `/fish` record (`kind` field, picked
      by weighted random in `pushSwimmer()`), so all players agree;
      missing/unknown kind = bass, so pre-existing fish keep working.
      `updateFish()` now uses `fishPathOffset()` per path shape and
      faces each fish along its direction of travel by sampling the
      path slightly ahead. `database.rules.json` accepts the new
      optional `kind` field.
- [x] Verified locally (test fish injected straight into the scene, since
      the live rules didn't accept `kind` yet): each path stays within
      its declared reach (minnow 24.3/25, bass 30/30, catfish 70/70),
      speeds as designed (minnow 25-66 px/s, bass a steady 31.4 like
      before, catfish 15-31), 20k weighted picks came out 49.8/40.4/9.7%;
      each kind catches at catch radius - 1 and not at + 1, tints its own
      color, and adds 1/2/5 on delivery with a matching "+N" popup that
      fades out in ~1s; a legacy record with no kind behaves as bass
      (+2); a shark still swaps to its red texture, adds 0, and deals
      20 damage. No console errors.
- [x] Rules published, then code pushed. Live check as a signed-in
      client: fish records with `kind` minnow/catfish accepted, a bogus
      `kind` ("whale") rejected with PERMISSION_DENIED, and a record
      with no `kind` still accepted (test records removed afterwards).
      At push time the lake held 195 pre-kind fish (all bass) and 1
      shark; new kinds fill in as those get caught and replaced.
- Economy note: the average catch is now worth ~1.8 instead of 1, so
      upgrades came roughly twice as fast (confirmed on a real phone) —
      fixed in v41.
- [x] Real-phone test: minnows feel great. Catfish and bass are too
      similar-looking — revisit when doing real textures (see below).

## Done (v41)
- [x] Rising upgrade prices: each purchase of Boat Speed, Hook Range,
      or Hook Speed raises that upgrade's own price by
      `UPGRADE_COST_INCREASE` (2), so 5, 7, 9, 11... Repair stays flat
      at 3 (a heal, not a permanent boost). Prices reset on restart
      since the shop defs are rebuilt in `create()`. Hook Range shows
      "Max" once capped instead of a price it can't use.
- [x] Verified: Boat Speed charged 5/7/9; Hook Range charged
      5/7/9/11/13/15, then showed "Max" and refused a 7th; Repair
      charged 3 both times; with 6 fish Hook Speed bought once (5) then
      dimmed at its new 7 price; restart reset every price to its start.

## Done (v42)
- [x] Sustained obstacle contact now keeps dealing damage. Reported on
      a real phone: a log could push the boat across the whole lake
      while dealing damage only once, because damage was only triggered
      by Matter's `collisionstart` (contact begins). Now
      `collisionactive` (contact continues) triggers it too, and
      `HIT_COOLDOWN_MS` went from 800 to 1000, so continuous contact
      with a log or rock costs 5% once per second.
- [x] Verified: parked the boat in front of a moving log; it was pushed
      continuously (gap to the log held at ~48px) and health went
      100, 95, 90, 85, 80, 75 at roughly 1-second intervals over 5s.

## Done (v43)
- [x] Hull upgrade (5th shop button, shield icon, 5 fish +2 per buy,
      capped at 5). Each level: +25 max health (`hullMaxHealth()`,
      100 -> 225) with current health scaled to keep the same ratio;
      +12% boat size (`hullScale()`, 1 -> 1.6x) via `applyHullSize()`,
      which scales the Matter body with the sprite and re-applies
      `setFixedRotation()` (scaling resets inertia); speed x0.88 per
      level (`hullSpeedFactor()`), applied on top of Boat Speed.
      Damage stays in fixed points. Repair now heals to `this.maxHealth`.
- [x] Synced as `hullLevel` on `/players/{uid}` (clamped 0..5 on read,
      missing = 0 for older clients). Remote boats scale their sprite,
      health bar (via shared `drawBoatHealthBar()`), label offset, and
      hook hit radius (`BOAT_HIT_RADIUS * scale`) to match. Own text
      popups (Ouch, Shark Attack, +N) offset by scale too.
- [x] `database.rules.json`: `health` max raised 100 -> 225, optional
      `hullLevel` (0..5) accepted.
- [x] Verified locally: buying 5 levels from 50/100 health gave
      62.5/125, 75/150, 87.5/175, 100/200, 112.5/225; prices 5/7/9/11/13
      then "Max" and a refused 6th; body 54x18 -> 86x29; rotation stayed
      locked (inertia Infinity) after every resize; velocity 100, 88,
      77.4, 68.1, 60, 52.8 px/s by level; with 6 speed upgrades 190 vs
      100. A fake level-5 remote boat rendered at 1.6x with a 50%
      (112.5/225) bar, a record with no `hullLevel` at 1x, a bogus
      level 999 clamped to 5; a hook 35px from the big boat hit it
      (base radius 26). Five shop buttons fit at 667x375 (x 279-662,
      fish counter ends at 72).
- [x] Rules published, then pushed. Live check as a signed-in client:
      a level-5 record with health 225, fractional health (112.5), and
      a record with no `hullLevel` were all accepted; `hullLevel` 6 and
      health 226 were rejected. Test record removed afterwards.

## Done (v44)
- [x] Shark damage scales with hull level: `SHARK_DAMAGE_PERCENT` (20)
      + `hullLevel * SHARK_DAMAGE_PER_HULL_LEVEL` (5), so 20 -> 45 at
      level 5 — always exactly 20% of max health, since the hull adds
      25 max health per level. Requested after the v43 phone test.
- [x] Verified: a shark delivered at each hull level 0-5 dealt
      20/25/30/35/40/45 damage against max health 100/125/.../225
      (20% every time).

## Done (v45)
- [x] Rock gardens in the top-left and bottom-right corners (mirrored):
      an L-shaped outer wall and an inner wall ~350px further in, with
      gap tiers fitting hull level 0-1 (most), 0-2 (a few), 0-3 (one
      per wall), and nothing for 4+. Inner area is deeper than max hook
      range (275) from outside. Mossy tint, harmless, shown on the
      minimap, excluded from spawns. Normal rock at (0.20, 0.18) removed
      since it sat inside the top-left garden.
- [x] Custom circle-vs-boulder collision (`resolveGardenCollisions()`)
      instead of Matter, after measuring Matter's behavior: through a
      test gap, Matter let boats 2-3px too wide squeeze through, and the
      rectangular hitbox at any angle blocked even level 0 from gaps it
      should fit. A first version of the custom check (push out of each
      boulder in turn) still let every level through gaps one tier too
      narrow; snapping to the two circles' intersection point fixed it.
- [x] Verified: 420 randomized drives (every level, both corners, both
      walls, approach angles up to 70° off straight, random sideways
      offsets) — every crossing went through a gap its level is allowed
      in; levels 0-1 used all three tiers, level 2 only tiers 2-3, level
      3 only tier 3, levels 4-5 never got in. Straight-on, each tier
      admits exactly its intended levels. Every driftwood lane is at
      least 130px from both gardens; 3000 spawn picks never landed in
      one. Screenshots show both walls in game and both gardens on the
      minimap at 667x375.

## Done (v46)
- [x] Garden boulders now deal damage like normal rocks (shared
      `hitObstacle()` cooldown: 5 on contact, 5/sec while pressed).
      Reported from a phone test: a boat trapped in a garden nearly
      soft-locked, since harmless boulders meant it could never sink,
      and touch devices only get the Restart button after sinking.
- [x] Verified at 667x375 with touch: a level-5 boat inside the
      top-left garden rammed a boulder until it sank (225 -> 0), and the
      Restart button appeared. After restarting, pressing against a
      boulder went 100, 95, 90, 85 at 1-second steps and stopped as soon
      as it let go.

## Done (v47)
- [x] Texture setup for real art. `TEXTURE_SPECS` lists all 18
      texture keys with exact sizes and an optional `file`;
      `prepareTextures()` loads files resized to exactly that size and
      falls back to the code drawings for everything else. New
      TEXTURES.md art brief (sizes, facing, hitboxes, tint behavior,
      what isn't swappable yet) and `assets/textures/` folder.
- [x] Boats get a separate texture per hull tier (levels 0-1, 2-3, 4-5);
      placeholders are the canoe recolored brown, green, and white with
      blue trim. Fish get one texture per kind, drawn at that kind's
      size. Garden boulders get their own mossy texture instead of a
      tinted, scaled normal rock.
- [x] Verified with no files: all 18 keys exist at their listed sizes;
      buying hull levels swaps tier textures at levels 2 and 4 with the
      hitbox unchanged (54x18 up to 86x29) and rotation still locked;
      200 fish use their kind's texture, the 5 sharks the bass one.
      With temporary test files: a 4x SVG boat came out at exactly
      76x34 with the hitbox still 54x18 and showed in game; a catfish
      file loaded and, when caught, dropped its tint while a code-drawn
      bass still got its green tint; a missing file logged a warning
      and fell back; file art survived a restart. Test files deleted.

## Done (v48)
- [x] First real art: four boat SVGs in `assets/textures/` (drawn at
      4x, 304x136), hooked up in `TEXTURE_SPECS`. Style taken from the
      user's references (flat vector warship progression, plus a pixel
      art boat's colors), re-themed for fishing: rowboat (levels 0-1),
      striped-sail skiff (2-3), "Leviathan Hunter" steam warship with
      cannons, harpoon launcher, shark-mouth bow and smokestack (4-5),
      and a sunk/wreckage texture. Same fisherman on all of them.
- [x] Verified: previewed each at 4x, at game size (76x34) and at 1.6x
      (max hull) before hooking them up; in game all four loaded from
      their files, your own boat plus remote boats at levels 1, 3, 5
      and a sunk one all rendered with health bars and labels in the
      right places, hitbox unchanged.
- Note: after a deploy, a phone may show the old look until the page
  is reloaded (browser cache).

## Done (v49)
- [x] Sharp rendering, reported as fuzzy boats (especially on mobile).
      Two causes: the canvas drew at 1 pixel per CSS pixel, so phones
      (2-3 physical pixels per CSS pixel) stretched it; and textures
      were stored at 1x, then enlarged up to 1.6x for big hulls. Now the
      canvas renders at the device pixel ratio (capped at 3), cameras
      zoom by DPR to keep all layout in CSS pixels, text renders at DPR,
      and every texture (files and code drawings) is stored at
      TEXTURE_RES = ceil(DPR x 1.6) (max 5) with WORLD_OBJECT_SCALE
      compensating. See ARCHITECTURE.md "High-density screens".
- [x] Verified at DPR 1 and with `?dpr=3` (canvas 2100x1260 shown at
      700x420): hitboxes unchanged (boat 54x18, rock radius 20,
      driftwood 46x16) and on-screen sizes unchanged (boat 76x34, fish
      13/20/32, shop icons at UPGRADE_ICON_SIZE); title screen lines up
      with the HTML nickname box; real clicks on Play and on a shop
      button worked (bought Boat Speed, no accidental cast); the screen
      center maps to the camera's world center; the hook button cast on
      a real tap; joystick math gives (1,0) / (0,-1) for right / up.
      Level-5 and level-3 boats look sharp in a screenshot.
- [ ] Confirm on a real phone that it's sharp and that touch controls
      still feel right (the browser pane can only simulate DPR).

## Done (v50)
- [x] Fish art (SVG, in `assets/textures/`): minnow (silver tetra,
      neon stripes, red tail), bass (grumpy olive largemouth, spiky
      ridge, angry brows), catfish "Old Whiskers" (wide head, four long
      whiskers, rusty hooks in its lip), and the revealed shark (scarred
      hammerhead with red war paint, glowing eyes, a snapped harpoon).
      Fixes the "catfish and bass look too similar" note: the catfish's
      whiskers give it a silhouette nothing else has.
- [x] Verified: previewed each as true colors and as the swimming shadow
      (multiplied by FISH_SUBMERGED_TINT at 55% opacity) at game size;
      thickened and spread the catfish's whiskers after the first
      preview showed them disappearing in the shadow. In game, all four
      loaded from files; swimming shadows and caught colors (including
      the shark reveal) displayed correctly.
- [x] Next: water and beaches — done in v51.

## Done (v51)
- [x] Water and shore art. New 256x256 water tile (flat blue, cartoon
      wave crests, sparkles). The shore is now art instead of live code
      drawing: a 512x88 strip (grass with treetops and flowers, beach
      with shells, pebbles, a starfish and a crab, a foam line, and a
      shallow-water band fading into the lake) repeated along all four
      edges, plus a corner piece with a lighthouse. Tiles stored at
      TILE_RES (screen density) to keep GPU memory down.
      `tools/make_shore_svgs.py` generates the three SVGs.
- [x] Verified in game: all three loaded from files; top and right
      edges, the top-right and bottom-left corner joins (sand and foam
      turn the corner cleanly, the lighthouse sits on the point, trees
      hide where strips end) and the top-left rock garden all look
      right; the shoreline physics are unchanged.
- [x] Next: the hook and fishing line — done in v52.

## Done (v52)
- [x] Hook and fishing line. The hook is now a bobber (`hook.svg`: red
      and white, yellow tip, gold hook charm; 18x18, up from 14), also
      used as the phone hook-button icon (`HOOK_BUTTON_ICON_SIZE`). The
      line (`drawFishingLine()`, shared with remote boats) leaves from
      the rod tip at the bow instead of the boat's center, is pale with
      a faint shadow instead of dark brown, and is a sagging quadratic
      curve that pulls taut while reeling in and sways slightly.
      `spawnSplash()` draws a ripple ring where the hook lands and where
      it hooks a fish. New depths: line and hook above swimming fish,
      caught fish above the hook.
- [x] Verified in game: hook loaded from its file; own cast showed the
      curved line from the rod tip to the bobber; a remote boat's line
      drew the same way; a catch put the fish (true colors) above the
      bobber with a splash ring and a taut line; the hook-button icon
      was enlarged after the first look showed it too small.

## Done (v53)
- [x] Different fishing gear per boat design (requested): bobber for the
      rowboat, triple hook (`hook-treble.svg`) for the skiff, and a
      working harpoon (`hook-harpoon.svg`) for the warship, fired from
      its bow launcher on a heavier tan rope. The warship shows an empty
      launcher (`boat-tier2-empty.svg`) while the harpoon is out.
      Rotating gear points along the line; catches sit on the gear's
      point (on the harpoon's tip). Remote boats show the same from
      their synced hull level and hookOut, and the phone hook button's
      icon follows the current gear. See `HOOK_GEAR`.
- [x] Verified at 667x375 with touch: level 2 cast the triple hook
      (rotated along the line) with the button icon switched to it;
      level 4 fired the harpoon, the boat swapped to the empty launcher
      while it was out and back to loaded after; a caught catfish sat
      exactly on the harpoon's point (0px off); a remote level-5 warship
      with hookOut showed an empty launcher and a rotated harpoon on a
      rope. No console errors.

## Done (v54)
- [x] Rowboat bobber redrawn: the round, half-red/half-white top view
      with a center tip looked like a Pokéball, so it's now a classic
      pear-shaped float bobbing upright (red top, white bottom, antenna,
      ripple rings), with the waterline at the hook point.
- [x] Sailing skiff gets a fishing rod (with a reel, in a holder near
      the bow) so its triple hook hangs off something; its line now
      leaves from that rod's tip. The rowboat's line origin was also
      moved to exactly its drawn rod tip (`HOOK_GEAR` rod values now
      match the SVGs).
- [x] Verified in game with the camera zoomed in: the float reads as a
      float, both lines start at their rod tips, the hook-button icon
      shows the new float for the rowboat.

## Done (v55)
- [x] Rock and driftwood art (rock garden boulders deliberately left for
      later). `rock.svg`: faceted granite boulder with cracks, moss and
      barnacles, sitting in a foam ring that ends exactly at the radius-20
      hitbox; rocks now each get a fixed rotation (`i * 2.4`) so they
      don't look identical. `driftwood.svg`: weathered log facing its
      direction of travel (right; vertical logs are rotated so they face
      down, their direction), tree-ring cut back end, broken front end
      with foam, bark, knots, branch stub, moss, and a turtle riding it.
- [x] Verified in game: both loaded from files; hitboxes unchanged
      (rock radius 20, log 46x16, shown at 40 and 46x16); a horizontal
      and a vertical log both show their foam on the side they move
      toward; readable at normal zoom.
- [x] Remaining art: the five shop icons — done in v58.

## Done (v56)
- [x] Rock gardens are now circular (requested): two curved walls of
      boulders on quarter circles centered on each lake corner (radius
      680 outer, 360 inner), shore to shore, replacing the L-shaped
      walls. Same tier rules (most gaps fit levels 0-1, a few level 2,
      one per wall level 3, none level 4+), same custom collision. See
      `GARDEN_WALLS` / `gardenWall()`.
- [x] Garden boulder art with flowers (requested): three variants
      (`garden-rock-1/2/3.svg`, generated by `tools/make_garden_svgs.py`)
      mixed along the walls.
- [x] Verified: wall math prototyped first (tier gaps come out exactly
      21.24/23.4/25.56, closed gaps 2.9 outer and -5.3 inner, walls end
      exactly at both shores). In game, randomized drives (all levels,
      both corners, both walls, up to 70° off straight, random offsets)
      gave zero crossings through a gap too narrow for the hull; levels
      0-1 used all tiers, level 2 tiers 2-3, level 3 tier 3 only, levels
      4-5 never got in. 62 boulders, all three textures from files;
      90px minimum clearance to driftwood lanes; no normal rocks inside;
      3000 spawn picks never in a garden. Screenshots of both gardens,
      the flowers up close, and the minimap.

## Done (v57)
- [x] Driftwood redrawn on request: the front end no longer looks broken
      off (both ends are clean tree-ring cuts) and the turtle is gone;
      an extra knot and moss patch fill the middle. Verified in game:
      loaded from file, hitbox still 46x16.

## Done (v58)
- [x] Shop icon art (`icon-*.svg`, generated by `tools/make_icon_svgs.py`):
      life ring (Repair), propeller (Boat Speed), rod casting far (Hook
      Range), hook with a lightning bolt (Hook Speed), plank shield
      (Hull). Range icon's line thickened after a preview at real size.
- [x] Progress bar in each shop button (requested): segmented, one
      segment per level, gold when bought; Repair's bar shows current
      health instead. Redrawn only when its state changes
      (`drawUpgradeProgress()`).
- [x] Boat Speed and Hook Speed now cap at 6 purchases each
      (`UPGRADE_SPEED_MAX_PURCHASES`, `UPGRADE_HOOK_SPEED_MAX_PURCHASES`):
      they had no cap, so a progress bar had no max to fill to. Max 190
      and 600 px/s.
- [x] Verified: all five icons loaded from files; buying past the caps
      stopped at 6 with "Max" (190 / 600 px/s); bars showed 2/6, 6/6,
      4/6, 1/5 and Repair at 60%/30% health correctly at 667x375.
- With every texture on the list now real art, remaining visual polish
  is the HUD itself (panels, buttons, health bars), which is still drawn
  in code.

## Done (v59)
- [x] Rock foam ring removed (requested): the dotted ring is gone and the
      boulder is scaled 1.1x to fill its radius-20 hitbox instead.
- [x] Rock clusters (requested): each former single rock is now a ring
      of 3-6 rocks (`ROCK_LAYOUT`, seeded per cluster: count, ring angle,
      size 0.85-1.1x with the hitbox scaled to match, jitter, rotation).
      49 rocks in 11 clusters. One cluster center moved from x 0.40 to
      0.37 because its ring would have reached the x=0.42 log lane.
      Spawn avoidance now checks every rock.
- [x] Driftwood enlarged 46x16 -> 72x25 (requested; texture and hitbox).
- [x] Verified in game: 49 rock bodies with hitboxes matching their
      drawn size (radius 17-21), no overlaps, min 56px from any log
      lane, none in a garden or near the shore, 3000 spawns never
      touching a rock; pushing into a rock cost 10 health over 1.6s and
      stopped at its edge; log body and sprite both 72x25.

## Done (v60)
- [x] Live leaderboard (requested): "Top Fishers" panel under the fish
      counter with the top 3 connected players by fish (medals,
      nicknames, counts), your row highlighted, and your own rank on an
      extra line when you're outside the top 3. Uses the already-synced
      `fishCount`/`nickname` from `/players`, so no rules change.
      `createLeaderboard()` / `updateLeaderboard()`, refreshed every
      `LEADERBOARD_REFRESH_MS` (500).
- [x] Verified at 667x375 with fake remote players: alone -> #1; five
      players -> top 3 plus "#4 Karol (you)"; climbing to 27 fish moved
      you to #2; a remote player's synced jump to 40 put them at #1; long
      nickname cut to "SuperLong…", missing nickname shown as "Player".
- [ ] Possible follow-up: an all-time / daily leaderboard (needs a new
      database path + rules, and a decision on what counts, e.g. best
      single-game fish).

## Done (v61)
- [x] Bots (requested: "the lobby is always empty"). Local-only
      computer boats fill the lake to 6 boats and make room for real
      players. Random names (light blue), random hull 0-3 with matching
      gear; they fish (with cast cooldowns and misses), steer around
      rocks, avoid gardens; half are aggressive and hook the player;
      the player can hook them back and sink them (respawn after 5s).
      Their catches only hide fish locally for 30s. See ARCHITECTURE.md
      "Bots (local only)".
- [x] Verified in game: 5 bots spawned with 0 real players online; first
      run showed bots far too fast (~1.3 fish/sec each, 52 fish hidden at
      once), fixed with a 2.5-5s cast cooldown and 70% catch chance ->
      4-11 fish worth per bot in 30s, 22 hidden; in 30s no bot entered a
      garden or left the water; a bot forced through a rock cluster
      steered around it (closest 24px to a rock edge) and reached the far
      side; an aggressive bot hooked the parked player 3 times in 32s (30
      damage); one hit stole 2 fish from a bot; a level-3 bot sank after
      18 hits and respawned 5s later at full health; adding a fake real
      player dropped bots 5 -> 4 and removing it restored 5; a clean run
      had no console warnings or errors.
- [ ] Possible follow-ups: a difficulty setting; shared bots that every player sees (would
      need a host client and database/rules changes).

## Done (v64)
- [x] Background music by Luster (requested): `assets/audio/luster-theme.wav`
      loops from the Play press on, at 40% volume (later lowered to 25%, then 10%, on request), carried across
      restarts; loaded in the background so it doesn't delay the start.
      Speaker button left of the shop + M key to mute (remembered).
      "♪ Music by Luster" credit on the title screen; M added to the
      hint bar and the Controls panel.
- [x] Verified: after clicking Play the track loaded (33.98s, looping,
      volume 0.4, audio context running); clicking the speaker muted it
      without casting and saved the choice; a restart kept exactly one
      copy playing, still muted; M unmuted it.
- [ ] Possible follow-up: the WAV is 6.5 MB; an MP3/OGG copy (~0.5-1 MB)
      would load faster on phone data, but needs an encoder (e.g.
      ffmpeg) that isn't installed here.

## Done (v63)
- [x] Fart bombs (requested): once Hull is maxed, its shop button becomes
      Fart Bomb (30 fish, up to 3 out at once, bar = bombs left). A bomb
      sits behind the boat disguised as a still catfish (owner sees it
      green, can't hook it); whoever hooks one reels in a bloated
      stink-fish, then gets a green gas cloud, a 2s stun ("Pee-yew!") and
      loses half their max health. Shared under /bombs (new rules), gone
      after 2 minutes or when the owner leaves; others see the cloud via
      a synced `gassed` flag. Bots at max hull drop local bombs and fall
      for bombs. New art: `fart-bomb.svg`, `icon-fartbomb.svg`; the gas
      puff is drawn in code.
- [x] Verified locally: the Hull button turns into Fart Bomb at level 5;
      hooking a bomb swapped it to the stink-fish with a gas trail, and
      delivery took 225 -> 112.5 health with a 2s green stun, the
      callout and the cloud (screenshot). A maxed bot bought 3 bombs and
      stopped at the cap; three bots fell for bombs, each losing half its
      max health with `gassed` set. After the new rules were published,
      a two-tab test: the owner's bomb was stored in /bombs (shown
      green to the owner, skipped by their hook); the second player saw
      a normal catfish shadow, hooked it, dropped 100 -> 50, the bomb
      left the database (owner's slot came back), and the owner saw the
      gas cloud at the other boat from the synced `gassed` flag.

## Done (v62)
- [x] Bots buy upgrades (requested), with the player's prices, increments
      and caps: repair first under half health, otherwise save for an
      upgrade chosen by personality (angler / speedster / tank /
      balanced) and buy it when affordable, at most once per 1.5s, with a
      light blue "<upgrade> ↑" popup. Upgrades apply to the bot's speed,
      hook range and hook speed; hull purchases change its boat and gear
      (up to the harpoon warship). Respawned bots start over.
- [x] Verified: a bot given 1000 fish bought 21 upgrades paying exactly
      the player's prices (hull from its starting level, others 5..15)
      and stopped at the caps (speed 80 after hull 5's slowdown, range
      275, hook speed 600); a bot at 40% health with 4 fish repaired to
      full for 3. The browser pane was hidden (throttled to ~1 fps), so
      a natural run was simulated by stepping the game loop: over ~2 game
      minutes 15 purchases matched personalities (speedster -> speed,
      angler -> hook speed). Popups first stacked and covered the name
      label for a rich bot buying every frame, so purchases are now
      rate-limited (measured 1.5s apart) and the popup starts above the
      name.

## Next up (pick based on what you want most)
- [ ] Real-phone check specifically for this session's world/camera/
      minimap change: touch controls still feel right now that the
      camera scrolls under a fixed HUD, and the new tiled-water +
      live-border background doesn't cost noticeable memory/FPS on a
      lower-end phone (this session verified the logic thoroughly via
      direct state inspection, but couldn't watch it run smoothly over
      time — see this version's notes for why)
- [ ] Optical camera zoom was deliberately left out this round (world
      got bigger instead) — revisit if the game still doesn't feel
      "zoomed in" enough once you've tried it
- [ ] Get real-phone confirmation that v18's scale fix, v19's restart
      button, v20's cross-device sync + visible hooks, v21's Controls
      panel, v22's bigger touch targets + unstuck Controls button, and
      v23's bigger/simplified upgrade buttons all work in practice
      (this session could only simulate window dimensions and
      differing lake sizes, not genuine touch)
- [ ] Playtest v16 (spacebar) and v17 (mobile controls) on a real
      touch device — neither has had a genuine touch-input playtest yet
- [ ] More upgrades beyond the current four
- [ ] Replace procedural graphics with real art, one texture at a time
      (see TEXTURES.md; set `file` in `TEXTURE_SPECS`). Include distinct
      fish silhouettes: catfish and bass read too similar underwater
      (only size differs), reported after v40's phone test. Boats need
      three tiers (hull levels 0-1, 2-3, 4-5).
- [ ] Add a subtle bobbing/rocking animation to the canoe while idle
- [ ] Add paddle-splash particle effect when moving
- [ ] Add ambient sound (water, birds) and a paddle sound, plus a
      "thud" sound/flash when hitting the rock
- [ ] Make the lake shape irregular/natural instead of a rectangle
- [ ] Add more hazards/obstacles (more rocks, lily pads, other boats) —
      now easier to make accurate since hitboxes can be rotated rectangles
- [ ] Decide what happens at 0% health beyond restart (score? best time?)
- [ ] Tune Matter movement feel (currently direct velocity control, same
      snappy feel as the old Arcade setup — could add momentum/drift)
- [ ] Add a numeric health readout to the HUD
- [ ] Split single-file HTML into `/src` modules once complexity grows

## Notes / decisions log
- Chose Arcade Physics `collideWorldBounds` + inset world bounds over
  manual position-clamping — simpler and Phaser-native.
- Kept movement as direct velocity (not acceleration + drag) for MVP
  simplicity and predictability. Could revisit for a more "boat-like"
  momentum feel later.
