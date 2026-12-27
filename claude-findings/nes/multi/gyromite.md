# Gyromite (World)

Gyromite (World).nes

- MD5: e647df960c5f62456963f012a92ebe88
- SHA1: 78393a45cd01c8c014fe77f1648dfcca17fe2b51
- SHA256: 8cbc4f06d35722bb5f6c69753b5557ffe7d041dd55663f886420aae3846c8c29

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 0, 2x16K PRG, 1x8K CHR. NMI $8079, RESET $8000, IRQ $8000.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $AF59. Buttons in `$16`, `$07F6`, `$07F5`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
