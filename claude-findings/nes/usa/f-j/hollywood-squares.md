# Hollywood Squares (U)

Hollywood Squares (USA).nes

- MD5: c27047f71e170375f3f72a3feb5e75b2
- SHA1: 00a62b6cdc4735080fb990fead292b669dac530b
- SHA256: a3dae0a9b9371c970f98f893336b39d693b4148b7063623785b33696c169f533

## Secrets

None found. The word CHEAT in the game is only part of CHEATED, a word in the quiz questions.

This comes from reading the game's code; nothing was tried in the emulator.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $D545, RESET $C1A0, IRQ $FFF9.

Status: **scanned automatically; the part below that has its own section was then read by hand.** Nothing was run.

Pad routine: the controllers are read at bank 7 $EFD1. Buttons in `$41`, `$3B`, `$3C`, `$3D`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### The word CHEAT

CHEATED is in the quiz texts at bank 0 $83F8 and bank 1 $BD63.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words in the program

These words were found as text: CHEAT, SECRET. They can be part of an ordinary menu; the scan found no button code that leads to them. See the section above, read by hand.
