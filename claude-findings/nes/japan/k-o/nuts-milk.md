# Nuts & Milk (J)

Nuts & Milk (Japan).nes

- MD5: 32870a9daa6fd7f9348d5a48fae4b1f7
- SHA1: 12655b634f79f387404a7ab319124ba2ffce8829
- SHA256: 28cacb1ba7c28f510f5e30fb96013dafdf48b11af90e2e39a7bd23f72dfe05d2

## Secrets

### The makers' hidden message

1. In play press **Start** to pause.
2. Hold **A + B + Select + Left on controller 1** and **B + Right on controller 2**.
3. Press **Start** on controller 1 and let go of Start only. Keep all the others held.

The text "VERSION 1 1984 05 29 BY KIKU" appears. Then the game goes back to the title.

Confirmed: tried in the emulator.

## Technical details

Mapper 0, 1x16K PRG, 1x8K CHR. NMI $C0C0, RESET $C000, IRQ $FFF9.

Status: **from code, not yet run.** The part below was read in the code; the rest of the game was only scanned automatically.

Pad routine: the controllers are read at bank 0 $C11A. Buttons in `$1A`, `$1B`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Hidden message

On the title screen hold **A + B + Select + Left on controller 1** and **B + Right on controller 2**. $C5BA then draws 32 characters from $C003: a hidden message of the makers.

### Other places with more than one button

- bank 0 $C5BA: `lda 1A; cmp #E2; bne C5C6; lda 1B; cmp #41; beq C5DE; jsr F08D; lda #05` (A + B + Select + Left)
- bank 0 $C5C0: `lda 1B; cmp #41; beq C5DE; jsr F08D; lda #05; jsr C60C; jsr F2DC; lda E5` (B + Right)
- bank 0 $E19F: `lda 1B; and #80; beq E1AE; lda 1B; and #40; beq E1AE; jsr E202; lda 1A`

### Read again: in the pause, not on the title

An earlier try on the title had no effect. The check is in the pause loop at $C549 (`$A7` = 0, `$24` = 0). $C5B4-$C5C4 wait until Start is released and then look at the held buttons once: `$1A` must be exactly $E2 and `$1B` exactly $41. The text goes to the screen at $21E0, then the program goes to $C2CB (title).

To test: in play Start, hold the six buttons, press and release Start: the text appears.

Seen in MesenCE (26 December 2026): round 1, Start, six buttons held, Start pressed and let go: VERSION 1 1984 05 29 BY KIKU on a black screen.
