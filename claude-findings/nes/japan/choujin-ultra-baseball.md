# Choujin - Ultra Baseball (J)

Choujin - Ultra Baseball (Japan).nes

- MD5: b6cf3b641020ddb76c0b6d3337848c5d
- SHA1: 67e999df60aa3ffff1d7d24ab7ad30d40176bc7a
- SHA256: 958e2579b434e1b8432a98689d904a7b28dd37d151c9d65115b812f9a8e548b8

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $F093, RESET $E600, IRQ $F082.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $F9D1. Buttons in `$0130`, `$0131`, `$32`, `$33`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words compared with memory

Most of these are marks that show if the memory survived a reset (kept high score) or belongs to this game:

- bank 7 $D207: "  ULTRA BASE"
