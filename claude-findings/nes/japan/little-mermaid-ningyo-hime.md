# Little Mermaid - Ningyo Hime (J)

Little Mermaid - Ningyo Hime (Japan).nes

- MD5: 37f953efe66f3853e6cff65338bb4394
- SHA1: b80684d223289bdc9920a0b5b13c577215fd14f7
- SHA256: c964567bba155dc199c77fd76ca72838c2ce998c6e7e7e17426f3044a2cc9c7c

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C000, RESET $FEC0, IRQ $C000.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C123. Buttons in `$14`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
