# Nishimura Kyoutarou Mystery - Super Express Satsujin Jiken (J)

Nishimura Kyoutarou Mystery - Super Express Satsujin Jiken (Japan).nes

- MD5: 41fb8ecf16f5090fd2fcf0cf6ab334d3
- SHA1: 85317af94b23efc4bfc513742d19c057227e8406
- SHA256: 928d653543618d6ca2d0ebda747d34d52c62b245fd3234848881bd5bbf855278

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $CB15, RESET $E000, IRQ $CB73.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $DF83. Buttons in `$26`, `$28`, `$2A`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
