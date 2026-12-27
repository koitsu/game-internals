# Family Trainer 6 - Manhattan Police (J)

Family Trainer 6 - Manhattan Police (Japan).nes

- MD5: dc0ef1ac1a1a3083099203fc2071965a
- SHA1: 957ff0f3f74f172dfe6f3f81e6809e270f41359a
- SHA256: 6d9e17fbcfca5f04b55d99f7c07385aecc3d7ed449ec759ecc5aa292e7279b86

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 70, 8x16K PRG, 16x8K CHR. NMI $F8C0, RESET $F6E5, IRQ $FFF0.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $F270. Buttons in `$032D`, `$032F`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
