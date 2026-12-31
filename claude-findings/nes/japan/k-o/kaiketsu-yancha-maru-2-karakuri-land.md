# Kaiketsu Yancha Maru 2 - Karakuri Land (J)

Kaiketsu Yancha Maru 2 - Karakuri Land (Japan).nes

- MD5: 4348def48a1ec9eb16bd1cc33c854da1
- SHA1: d1b0b97ba4c801cbc29630bc60292598a43ae68b
- SHA256: 19e5e8610b458979026d7e731de8597d02ab3036c927c9ea98504581a33aa452

## Secrets

### Sound test

1. On the title screen wait until the whole logo with the big 2 is there. Before that the buttons do nothing.
2. Hold **B + Select**.
3. A screen with MUSIC TEST and SOUND TEST opens.

Confirmed: tried in the emulator.

The rest of the game was only checked by a script, so other secrets may have been missed.

## Technical details

Mapper 32, 8x16K PRG, 16x8K CHR. NMI $FE02, RESET $FF80, IRQ $FE00.

Status: **from code; tests in MesenCE are noted below.** The part below was read in the code; the rest of the game was only scanned automatically.

Pad routine: the controllers are read at bank 7 $EB9E. Buttons in `$22`, `$21`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Sound test

On the title screen hold **B + Select**: bank 6 $81AE goes to $8667, a hidden screen with the lines MUSIC TEST and SOUND TEST (text at bank 6 $8756) and a number for each.

Seen in MesenCE (26 December 2026): the screen opens with MUSIC TEST 00 and SOUND TEST 00. The whole logo with the big 2 must be on the screen first; earlier the buttons do nothing.

### Other places with more than one button

- bank 6 $81AE: `lda 21; and #60; cmp #60; bne 81B9; jmp 8667; dec BA; bne 8185; dec BB` (B + Select)

### Words in the program

These words were found as text: MUSIC TEST, SOUND TEST. They can be part of an ordinary menu; see above.
