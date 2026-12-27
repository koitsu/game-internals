# Ishin no Arashi (J)

Ishin no Arashi (Japan).nes

- MD5: d6106e15ccf4ae67e8295a37c1129c43
- SHA1: bd59a75ebf67aa3be26d16938d9489d188e7c5f0
- SHA256: fddda5efb007e29c2defe8004b13817c53db5fd8fde61d3e40570e94ae44e9d5

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 5, 16x16K PRG, 16x8K CHR. NMI $F62D, RESET $F500, IRQ $FF46.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 15 $F98C. Buttons in `$6E`, `$A6`, `$6F`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
