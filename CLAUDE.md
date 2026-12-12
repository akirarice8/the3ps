# The 3 P's Heroic Adventure

## Concept
A Mario-style 2D side-scrolling platformer built in HTML5 Canvas and JavaScript. Penelope the Magic Elf and Parker the Magical Fairy set out to rescue their sister Piper the Pixie Fairy, who has been captured and imprisoned by Mallilycent the Evil Witch.

## Villain
**Mallilycent the Evil Witch**, named after the girls' cousin Milly. She is an original sorceress, not based on any existing film or book character.
- **Look:** a tall sorceress in a long, flowing midnight-blue and crimson robe with a high pointed collar. She has pale skin, long jet-black hair, glowing orange eyes, a sharp narrow smile, and a crown of curved red thorny briars with a glowing crimson gem. She carries a tall dark staff topped with a floating crimson orb, and has a billowing cloak, a subtle red glow, and floating embers.
- **Pet:** a crow that sits disguised as a stone statue on the castle gate.
- **In code:**
  - Her name always comes from the constant `VILLAIN_NAME` (near `CFG` in `index.html`). Never hard-code the name.
  - She is drawn by `drawVillain(x, y, size, time, opts)` (VILLAIN SPRITE section), which can be reused for the boss fight.

## Worlds
1. **Floating Sky Islands**: bright sky islands with clouds, flowers, and mushrooms. The opening world.
2. **Mallilycent's Dark Castle**: dark dungeons, secret passages, and haunted corridors. The final world, where Piper is held.
   - It is a placeholder layout for now: a dark stone floor, stone platforms and a castle backdrop.
   - Enemies are placed in `buildCastleEnemies()`: 3 robots, 2 web spiders, 3 ghosts, 1 haunted tree, and 5 bats hanging under the stone platforms. The start and the exit door are kept clear.
   - The width is `CFG.LEVEL2_WIDTH = 4000`.
   - A door at the end (x ≈ 3860) says "More castle coming soon!" and returns to character select.

## Heroes

### Penelope (Magic Elf Archer)
- **Weapon:** Arrows that never miss and freeze enemies on contact (ice/freeze arrows).

### Parker (Magical Fairy Spellcaster)
- **Weapon:** Magic wand that shoots poison vines with thorns.

## Pet Companions
Any hero can choose any pet. The pet is chosen at the end of World 1 and then floats behind the hero (about 40px behind, 30px above, trailing smoothly and facing the same way).
- **Shooting:** every time the hero shoots, the pet fires its own element in the same direction (`Pet.shoot`, `PET_SHOT`).
  - Pet shots are regular player projectiles: 1 damage, the same as the hero's, and they hit every enemy.
  - Types: Fire Fox `'fire'`, Ice Dog `'shard'`, Lightning Cat `'bolt'`. Ice Dog shards freeze enemies just like Penelope's ice arrows.
- **Taking damage:** pets can't be hurt yet; that comes later.

| Pet | Look | Ability |
|-----|------|---------|
| **Fire Fox** | Orange chibi fox, cream belly, dark-tipped pointy ears, fluffy tail wrapped in flickering flames | Shoots fireballs |
| **Ice Dog** | Fluffy light-blue and white puppy, floppy ears, snowflake mark on forehead, tail ending in a single sharp icicle, drifting snowflakes | Shoots ice shards |
| **Lightning Cat** | Yellow kitten, white paws, big ears, whiskers, lightning-bolt tail with crackling sparks | Shoots lightning bolts |

Each pet is a reusable draw function: `drawFireFox / drawIceDog / drawLightningCat(x, y, size, time, facingRight)`.

## Game Flow
1. **Character select** (`'select'`): choose Penelope or Parker.
2. **World 1: Sky Islands** (`'playing'`, `currentWorld = 1`): reach the glowing portal standing on the ground floor at the end of the level (x ≈ 4450). There are no enemies within 300px of it.
3. **Portal transition** (`'portal'`, ~3 s):
   - Input, enemies and damage stop, and the HUD and touch buttons hide.
   - A purple and blue whirl grows from the portal, the hero spirals in and shrinks away, then the screen fades to black.
4. **Blackout** (`'blackout'`): 2 seconds of black.
5. **Pet select** (`'petSelect'`): "Choose Your Companion" with three themed panels (tap or click; keys 1–3 also work). Sets `selectedPet`.
6. **Beam** (`'beam'`, 1.5 s): hero and pet stand in a white-gold light column, flash, rise away as sparkles, then the screen fades to white.
7. **World 2 story cutscene** (`'cutscene2'`, 30 s):
   - Black letterbox bars are shown; the hearts and touch buttons are hidden.
   - The only input is Skip: the "Skip ▶" button (top right, click or tap) or the Escape key.
   - The scenes are listed in the data-driven `CUTSCENE_TIMELINE` (CUTSCENE section):
     - **gates** (6 s): the hero runs up to the castle gates with the pet. The doors creak open with light spilling out, and the two walk in.
     - **crow** (4.5 s): the camera pushes in on the stone crow on the gate arch. Its eyes flash yellow, the stone flakes away from head to tail to reveal a glossy black crow, and it shakes off dust, cries "CAW!" and takes off.
     - **fly** (7 s): the camera follows the crow and pans across the whole of Level 2.
     - **tower** (8 s): in Mallilycent's throne room, the crow lands on her shoulder.
       - She holds a golden birdcage with Piper inside (`drawPiper`, `drawBirdcage`).
       - Her name appears as a caption.
       - Piper says "Please help save me!"
     - **back** (4.5 s): the camera pans back to the hero and pet at the start of Level 2. The letterbox slides away.
8. **World 2: Dark Castle** (`'playing'`, `currentWorld = 2`):
   - The hearts and touch buttons fade in over 0.6 s.
   - Game over restarts at the start of World 2.
   - The exit door returns to character select, and the chosen pet then follows the hero through World 1.

`loadWorld(n)` swaps the platforms, sets `worldW`, and resets enemies and projectiles for a world.

### Testing shortcuts
- `?portal=1`: start as Penelope on the ground next to the portal.
- `?pet=1`: jump straight to pet select as Penelope.
- `?cutscene=1`: start directly at the World 2 cutscene as Penelope with the Fire Fox.
- `?testbat=1`: start World 1 as Penelope with two sleeping test bats under the first two sky islands.

## Enemies

| Enemy | Attack |
|-------|--------|
| **Web Spiders** | Shoot webs that trap and immobilize players. |
| **Ghosts** | Shoot goop that lands on the ground and makes it sticky, slowing movement. |
| **Haunted Trees** | Throw poison apples at players. |
| **Poison Butterflies** | Drop poison dust below their flight path as they move across the screen. |
| **Robots** | Throw sharp wrenches at players. |
| **Bats** | Hang asleep from a roost, then swoop down at players who pass below. |

### Bat details (`class Bat extends Enemy`)
- **Look:** a chubby, cute-spooky dark purple bat (44×30) with big rounded flapping wings, pointy ears, small white fangs and big glowing yellow eyes.
- **States:** `'sleeping'`, `'swooping'`, `'returning'`, `'fluttering'`.
  - **Sleeping:** hangs upside down from its `roost` {x, y} (a ceiling or a platform's underside), with wings folded, eyes closed, a gentle sway and the occasional "z".
  - **Waking:** when the player is within `CFG.BAT_WAKE_RANGE` (260px) horizontally and below it, its eyes flash open and it shakes.
  - **Swooping and returning:** it dives along a curve through where the player was at the moment it woke, then arcs back up.
  - **Fluttering:** it flaps back to its roost, rests for `CFG.BAT_REST_FRAMES` (2 s), then sleeps. It can't swoop again until it is back at its roost.
- **Damage:** touching it costs a heart only while it is swooping or returning (the `harmless` getter, checked by `checkEnemyContact`).
- **Health:** 2 hp.
  - Ice arrows freeze it: it turns icy blue, drops to the ground stunned, then flutters home.
  - Poison vines work as on other enemies.
  - Future pet attacks should call `takeDamage()` like any enemy.
- **Swoop speed:** `CFG.BAT_SWOOP_SPEED`.
- **Placement:** place bats with `makeBat({ x, y })` using the roost point.
- **Where bats appear:** none in World 1. `?testbat=1` adds two test bats under the first two sky islands.

## Ending
Defeat Mallilycent. She drops the special prison key. Use the key to unlock Piper's prison, and Piper the Pixie Fairy is free!

## Technical Rules
- Single-page HTML5 Canvas and JavaScript (`index.html` only — no build step, no frameworks).
- Must work on iPad with on-screen touch controls (D-pad left/right, JUMP, SHOOT, SWAP buttons).
  - Avoid creating gradients every frame. Use the cached glow sprites (`drawGlow`) and the pre-rendered backdrops instead.
- Keyboard controls: **Up Arrow** = jump, **Spacebar** = shoot, **Tab** = swap character, **M** = mute.
- Sound effects are synthesized in code with the Web Audio API (`Sound` module, SOUND EFFECTS section). There are no audio files.
  - Play one with `Sound.play('name')`.
  - Audio unlocks on the first tap or key press, as iPad requires.
  - A speaker button at the top left mutes and unmutes, and the setting is remembered.
  - Cutscene sounds are timed in `CUTSCENE_SOUNDS`.
- Deployed on Netlify at **https://the3ps.netlify.app/** (auto-deploys from the `main` branch on push).
- **Always `git add`, commit with a clear message, and `git push origin main` at the end of every task.**
