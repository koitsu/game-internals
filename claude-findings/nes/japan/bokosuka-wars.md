# Bokosuka Wars (J)

Bokosuka Wars (Japan).nes

- MD5: 475b158da1827b1aaff41e89f0db7916
- SHA1: 70ed35e325eb8b587ce72b485dce07fec21458c6
- SHA256: 8228b0a6613aa49dcc62bb0e448d061469a29504c159259f0ae02ce2c049b132

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 0, 2x16K PRG, 1x8K CHR. NMI $8C66, RESET $8000, IRQ $FC17.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $803A, bank 1 $E7A9. Buttons in `$00`, `$01`, `$02`, `$04`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
