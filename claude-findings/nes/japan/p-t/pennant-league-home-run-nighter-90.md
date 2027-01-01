# The Pennant League - Home Run Nighter '90 (J)

Pennant League, The - Home Run Nighter '90 (Japan).nes

- MD5: 4e660d8183f1dc950666d38f190ed82b
- SHA1: 612aa32718da9e806863e9c5722791cbae03381f
- SHA256: 398ba301d85456baae499a23fa13b82b8496710dd1a68f786a182c5a6045685f

## Secrets

### Sound test

1. Press **Start** in the opening until the title with LEAGUE, 1P PLAY and 2P PLAY is there.
2. Hold **A + B on controller 2**.
3. A blue screen with "Sound Number 00" (in Japanese) comes. **Up on controller 2** changes the number.

Confirmed: tried in the emulator.

### An empty baseball field

1. On the same title hold **A + B + Select + Start on controller 1**.

A baseball field with a ball comes. It looks like a test of the makers. The D-pad should set speeds.

Confirmed: tried in the emulator.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $E231, RESET $E000, IRQ $E26F.

Status: **read in the code; tests in MesenCE are noted below.** All places that look at the buttons were read.

Pad routine: the controllers are read at bank 7 $E1DB. `$A2` / `$A3` = held buttons of controller 1 / 2 (Select and Start of controller 2 are thrown away), `$A5` / `$A6` = already pressed.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Four buttons held

Hold **A + B + Select + Start on controller 1**: bank 7 $DB05 sets `$93` = $20. What it is for was not worked out.

### Other places with more than one button

- bank 2 $92C5: `lda A2,x; cmp 92D9,y; bne 92AC; ldy CC; lda 03F5,y; tax; lda 92E1,x; sta 03F5,y`

### Words compared with memory

Most of these are marks that show if the memory survived a reset (kept high score) or belongs to this game:

- bank 4 $B3E1: "HOMERUNNIGHT"

### Read again

- `$93` is the number of the running part of the game; bank 7 $E09C jumps through the table at $E0AD. The title is part 1, step `$05A2` = 6 ($DAC9, 0 to 5 are the opening pictures). As long as `$A5` = 0, $DB05 looks at the **held** buttons in every frame.
- Controller 1 $F0 (upper four bits of `$A2`): `$93` = $20, and `$6432` (the line of the title you chose, `$05C7`) goes to `$03CA`. Part $20 ($F319) chooses music by `$03CA` and goes on with part $21 ($F72E), where the D-pad sets four speeds (`$5F`, `$60`, `$62`, `$63`).
- **New:** controller 2 $C0 (A + B in `$A3`): `$93` = $2C ($F421), then $2D ($F872).

To test: title, A + B + Select + Start held: `$93` = $20, then $21. Title, controller 2 A + B: `$93` = $2C, then $2D.

Seen in MesenCE (26 December 2026): controller 1: `$93` = $21, a field seen from above with a ball at the lower right; A and B changed nothing visible. Controller 2: `$93` = $2D, "saundo nanbaa 00"; holding Up on controller 2 for 20 frames made it 55.

Read again on 31 December 2026: the check at bank 2 $92C5 is the runners: A or B together with a direction. The other places are single buttons in menus and in play. No other code was found.
