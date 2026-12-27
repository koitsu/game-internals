# Moeru! Oniisan (J)

Moeru! Oniisan (Japan).nes

- MD5: 54ccb8ca6756cef4b4ec1ad83093c3c1
- SHA1: 5f0f21920c9c23c188e5840bc2f6669db640864d
- SHA256: adc7c4dd7126ed3117830a2c30452564a1bd09fb0f52e133af261362540806a5

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C003, RESET $FFB6, IRQ $C006.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $B9D7, bank 7 $FCA4. Buttons in `$B5`, `$B4`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
