# Wheel of Fortune Featuring Vanna White (U)

Wheel of Fortune Featuring Vanna White (USA).nes

- MD5: 9345303fd1d3491d2eb6b944f2a66bae
- SHA1: 0b95d37d4cf40d5cb55ac989671715abd058e0a5
- SHA256: 13d81578cc8efdac6bc8d8a3c08607503c1e7a0db41c1a67ee2f51470892b782

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 7, 8x16K PRG, no CHR ROM. NMI $8472, RESET $FF95, IRQ $FFA4.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 6 $B0FE. Buttons in `$060B`, `$0610`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
