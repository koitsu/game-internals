# Battleship (U)

Battleship (USA).nes

- MD5: d0c1d27728c61cd8903fd924aa824d47
- SHA1: 9d91005d8bbdf62afbab2940a2a9042e9f0522ce
- SHA256: 8efee0da7cf785b6a73d47ab3cad155eb19af1ebe35b5829024a2550411c8afd

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $8000, RESET $8003, IRQ $8006.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $80D2. Buttons in `$04`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
