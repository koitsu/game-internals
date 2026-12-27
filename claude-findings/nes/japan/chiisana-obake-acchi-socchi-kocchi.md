# Chiisana Obake - Acchi Socchi Kocchi (J)

Chiisana Obake - Acchi Socchi Kocchi (Japan).nes

- MD5: 56cad6f2a0cd0b1d45936c80d9fbc1f2
- SHA1: c64c33a2b40201a3c29744002fa6d7126f15f1c4
- SHA256: b24666bd8a0b748c2122803c819e6b3e125242b7e4bc263a4eaa4bf26a7f1894

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C000, RESET $FFD0, IRQ $0000.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C1DA. Buttons in `$44`, `$25`, `$24`, `$26`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
