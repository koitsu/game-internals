# Flying Warriors (U)

Flying Warriors (USA).nes

- MD5: a83a7c055229ff0c6ac574265db9de8f
- SHA1: 543c41b1409513b077bf3e0e873ff6b7d7187be3
- SHA256: e9434c4a5816926e3a766e0cdf9c6a81acec21ad9b148dbb88a2364a1bc1b8d5

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $F4CD, RESET $F436, IRQ $F462.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $FBFD. Buttons in `$0130`, `$0134`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
