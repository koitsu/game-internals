# Majaventure - Mahjong Senki (J)

Majaventure - Mahjong Senki (Japan).nes

- MD5: da73b9d4cfe7df545e2ca8d883a3262d
- SHA1: 5458efbcb56e5a20545c87627df55bbe59cb85e1
- SHA256: 50acec919df2d616cab5d8d43a4c95c41287d576426c9a70f6df9ac492234a7f

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C19E, RESET $C000, IRQ $C1F2.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C342. Buttons in `$F5`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
