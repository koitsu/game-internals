# Saint Seiya - Ougon Densetsu Kanketsu Hen (J)

Saint Seiya - Ougon Densetsu Kanketsu Hen (Japan).nes

- MD5: 74d797d1d1de42ec9163da67a91b9f34
- SHA1: eb94a61c41d780dea56443e2f78c25f3369a0c7c
- SHA256: fe279510f702c3b084ab347a618048e6ccd28f69ab39f26a85f73000b63093a0

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C000, RESET $C100, IRQ $C003.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $8B2F, bank 7 $C4EF. Buttons in `$020A`, `$020B`, `$A6`, `$3D`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
