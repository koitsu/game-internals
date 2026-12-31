# Shanghai II (J)

Shanghai II (Japan).nes

- MD5: ba780dc1fb66f6d61f4fb29c484b76fb
- SHA1: e37a097ab3a70eb2d82028bf462f797ecc0e3f05
- SHA256: d2a3688a6266920fa39c592e526567b57793fccd2f41655790493506f6c1763e

## Secrets

### A much easier board

The board has only four kinds of tile (東, 久, 原 and 杉), so nearly every tile fits another.

1. On the title screen hold **A + Down**.
2. Press **Start**.

Confirmed: tried in the emulator.

### Restart the game

This cannot be used. The game still contains a check for **Select + Right**, which would start the game again, but nothing in the game ever calls it.

Tried, but it did not work: holding the buttons in the emulator did nothing.

The rest of the game was only checked by a script, so other secrets may have been missed.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C3AC, RESET $C001, IRQ $C3FE.

Status: **from code; the main code was run in MesenCE.** The part below was read in the code; the rest of the game was only scanned automatically.

Pad routine: the controllers are read at bank 7 $C175. Buttons in `$29`, `$28`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Hidden choice on the title, and a reset

- On the title screen hold **A + Down** and press **Start** (held buttons `$28` = $29): bank 7 $C4DE sets `$6B` = $FF. $DC7C then goes to $FD24 instead of the normal way: it fills the board from pairs of random numbers, not from the fixed list. The ROM has a text STAGE SELECT.
- Holding **Select + Right** (bits $84) starts the program again.

Seen in MesenCE: with the code the board has the normal shape but **only four kinds of tile**: 東, 久, 原 and 杉, instead of the usual mixture. So nearly every tile fits another and the board is much easier. The characters look like pieces of names, perhaps of the makers (a guess). It is not a stage select.

### Other places with more than one button

- bank 7 $C0B8: `lda 28; cmp #84; bne C0C7; dec 0102; dec 0103; jmp FFFC; rts; lda #00` (Select + Right)
- bank 7 $C4DE: `lda 28; cmp #29; bne C4E8; lda #FF; sta 6B; inc 24; rts; lda #03` (A + Start + Down)

### Words in the program

These words were found as text: STAGE SELECT. They can be part of an ordinary menu; see above.

Seen in MesenCE (26 December 2026): holding Select + Right for 20 frames during a game did nothing. No other code in the ROM refers to $C0B8, so the check is a leftover that never runs.
