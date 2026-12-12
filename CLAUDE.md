# The 3 P's Heroic Adventure

## Concept
A Mario-style 2D side-scrolling platformer built in HTML5 Canvas and JavaScript. Penelope the Magic Elf and Parker the Magical Fairy set out to rescue their sister Piper the Pixie Fairy, who has been captured and imprisoned by Maleficent the Evil Witch.

## Worlds
1. **Floating Sky Islands** — bright sky islands with clouds, flowers, and mushrooms. The opening world.
2. **Maleficent's Dark Castle** — dark dungeons, secret passages, and haunted corridors. The final world where Piper is held.

## Heroes

### Penelope (Magic Elf Archer)
- **Weapon:** Arrows that never miss and freeze enemies on contact (ice/freeze arrows).

### Parker (Magical Fairy Spellcaster)
- **Weapon:** Magic wand that shoots poison vines with thorns.

## Pet Companions
Any hero can choose any pet. The pet is chosen at the end of World 1 and then floats behind the hero (about 40px behind, 30px above, trailing smoothly and facing the same way). For now the pet is visual only. Shooting and taking damage come later.

| Pet | Look | Ability |
|-----|------|---------|
| **Fire Fox** | Orange chibi fox, cream belly, dark-tipped pointy ears, fluffy tail ending in a flickering flame, floating flame wisps | Shoots fireballs |
| **Ice Dog** | Fluffy light-blue and white puppy, floppy ears, snowflake mark on forehead, icicle-tipped tail, drifting snowflakes | Shoots ice shards |
| **Lightning Cat** | Yellow kitten, white paws, big ears, whiskers, lightning-bolt tail with crackling sparks | Shoots lightning bolts |

Each pet is a reusable draw function: `drawFireFox / drawIceDog / drawLightningCat(x, y, size, time, facingRight)`.

## Game Flow
1. **Character select** (`'select'`): choose Penelope or Parker.
2. **World 1: Sky Islands** (`'playing'`): reach the glowing portal standing on the ground floor at the end of the level (x ≈ 4450). No enemies within 300px of it.
3. **Portal transition** (`'portal'`, ~3 s): input, enemies and damage stop and the HUD and touch buttons hide. A purple and blue whirl grows from the portal, the hero spirals in and shrinks away, then the screen fades to black.
4. **Blackout** (`'blackout'`): 2 seconds of black.
5. **Pet select** (`'petSelect'`): "Choose Your Companion" with three themed panels (tap or click; keys 1–3 also work). Sets `selectedPet`.
6. **Beam** (`'beam'`, 1.5 s): hero and pet stand in a white-gold light column, flash, rise away as sparkles, then the screen fades to white.
7. **Level 2 placeholder** (`'level2'`): "The Dark Castle - Coming Soon!" with the hero and pet. "Play World 1 Again" goes back to character select, and the chosen pet then follows the hero through World 1.

### Testing shortcuts
- `?portal=1`: start as Penelope on the ground next to the portal.
- `?pet=1`: jump straight to pet select as Penelope.

## Enemies

| Enemy | Attack |
|-------|--------|
| **Web Spiders** | Shoot webs that trap and immobilize players. |
| **Ghosts** | Shoot goop that lands on the ground and makes it sticky, slowing movement. |
| **Haunted Trees** | Throw poison apples at players. |
| **Poison Butterflies** | Drop poison dust below their flight path as they move across the screen. |
| **Robots** | Throw sharp wrenches at players. |

## Ending
Defeat Maleficent — she drops the special prison key. Use the key to unlock Piper's prison. Piper the Pixie Fairy is free!

## Technical Rules
- Single-page HTML5 Canvas and JavaScript (`index.html` only — no build step, no frameworks).
- Must work on iPad with on-screen touch controls (D-pad left/right, JUMP, SHOOT, SWAP buttons).
- Keyboard controls: **Up Arrow** = jump, **Spacebar** = shoot, **Tab** = swap character.
- Deployed on Netlify at **https://the3ps.netlify.app/** (auto-deploys from the `main` branch on push).
- **Always `git add`, commit with a clear message, and `git push origin main` at the end of every task.**
