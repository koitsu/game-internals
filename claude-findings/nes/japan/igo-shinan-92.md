# Igo Shinan '92 (J)

Igo Shinan '92 (Japan).nes

- MD5: bc43e9247404ac347cf2c461dc75611d
- SHA1: 35d166821218ed77ff5177e3b286ecf44e75e758
- SHA256: 2171aa6a9fa444a18f3752d3a663c95991dd6721e08e460f0a9d2daf1e9ddb73

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 8x16K PRG, 4x8K CHR. NMI $C200, RESET $FFC0, IRQ $C100.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C606. Buttons in `$2F`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
