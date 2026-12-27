# King of Kings (J)

King of Kings (Japan).nes

- MD5: 9ca390ae363fa8291041989d823b1f50
- SHA1: 728275c6e10d0846d47e62e9b64f6c3d9d01c03c
- SHA256: f4c461501f750e9c4ff95b067ab2872ceefc2f4b703b6e64c0bc091d538580b2

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 19, 8x16K PRG, 16x8K CHR. NMI $F7C4, RESET $F700, IRQ $FDD3.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $FCB2, bank 7 $FD4B. Buttons in `$0307`, `$0309`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
