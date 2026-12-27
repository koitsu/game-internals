# Ys (J)

Ys (Japan).nes

- MD5: 07eb0e198fd89da66b4dece54d89ecb2
- SHA1: e0563957b5bd80a2226c5a6aaf30f0c6b957d49c
- SHA256: 1f09fa55367568ad4134af7e6f69e1cd96d8c767be41a4e303382c4effe8e4e4

## Secrets

No secret was found. The word DEBUG is only part of the names of the makers.

The rest of the game was only checked by a script, and nothing was tried in the emulator.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $C001, RESET $FFD8, IRQ $C000.

Status: **from code, not yet run.** The parts at the end were read in the code; the rest of the game was only scanned automatically.

Pad routine: the controllers are read at bank 15 $D23F. Buttons in `$032C`, `$032D`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

The open points were read by hand later; see the end of this file.

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words in the program

These words were found as text: DEBUG. They can be part of an ordinary menu; no button code that leads to them was found.

### The word DEBUG

It is in the staff list at bank 2 $9E74.
