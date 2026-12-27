# Super Chinese 3 (J)

Super Chinese 3 (Japan).nes

- MD5: 962ddc17174a6db2d3acd2ae88679f90
- SHA1: dbca6551f535735f11313d9ce61064cdd7de6315
- SHA256: 3ba8738fe8104929f3c1c2732300f13722547dff9a640bf4b035ee851c23b2f2

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $F108, RESET $E580, IRQ $F09A.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $F8B5. Buttons in `$32`, `$33`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
