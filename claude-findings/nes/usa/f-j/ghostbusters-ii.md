# Ghostbusters II (U)

Ghostbusters II (USA).nes

- MD5: a5817052d39575204661ff19595494fc
- SHA1: 3921d412d5ab7e9f03db6d0279b0d1c7f3334de2
- SHA256: bea3e8e3843181a79e951cf83dd909ba1f819b2c8b2742743d2ce1eb4e978748

## Secrets

### A leftover without effect

The program still counts up a number when you hold **Select + Right** and press **A**. The game never uses this number, so nothing happens.

Tried, but it did not work: nothing changed in the emulator, and the code shows why.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $FEF0, RESET $8000, IRQ $FFF5.

Status: **read in the code; tests in MesenCE are noted below.** All places that look at the buttons were read.

Pad routine: the controllers are read at bank 7 $DE85. `$0320` = held buttons of the player whose turn it is, `$0323` = of the other one (they change places by `$0523`).
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Stage choice (no effect, see below)

With **Select + Right** the number `$42` (0 or 1) is added to the stage number `$40` (bank 7 $E46F). After the last one it starts again at 0.

Correction: Select + Right alone only sets `$42` to 1. **A** must be pressed as well, while both are held; then `$42` is added to `$40`. Tried in MesenCE on the 1 PLAYER / 2 PLAYERS screen and in the story before stage 1: nothing changed. The code only runs when bit 7 of `$0525` is set; when that is was not found.

### Other places with more than one button

- bank 7 $E45A: `lda 0323; and #21; cmp #21; bne E47F; lda 0323; and #80; bne E478; lda 40` (Select + Right)

### Read again in the code (26 December 2026)

Bank 7 $E455 runs in every frame while bit 7 of `$0525` is set. But `$40` is read nowhere else in the program, and `$41`, the other half, is never anything but 0. So it is not a stage choice, only a leftover. Nothing to test.

Read again on 31 December 2026: the other places with `$0320` are play, the pictures between the stages and the menus, each for one button. Bank 7 $E2CC (Select on `$0323`) needs `$41`, which is always 0, so it is also a leftover. No other code was found.
