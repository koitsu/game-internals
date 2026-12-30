# Kyoro-chan Land (J)

Kyoro-chan Land (Japan).nes

- MD5: 1dd5b3e123c2a338f72ded8bd10ea99f
- SHA1: 00cbb243d979458922a5e353e5e76edfe6cb2b08
- SHA256: 17b7899dd67228bd804925ec4497b7af50628a93fa06f49d512079411b018534

## Secrets

### Hidden copyright notice

1. Lose all your lives. If the game asks CONTINUE, press **B** for no.
2. While GAME OVER and your score are shown, hold **A + Select + Up** together until the screen changes.
3. The text COPYRIGHT TRIFFIX 1991 appears. It is not a cheat.

The American version (Castelian) has the same.

Confirmed: tried in the emulator.

The rest of the game was only checked by a script, so other secrets may have been missed.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C008, RESET $C163, IRQ $FE64.

Status: **from code; tests in MesenCE are noted below.** The part below was read in the code; the rest of the game was only scanned automatically.

Pad routine: the controllers are read at bank 7 $CE07. Buttons in `$22`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Hidden part after GAME OVER

After the GAME OVER screen bank 3 compares the pad with **A + Select + Up** (`$A8`, $B86D and $B49E). An earlier version of this file took this for the pause. The American version (Castelian) has the same.

The 30 bytes that the program decodes (exclusive or with $55) are the hidden text **COPYRIGHT TRIFFIX 1991**. So the combination shows a copyright notice, it is not a cheat. Read from the code (bank 3 $B539).

### Other places with more than one button

- bank 3 $B49E: `lda 22; cmp #A8; bne B4E4; jsr FCAD; ldx #1D; lda B539,x; eor #55; sta 0200,x` (A + Select + Up)
- bank 7 $CA1F: `lda 22; and #C6; cmp #C6; bne CA2D; lda #01; lda 46; lda 3C; bit 3F` (A + B + Down + Left)

Seen in MesenCE (26 December 2026): with the three buttons held during GAME OVER the next screen showed COPYRIGHT TRIFFIX 1991. Without them the title came back.
