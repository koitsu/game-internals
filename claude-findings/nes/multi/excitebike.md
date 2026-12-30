# Excitebike (JU)

Excitebike (Japan, USA) (En).nes

- MD5: 96a88c559d638ae2f552a028acb1b3fe
- SHA1: 8e807f8aa465891affc51939687009b36943aade
- SHA256: 4eac85fdf79ffb931103d910d6f9ae3b0db0affd1df833d5e2511055a5698489

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

### Keep your own track and the best times

Pressing **Reset** does not lose the track you designed or the best times. Switching the power off does.

Confirmed in the emulator, with test values that were set by hand.

### Save and load a track

SAVE and LOAD in the menu of the design mode really work, but they need the cassette recorder of the Famicom.

1. On the title screen choose **DESIGN** and press **Start**.
2. Put the cursor on **SAVE** or **LOAD** with **Select**. Start the tape.
3. Press **Start**. The screen says SAVING or LOADING. Saving takes less than half a minute.

Without a tape LOADING stays on the screen for ever.

Confirmed in the emulator, with a tape recorder that was imitated by a script.

## Technical details

Mapper 0, PRG 1x16K, CHR 1x8K. NMI `$C23B`, RESET `$C184`, IRQ `$FFF0`.
Status: **from code; tests in MesenCE are noted below.**

Pad routine `$D347`: held `$14`, new `$15` (pad 1). Pad 2 goes to `$16`/`$17`, which nothing reads.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret codes found

No button sequence, no hidden menu, no debug option.

### Worth knowing: Reset keeps your track and records

At RESET, `$C19E` looks for `A5 5A` at `$05CE`/`$05CF`. If found (a Reset, not a power-on):

- only RAM `$0000`-`$04FF` is cleared
- the best times (`$0580`+) and the designed track (`$06E0`+) survive

Without the mark, `$C1FD` writes default times, an empty track and the mark.
So pressing Reset does not lose a designed track; turning the power off does.

### Save / Load in design mode

`$C6C8` (save) and `$C739` (load) are real routines that use bit 1 of `$4016`: the Famicom cassette
recorder. They are still complete in this ROM, but need that hardware. `$48` is 1 for save, 2 for load, and $FF when it is done.
The save writes two blocks: 64 bytes from `$0060` (LOAD compares bytes 1-4 of it with a mark at $C180) and 256 bytes from `$05E0` (the track in use). Each has its own sum at the end.

### Other checks

| Where | What |
|---|---|
| `$C7DE` | menus: Select or Up/Down moves, Start confirms |
| `$C346` | no input on the title for a while starts the demo |
| `$CA25` | Select during a race goes back to the title |
| `$CA38` | Start pauses |
| `$CA85` | Start restarts from the menu (keeps `$42`) |
| `$D994`, `$E36B` | A / B throttle, B is turbo |
| `$EA2B` | Up / Down turn the wheels to change lane |
| `$CBB3` | A, B, Select or Start skips the results screen |
| `$EB4D`-`$EC10` | design mode: A moves on, B places, Left/Right pick a part, Up/A and Down change the lap count (1-9) |

Seen in MesenCE (26 December 2026): test values written by hand into the best times (`$0580`) and the track (`$06E0`) were still there after Reset.
SAVE and LOAD (same day): a script recorded bit 0 of all writes to $4016 while the game was saving (86128 changes) and played them back on bit 1 of $4016 while it was loading. Some bytes of the track were set by hand before the save and wiped after it. After LOAD all 256 bytes were as before.
