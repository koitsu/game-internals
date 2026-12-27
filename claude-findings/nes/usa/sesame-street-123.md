# Sesame Street - 123 (U)

Sesame Street - 123 (USA).nes

- MD5: a60555b4d0eaf3f4c68f45afb644028c
- SHA1: 0a80e8f913145ff9f8cd877a644c07548024a7f3
- SHA256: 2d9b3545d66ff944554d00e0c09e92a077fde4b0c7cb208c564bc9bfed98f0f6

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 2x16K PRG, 4x8K CHR. NMI $FF40, RESET $CCFA, IRQ $FFB2.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 1 $FFBE. Buttons in `$03`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
