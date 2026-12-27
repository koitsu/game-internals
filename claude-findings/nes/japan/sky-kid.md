# Sky Kid (J)

Sky Kid (Japan) (En).nes

- MD5: 09ecf76f7a12278ed1e8a64ea3aa3052
- SHA1: 5d54cbfc19403bc0c10a74473beca4c4b7a0e9a3
- SHA256: 0441d82fc542424025fa1fec181e5b5a963fca1b25d331091b26f012bad481a7

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 206, 2x16K PRG, 4x8K CHR. NMI $F429, RESET $F212, IRQ $F212.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 1 $F489, bank 1 $FE88. Buttons in `$56`, `$83`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
