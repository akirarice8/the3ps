# The 3P's Magical Adventure

The game's name lives in the constant `GAME_TITLE` near the top of `index.html`. It is used for the title screen and the page `<title>`.

## Concept
A Mario-style 2D side-scrolling platformer built in HTML5 Canvas and JavaScript. Penelope the Magic Elf and Parker the Magical Fairy set out to rescue their sister Piper the Pixie Fairy, who has been captured and imprisoned by Mallilycent the Evil Witch.

## Villain
**Mallilycent the Evil Witch**, named after the girls' cousin Milly. She is an original sorceress, not based on any existing film or book character.
- **Look:** a tall sorceress in a long, flowing midnight-blue and crimson robe with a high pointed collar. She has pale skin, long jet-black hair, glowing orange eyes, a sharp narrow smile, and a crown of curved red thorny briars with a glowing crimson gem. She carries a tall dark staff topped with a floating crimson orb, and has a billowing cloak, a subtle red glow, and floating embers.
- **Pet:** a crow that sits disguised as a stone statue on the castle gate.
- **In code:**
  - Her name always comes from the constant `VILLAIN_NAME` (near `CFG` in `index.html`). Never hard-code the name.
  - She is drawn by `drawVillain(x, y, size, time, opts)` (VILLAIN SPRITE section), which the cutscene and the boss fight share. The `opts` are `headTurn`, `smile`, `rage`, `flash`, `orbFlash` and `charge`.

## Worlds
1. **Floating Sky Islands**: bright sky islands with clouds, flowers, and mushrooms. The opening world.
2. **Mallilycent's Dark Castle**: dark dungeons, secret passages, and haunted corridors. The final world, where Piper is held.
   - It is a placeholder layout for now: a dark stone floor, stone platforms and a castle backdrop.
   - Enemies are placed in `buildCastleEnemies()`: 3 robots, 2 web spiders, 3 ghosts, 1 haunted tree, and 5 bats hanging under the stone platforms. The start and the exit door are kept clear.
   - The width is `CFG.LEVEL2_WIDTH = 4000`.
   - At the end (x ≈ 3830) is a large iron-bound throne-room door (`CastleExit`) with purple light leaking through the cracks and a skull-and-crow emblem. Touching it plays a creak, fades to black and starts the boss fight.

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

## Story
The three sisters, Penelope, Parker and Piper, are having a picnic on a sunny hill under a rainbow. The sky darkens and Mallilycent swoops in with her crow. She touches Piper with a golden rod, which turns into a golden birdcage around her, and gloats: "Finally! I've stolen the magic of Piper the Fairy! Her power is all mine!" Then she carries the cage away to her dark castle on the mountain. Penelope and Parker cry "My heavens! We must save Piper!" and "Let's go!!" and run off. A magical letter sealed with a crown arrives:

> Penelope and Parker -
> You must go rescue Piper the Fairy from Mallilycent the Witch! Restore her magic powers and rid the enchanted forests of the witch's evil minions! Please save our kingdom!
> - from the King

## Game Flow
Title → intro → character select → Level 1 → portal → pet select → Level 2 (cutscene, castle, boss fight, ending) → Level 3 placeholder → back to the title.

1. **Title screen** (`'title'`, the default state; TITLE SCREEN section).
   - The `GAME_TITLE` text has a golden gradient, a dark outline, a glow and twinkling sparkles.
   - The background is a sky-to-pink scene with a rainbow, drifting clouds and floating islands.
   - The three sisters stand on a grassy floating island and idle with breathing and hops: Penelope on the left, Piper floating and bobbing in the middle, Parker on the right.
   - **Start Game** (tap, click, Enter or Space) plays a chime and starts the intro. The button has a gradient, a gold border, a pulsing glow and a press-down effect.
   - The tagline reads "A game developed by Penelope, Parker, and Piper", and the mute button sits in the top-left corner.
   - A soft music-box melody loops once audio is unlocked by the first tap or key press, and fades out when Start is pressed.
   - `TitleScreen.start()` clears leftover state: the player, pet, projectiles, pop-ups and music.
2. **Intro cutscene** (`'intro'`). The code is in the INTRO CUTSCENE, PICNIC SCENE and LETTER SCENE sections, with a data-driven `INTRO_TIMELINE` and sound cues in `INTRO_SOUNDS`.
   - It always shows Penelope, Parker and Piper, and it does not depend on a chosen hero. No Player exists yet.
   - **During it:** black letterbox bars are shown, the hearts and touch buttons are hidden, and other input is ignored.
   - **Ending:** when it ends (letter tapped, timed out, or skipped with "Skip ▶" or Escape at any time), the game goes to character select.
   - **Scenes:**
     - **picnic** (10 s): the three sisters eat and giggle on a checkered blanket. Both Penelope and Parker always appear, sitting (drawn clipped at the blanket line). Hearts, notes and "ha ha!" pop-ups float up while a music box plays, and the camera slowly pushes in.
     - **swoop** (10.5 s): the storm rolls in and the rainbow fades. Mallilycent and the crow swoop down, the heroes jump up with "!", the golden rod turns into the cage, and she gloats while a sparkle thread drains Piper's magic. Then she flies off toward the castle with Piper waving through the bars.
     - **react** (5 s): the heroes' speech bubbles appear, then they run off to the right and the screen fades to black.
     - **letter:** the envelope's wax seal cracks, the letter unfolds and its text appears word by word (`VILLAIN_NAME` is used in it).
       - "Tap to begin ▶" pulses at the bottom of the letter.
       - A tap or key press ends the scene (a tap during the reveal shows all the text at once). Otherwise it ends by itself 10 s after the text is fully shown.
       - The letter then dissolves into golden sparkles over the character select screen.
3. **Character select** (`'select'`): choosing Penelope or Parker creates the player and starts Level 1. A game over inside a level restarts only that level.
4. **World 1: Sky Islands** (`'playing'`, `currentWorld = 1`): reach the glowing portal standing on the ground floor at the end of the level (x ≈ 4450). There are no enemies within 300px of it.
5. **Portal transition** (`'portal'`, ~3 s):
   - Input, enemies and damage stop, and the HUD and touch buttons hide.
   - A purple and blue whirl grows from the portal, the hero spirals in and shrinks away, then the screen fades to black.
6. **Blackout** (`'blackout'`): 2 seconds of black.
7. **Pet select** (`'petSelect'`): "Choose Your Companion" with three themed panels (tap or click; keys 1–3 also work). Sets `selectedPet`.
8. **Beam** (`'beam'`, 1.5 s): hero and pet stand in a white-gold light column, flash, rise away as sparkles, then the screen fades to white.
9. **World 2 story cutscene** (`'cutscene2'`, 30 s):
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
10. **World 2: Dark Castle** (`'playing'`, `currentWorld = 2`):
   - The hearts and touch buttons fade in over 0.6 s.
   - Game over restarts at the start of World 2.
   - The throne-room door at the end starts the boss fight.
11. **Boss fight** (`'bossfight'`): see Boss Fight below.
12. **Victory** (`'victory'`, 12 s): see Ending below.
13. **Level 3 placeholder** (`'level3'`): "Level 3 - Coming Soon!" with the hero, pet and Piper. "Play Again" (tap, click, Enter or Space) returns to the title screen.

`loadWorld(n)` swaps the platforms, sets `worldW`, and resets enemies and projectiles for a world.

### Testing shortcuts
- `?title=1`: start at the title screen (the default anyway).
- `?intro=1`: play the intro directly, skipping the title. It ends at character select as normal. Sound starts after the first tap or key press.
- All the other shortcuts below skip the title, intro and character select.
- `?portal=1`: start as Penelope on the ground next to the portal.
- `?pet=1`: jump straight to pet select as Penelope.
- `?cutscene=1`: start directly at the World 2 cutscene as Penelope with the Fire Fox.
- `?testbat=1`: start World 1 as Penelope with two sleeping test bats under the first two sky islands.
- `?boss=1`: start directly in the boss fight as Penelope with the Fire Fox.
- `?ending=1`: play the victory sequence directly as Penelope with the Fire Fox.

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

## Boss Fight (`'bossfight'`)
The code is in the BOSS CHAMBER, MALLILYCENT, CROW BOSS and BOSS HUD sections.
- **Arena:** one 900×506 screen with a fixed camera.
  - A throne room with stained glass, torches, banners and mist (a pre-rendered backdrop).
  - A full-width stone floor at y = 440 and three floating stone ledges.
  - The player starts at the far left with 5 hearts and keeps all normal controls and the pet.
- **Piper:** hangs in her golden cage from a chain at the back right. She can't be hit and reacts to the fight: she cringes when the player is hurt and gasps hopefully when a boss is hurt.
- **Health bars:** two bars at the top centre, each with a portrait. Mallilycent's is purple-red and the Crow's is grey and yellow. They drain smoothly and flash white when hit. The hearts stay at the top right.
- **Intro** (`CFG.BOSS_INTRO_FRAMES`, 3 s, input locked):
  - Mallilycent drops in with a burst of embers and an evil laugh.
  - The crow swoops in.
  - "FIGHT!" pops up.
- **Mallilycent** (`CFG.MALLI_HP` = 20):
  - **Movement:** she floats and bobs about 1.4× the hero's size, gliding left and right in the right two-thirds of the arena and pausing at random points.
  - **Attack:** every `CFG.MALLI_FIRE_FRAMES` (1.8 s) her staff orb flashes for 0.3 s, then she fires a swirling purple and blue fairy-magic orb aimed at the player, diagonals included.
  - **Enraged** (below 10 HP): she fires every `CFG.MALLI_ENRAGED_FIRE_FRAMES` (1.2 s), every third volley is a 3-shot spread, and her glow turns brighter red.
  - **Stolen magic:** a faint sparkle thread links Piper's cage to her staff while she lives.
  - **Damage:** touching her or being hit by a shot costs 1 heart.
  - **Taking hits:** she flashes white and recoils. She takes 1 damage per hit and is immune to the freeze and poison effects.
- **The Crow** (`CFG.CROW_HP` = 10):
  - **Look:** the awakened black, yellow-beaked crow at about 1.2× the hero's size, with glowing eyes.
  - **Pattern:** circle above → "CAW!" warning (pop-up and sound) → dive at the player at `CFG.CROW_DIVE_SPEED` → pull up → pause → repeat.
  - **Damage:** touching it costs 1 heart. It doesn't shoot.
  - **Taking hits:** it loses feathers. Ice (arrows or Ice Dog shards) freezes it icy blue for 1 s, and a frozen crow is harmless.
  - **Defeat:** at 0 HP it bursts into black feathers, tumbles out of the sky and fades, and Mallilycent shouts "NO!".
- **Rules:**
  - Both bosses can be fought in any order, and player and pet shots disappear in a small burst when they hit.
  - On game over the overlay says "Tap to try again", and only the boss fight restarts (`BossFight.restart()`) with full hearts and full-health bosses.

## Ending (`'victory'`, VICTORY SEQUENCE section)
There is no prison key. Piper uses her returned magic to break out of the cage herself. Input is locked and the hearts and touch buttons are hidden. Mallilycent can be defeated before or after the crow. If the crow is still alive when she falls, it bursts into feathers too.
1. **Charge:** Mallilycent freezes, shakes and glows brighter and brighter white-gold.
2. **Explosion:** she explodes into light rays, a white flash, a shockwave ring and hundreds of purple, blue, pink and gold sparkles.
3. **Magic returns:** glowing orbs stream back into Piper. She glows and floats up inside the cage with her arms out.
4. **Escape:** the cage shatters, golden bars fly everywhere, and Piper hovers free.
5. **Thanks:** Piper flies to the hero, circles them once with a sparkle trail, does a happy spin and says "Thank you! You did it!".
6. **Exit:** a golden exit door appears. The hero walks out with Piper and the pet, and the screen fades to white and goes to the Level 3 placeholder.
- After the rescue `hasPiper = true`. Piper becomes a companion in later levels.

## Technical Rules
- Single-page HTML5 Canvas and JavaScript (`index.html` only — no build step, no frameworks).
- Must work on iPad with on-screen touch controls (D-pad left/right, JUMP, SHOOT, SWAP buttons).
  - Avoid creating gradients every frame. Use the cached glow sprites (`drawGlow`) and the pre-rendered backdrops instead.
- Keyboard controls: **Up Arrow** = jump, **Spacebar** = shoot, **Tab** = swap character, **M** = mute.
- Sound effects are synthesized in code with the Web Audio API (`Sound` module, SOUND EFFECTS section). There are no audio files.
  - Play one with `Sound.play('name')`.
  - Audio unlocks on the first tap or key press, as iPad requires.
  - A speaker button at the top left mutes and unmutes, and the setting is remembered.
  - Long background sounds (music box, wind) are played through `onBus()` so `Sound.stopMusic()` can cut them off when a cutscene is skipped.
  - Intro sounds are timed in `INTRO_SOUNDS`, Level 2 cutscene sounds in `CUTSCENE_SOUNDS`, and victory sounds in the cue list inside `Victory.start()`.
  - **Every new feature needs sound effects.** Add them to the `SFX` table so they respect the mute button.
- **Full screen and app support** (FULL SCREEN section near the top of the script):
  - **Fullscreen button:** a round HTML `#fsBtn` (44×44 CSS px).
    - It is placed by `resizeCanvas()` in the letterbox margin beside or above the game. If there's no margin, it goes just below the canvas mute button at the left edge, clear of the hearts, boss bars, Skip button and touch controls.
    - It calls `requestFullscreen` (with a `webkitRequestFullscreen` fallback) from the click itself. The F key also toggles full screen.
    - The icon follows `fullscreenchange` and `webkitfullscreenchange`, so it updates when the player exits with Escape or the system gesture.
    - It is hidden when the game runs as an installed app (`navigator.standalone` or `display-mode: standalone/fullscreen`).
  - **iPhone:** Safari has no Fullscreen API there, so the button opens the "Play full screen!" card, which explains Share → Add to Home Screen.
  - **Manifest and icons:** `manifest.json` (fullscreen display, landscape, `#0c1445`) and the icons `apple-touch-icon.png` (180) and `icon-512.png` (512) all sit in the project root next to `index.html`. Regenerate the icons with `python tools/make_icons.py` (needs Pillow).
  - **Layout:** the canvas fits inside the `env(safe-area-inset-*)` padding of `#wrapper`, so the game and its touch buttons stay clear of the notch, rounded corners and home bar. `resizeCanvas()` reruns on resize, `orientationchange`, `visualViewport` resize and full-screen changes. The page uses `100dvh` and `overscroll-behavior: none`, with no page scrolling or text selection.
  - **Rotate hint:** on a phone or tablet held in portrait, the hint covers the screen and `gamePaused` freezes the game loop until the device is landscape again. It never appears on desktop.
- Deployed on Netlify at **https://the3ps.netlify.app/** (auto-deploys from the `main` branch on push).
- **Always `git add`, commit with a clear message, and `git push origin main` at the end of every task.**
