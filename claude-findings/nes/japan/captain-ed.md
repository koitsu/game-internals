# Captain ED (J)

Captain ED (Japan).nes

- MD5: b03841457c926acec2090f1895fb0584
- SHA1: ca8dea229c6be129ad42a2366c5328021fab36ec
- SHA256: 48deed404729b78eb990817be41dcda1c788b301f944e083ac4e887145cb9c64

## Secrets

### All seven items and the last section of the stage

1. Start a stage.
2. Hold **A + B + Up** on controller 1 and press **Select**. The screen with your weapons and items opens.
3. Keep all four buttons held for a moment, then let go.
4. You have all seven items, and you are put in the last of the 24 sections of the stage. If the screen is still open, press **Select** to leave it.

Confirmed: tried in the emulator.

### Cannot be hurt in the last battle

1. In the last battle of the game press **Start** for the pause.
2. Hold **A + B + Select + Up** on controller 1.
3. Let go and press **Start** to go on. You take no more damage.

Confirmed: tried in the emulator.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $C3DE, RESET $FFF3, IRQ $8000.

Status: **from code, not yet run.**

Pad routine: the controllers are read at bank 15 $CC7D. new `$0327`, `$0328`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: start with everything

On the screen that is run by bank 11 $849A (title or password menu; wrong, see below) **hold A+B+Select+Up** together. The game sets
`$3A` = $7F (seven flags on, probably all items) and `$11` = $18, the last of 24 places in the game's order ($84A8). Select then leaves the screen at once because you are holding it.

The same four buttons are looked for once more in bank 4 $828D, where they set `$076A` = 1. Nothing I found reads that value. (Wrong, see below.)

I do not know from code what the seven flags and place $18 are.

### Read again in the code (26 December 2026)

**Which screen:** bank 11 $849A is scene $12, the weapon and item screen, not the title and not the password menu. The scenes are numbered in `$00` (table bank 15 $CF70, run by $CE68). In a stage (scene 4) bank 3 $8E6B sees Select, sets `$1B` = 1, and bank 15 $C222/$C24F opens scene $12. It can also be opened from the boss scene 6 ($D664). An earlier try on the title had no effect because the title does not run this code.

**What the first code gives:** `$3A` has one bit per stage. Bank 6 $AA8E sets bit (`$10` - 1) when you get the item of stage `$10`, and bank 15 $D0E1 wants that item before the stage can be finished. `$11` is the section of the stage, 0 to $18. So the code gives the items of all seven stages and puts you in the last section.

**The second check:** bank 4 $8278-$8298 is the pause of scene $0F, the last battle. `$076A` is read after all: bank 4 $8CD5 leaves out the collision checks that add damage to `$070B` (at most $13).

The buttons are the held ones, `$0327` (accepted only when two readings agree).

To test: (1) stage running (`$00` = 4), A+B+Up held, then Select as well: `$3A` = $7F and `$11` = $18. (2) `$00` = $0F, Start, then A+B+Select+Up held: `$076A` = 1, and `$070B` no longer rises.

Seen in MesenCE (26 December 2026): first stage, A + B + Up held for 5 frames, then Select as well, all four held: `$3A` = $7F, `$11` = $19, a ship in space and the word WARP. When Select was let go at once `$3A` stayed 0, so all four must be held together.

Seen in MesenCE (26 December 2026): the last battle was opened by hand (scene `$00` = $0F at $CE68 when leaving the item screen). Start, then the four buttons: `$076A` = 1; the hits passed through and the energy bar stayed full for 2,100 frames. With Down instead of Up `$076A` stayed 0, `$070B` rose to $13 and the hero fell.
