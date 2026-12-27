# Grand Master (J)

Grand Master (Japan).nes

- MD5: a7e7b2addac788e2994a5b8aef7417e4
- SHA1: 301f7ec8b36ac3720d077b253a3d9f9ddfa545a7
- SHA256: 1a198af396149bb7b4824fe94d27ab664e0d90365cd16cb04e552b1e611dfa1c

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 16x16K PRG, 16x8K CHR. NMI $FE63, RESET $FE00, IRQ $FF59.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 15 $C578. Buttons in `$00`, `$01`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
