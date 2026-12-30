# Star Soldier (U)

Star Soldier (USA).nes

- MD5: a303f51e5e7d5880bcb099cb18c517d5
- SHA1: 873078cdeec8f2c18933f91263f7fa1edfd1856c
- SHA256: 2086726f7a7aa00d6795862652b4f65a1a064b328e6f081070ef93456201d6e6

## Secrets

### Start with the strongest weapon

Every stage and every life begins with the strongest weapon and a shield that takes 5 hits. You need two controllers.

1. On the title screen press **Select exactly 10 times**.
2. Hold **Up, Down, Left, Right, A and B** all at once, shared between the two controllers. For example **Up + Left** on controller 1 and **Down + Right + A + B** on controller 2. Do not hold Select.
3. Press **Start** on controller 1. The title screen comes back instead of the game. That means it worked.
4. Press **Start** normally to play.

It stays on after a game over, until Reset. Doing the code again switches it off.

Confirmed: tried in the emulator.

### A second weapon in stage 6

You get a 40000 bonus and a long thin beam.

1. In the second half of stage 6 (the brown part), look for two square blocks side by side, each with a statue in the middle.
2. The target is the **brick at the upper right corner of the right statue**, just outside it. It looks like every other brick.
3. Hold **Select** and keep shooting this brick, until BONUS 40000 appears (16 hits).
4. From now on **Select** switches between the two weapons.

You keep it until a new game starts, even when you lose a life. If you used the first secret, you already have the second weapon.

Confirmed: tried in the emulator. (The stage, the shield and the lives were set there by hand.)

Other stages also have hidden targets, but they give only points. They are listed in the technical details and were not tried.

### Harder second round

1. Finish stage 16.
2. At the ending press **A**, **B**, **Select** or **Start**. You are back at the title.
3. The next game is harder from the start and looks different. This stays even after Reset, until you switch off.

Confirmed: tried in the emulator. (The end of stage 16 was forced by hand, so the real last boss was not beaten.)

### Leftover

A code for the second round and one more target need the microphone of the Japanese Famicom. They do not work on the NES.

## Technical details

Mapper 3, PRG 2 x 16K (bank 0 $8000, bank 1 $C000), CHR 4 x 8K.

Status: **from code; secret 1 and the Select target of secret 2 were run in MesenCE.**

Pad routine $A063 (in NMI). `$15` holds one combined byte: pad 1, pad 2 and both expansion ports ORed together.
Pad 2's Select and Start are masked out ($A086 `AND #$CF`).
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret 1: start powered up (needs both controllers)

**What it does: every stage and every life begins with the strongest weapon and a shield that takes 5 hits.**

**On the title screen:**

1. **Press Select exactly 10 times.**
2. **Hold Up, Down, Left, Right, A and B, all at once, across the two controllers.**
   For example Up+Left on pad 1 and Down+Right on pad 2, with A and B on either pad.
3. **Press Start on pad 1.** Do not hold Select at this point.

The title screen restarts instead of the game. That means it worked. Press Start normally to play.

- $B3C1 counts Select presses in `$74`, with `$7D` as debounce. The count is cleared each time the title is set up.
- $B38E: on Start, `$74` = `$0A` and `$15` = `$DF` (everything but Select) and `$7C` = 0 (microphone quiet) toggles `$73`.
- $81EA: with `$73` set, every stage and every life begins with weapon level `$3C` = 3 (the maximum),
  shield count `$3D` = 5, and `$7A` = 1 (see secret 2).
- Doing the code again turns it off. It lasts through game over, and Reset clears it.

Seen in MesenCE: the title screen comes back, and the next game begins with weapon level 3, shield 5 and `$7A` = 1.

### Secret 2: hidden ground targets that need Select held

**Stage 6 hides a target that only counts hits while Select is held. After 16 such hits you get a 40000 bonus and a second weapon, a long thin beam.
Select then switches between the two weapons.**

**Where:** in the second half of stage 6 (the brown part), two square blocks with a statue in the middle stand side by side, one left and one right.
The target is the **brick at the upper right corner of the right-hand statue**, just outside it. It looks like every other brick. Hold Select and keep shooting it.

- Shot-versus-ground code $98EE dispatches on the map tile. The first hit on tiles 0-3 turns the tile into `$F0` ($9A5A).
  Nothing is drawn, so the change is invisible.
- Later hits run $9BB4, which chooses a condition from the tile's column (16-pixel columns), modulo 4:

| Column mod 4 | A hit counts only if | Reward after 16 hits |
|---|---|---|
| 0 | score digit `$C4` is even | score and sound only |
| 1 | the microphone changed in the last 60 frames | `$76` = 1: faster autofire. **Not possible on NES pads.** |
| 2 | score digit `$C4` is odd | score and sound only |
| 3 | **Select is held** | `$7A` = 1: second weapon |

- $9385: with `$7A` set, Select toggles `$42`. With `$42` set, A or B fires the other weapon ($98CA): one shot at a time, a vertical beam that gets longer as it travels.
- `$7A` and `$76` are cleared only when a new game starts ($8198, $81AC), so they survive losing a life.
- The hidden targets are not special graphics. $A86A puts them into the map from a list for each stage (pointers at $D5A4) after the row has its normal
  picture, so nothing on the screen shows them. The lists only ever place tile 0; 1-3 are not used.

All hidden targets of this kind. Columns are 16 pixels wide, counted from 0 at the left edge of the map (the map is 20 columns wide, so it scrolls sideways a little).
The row is the value of `$23`: up to $7F is the first half of the stage, from $80 the second half.

| Stage | Row, column | Counts when |
|---|---|---|
| 2 | $46, 18 | digit odd |
| 3 | $13, 17 | **microphone (not possible on NES pads)** |
| 3 | $39, 8 | digit even |
| 4 | $64, 6 | digit odd |
| 5 | $72, 8 | digit even |
| **6** | **$9D, 15** | **Select held** |
| 7 | $85, 2 | digit odd |
| 8 | $51, 16 and $91, 16 | digit even |
| 10 | $26, 6 | digit odd |
| 10 | $7C, 16 | digit even |
| 11 | $5C, 18 | digit odd |
| 13 | $3F, 16 | digit even |
| 14 | $63, 2 | digit odd |
| 14 | $7E, 16 | digit even |
| 16 | $91, 2 | digit odd |

Seen in MesenCE: in stage 6, shooting that brick with Select held gives BONUS 40000 and `$7A` = 1. Select then switches, and A fires the beam. With the same
shots but without Select, nothing happens. I set the stage number, the shield and the lives by hand, and a script kept the ship under the target.
The other targets were not shot at.

### Harder second round, kept through Reset

Finish stage 16 and press A, B, Select or Start at the ending ($83E6). This sets `$C9` = 2 and returns to the title.

- `$C9` also picks the graphics bank ($9F82), so the game looks different.
- With it set, enemy behaviour that normally waits for stage 13 and weapon level 3 is active from the start ($9565, $95D6).
- `$C9` is kept through Reset along with the high score. Only power-off clears it (or secret 3).

### Not reachable on the NES: microphone code

On the title: Select 4 times, then hold A, B, Select (the fifth press), Left, Right and press Start (`$15` = `$F3`) **while making noise into the microphone**.
This toggles the same `$C9` = 2 round ($B3AB).

`$7C` must be nonzero. It is set only when bit 2 of $4016 changes ($A0BA). That bit is the Famicom pad 2 microphone, which NES pads do not have.

### Reset

$800A clears RAM except `$C9` and up and `$07F6` and up. $8064 checks `$D3-$DA` for the text `NONTAMA.`.
If it matches, `$C9` and the high score `$CA-$D1` are kept. There is no Reset counter.

### Button consumers

| Address | Use |
|---|---|
| $B35F-$B3C1 | title: Start, Select count, both codes |
| $83E6 | leave the ending |
| $849E, $84C0 | leave game over |
| $8605 | Select or Start ends the demo |
| $870D | movement |
| $9389 | Select toggles the weapon, if `$7A` is set |
| $93D0, $98CE | fire |
| $9BC0, $9BC8 | hidden targets: Select, microphone |
| $AF85 | pause |

Seen in MesenCE (26 December 2026): the program was changed in the memory of the emulator so that stage 16 (`$36` = $10) ended at once. OPERATION COMPLETE, CONGRATULATIONS came. A brought back the title and `$C9` = 2. The changes were taken back. In the next game the first group of enemies was a different kind than in a normal game, and `$C9` was still 2 after Reset with the same enemies. That the game is harder was not measured.
