# Tiny Toon Adventures (J)

Tiny Toon Adventures (Japan).nes

- MD5: 951e4746c21abe8fb9d39a03731181fa
- SHA1: f10131ff6e78943bfeb37e8b8792b4d06347a8b1
- SHA256: 0fe5ac99634d552b442a0b9d48d0965e52993e561c32b0e4f7ccae97e72acbf5

## Secrets

### Choose the stage

1. On the title screen press **A** 3 times, **B** 3 times, **Select** 3 times, then **A** once.
2. Press **Start**. STAGE SELECT opens. **Up** and **Down** choose the stage, **Start** begins.

Confirmed: tried in the emulator.

### Stage select with "no damage"

1. On the title screen press **Up, Right, Down, Left, Up, Right, Down, Left, B, A**, then **Select** 3 times.
2. Press **Start**. The same screen opens, but now **Select** switches PLAYER NO DAMAGE on and off.

Enter the codes soon after the title appears; later they did nothing in the test. If you press a wrong button, start the code again.

Confirmed: tried in the emulator.

## Technical details

Mapper 23, 8x16K PRG, 16x8K CHR. NMI $FE19, RESET $FD5D, IRQ $FA2D.

Status: **from code, not yet run.** The parts at the end were read in the code; the rest of the game was only scanned automatically.

Pad routine: the controllers are read at bank 7 $FF41. Buttons in `$0540`, `$00`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

Correction: this was the result of the script only. A secret was found later by reading the code; see the end of this file.

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words in the program

These words were found as text: STAGE SELECT. They can be part of an ordinary menu; no button code that leads to them was found.

### Secrets: title codes

Bank 7 $CDFB-$CE34 follows the codes (new presses `$F8`, positions `$05A6`-`$05A8`). The result goes to `$25` (table $CE59 `01 81 81`). The tables of the codes are at $CE62 and $CE6D.

Stage select: bank 0 $BF09. `$53` = stage (24 choices). If bit 7 of `$25` is set, Select toggles `$07EF`, which becomes `$0624` (no damage).

To test: watch `$25` = $01 or $81.

Seen in MesenCE (26 December 2026): both codes work when they are entered soon after the title appears (from frame 74): STAGE SELECT 1 (`$25` = 1), and with the second code also the line PLAYER NO DAMAGE OFF, which Select turned ON (`$25` = $81). Entered later (frame 400, 600 and 900) they did nothing. A game was not started from there.
