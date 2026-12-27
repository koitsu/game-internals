# Wagyan Land 3 (J)

Wagyan Land 3 (Japan).nes

- MD5: 7ceecc2d35e235f746b612dcd87ba44f
- SHA1: 26d948027274172c902f6a3c89aeab90c9c64754
- SHA256: 6cb60a6e17dde12704a1d72d86b3894b3d9e9cc3a2a0d08f603946d6ff381c1d

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 210, 16x16K PRG, 32x8K CHR. NMI $E699, RESET $E1A3, IRQ $E699.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 15 $E4C1. Buttons in `$06`, `$07`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
