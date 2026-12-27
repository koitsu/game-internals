# Raid on Bungeling Bay (U)

Raid on Bungeling Bay (USA).nes

- MD5: a1ef584c59d23d9eead5d2ab0b6ed4a1
- SHA1: 91bf052d0649cc610a048750622d345605b74d0c
- SHA256: 1afcb866a6931b007d2c2c304d90c1196c019ef648bedf3b54b3b9766d7ab453

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 0, 1x16K PRG, 1x8K CHR. NMI $C04C, RESET $C000, IRQ $C2C0.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $C1A1, bank 0 $C8B7. Buttons in `$51`, `$CB`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
