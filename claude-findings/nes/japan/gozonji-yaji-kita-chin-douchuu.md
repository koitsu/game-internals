# Gozonji - Yaji Kita Chin Douchuu (J)

Gozonji - Yaji Kita Chin Douchuu (Japan).nes

- MD5: bdd15fac92d789d8ec59a6484e90db5b
- SHA1: 7c5e655ffcbe3e4b265d75a575afca79cd9f56ad
- SHA256: 514bbef0bd9d74a86e488c220e6d296367aa031cc0451227047b02578243896e

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 16x16K PRG, 16x8K CHR. NMI $CC5F, RESET $FFF3, IRQ $CC38.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $90B6, bank 15 $D0B6. Buttons in `$06`, `$08`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
