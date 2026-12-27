# Time Zone (J)

Time Zone (Japan).nes

- MD5: 5b3b928816948eda2e1b15e62c14143c
- SHA1: 9b9a3b45700d891a62cb7859c5027e4c3f4d81e0
- SHA256: 88bb796506d09c7b8d6f115a5f64e35b8d5c585e35a34875cc8f181722ee288d

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $FE73, RESET $FF6D, IRQ $ACF7.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $FD13. Buttons in `$00`, `$09`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
