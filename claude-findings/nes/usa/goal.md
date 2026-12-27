# Goal! (U)

Goal! (USA).nes

- MD5: 487d8fbe95c3423784dd78eca395714c
- SHA1: 24d7b09ea683a8c51341edf2058a737b1a410f8e
- SHA256: c4c67488780dcd728d1ef085d315d3267b58bd716ae1ab436d1a98f7f08ca0fc

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 16x16K PRG, 16x8K CHR. NMI $07FD, RESET $FFB9, IRQ $FFDF.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $840C. Buttons in `$00`, `$57`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
