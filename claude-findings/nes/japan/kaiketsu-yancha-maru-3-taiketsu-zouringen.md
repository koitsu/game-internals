# Kaiketsu Yancha Maru 3 - Taiketsu! Zouringen (J)

Kaiketsu Yancha Maru 3 - Taiketsu! Zouringen (Japan).nes

- MD5: ae2d3ffa9b68160871eb907d85fcd42f
- SHA1: 6d67ba840f0a0ed487b4f875b3625ff820d6d9c6
- SHA256: 5835723f41de219ae895c6fb66d75183a9221ac25e3f0899d90dfc6b452fa25a

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 65, 8x16K PRG, 16x8K CHR. NMI $FBDE, RESET $FF15, IRQ $FF8C.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $FDD2. Buttons in `$48`, `$37`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
