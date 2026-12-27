# Lode Runner (U)

Lode Runner (USA).nes

- MD5: 392242ff845659690d875c685d6fb77c
- SHA1: 0c7d5688df5dd94c70622d5fc8849e435d103d9e
- SHA256: 011e0176ba23a6ff7e8e4d85e07982b488f5f9c690a27ef6e45c6519d0fa42fb

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 0, 1x16K PRG, 1x8K CHR. NMI $C02C, RESET $C000, IRQ $FFF9.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $C1F1, bank 0 $E8E6. Buttons in `$06`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
