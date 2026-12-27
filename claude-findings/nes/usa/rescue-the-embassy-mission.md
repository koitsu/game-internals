# Rescue - The Embassy Mission (U)

Rescue - The Embassy Mission (USA).nes

- MD5: 9ac0eea26fe0746d0f6f5b9a800913a4
- SHA1: 9aeabfec612e4af9d7126194714d16f187d1d646
- SHA256: 6060d3152fd0a34dcebee785b1611863266935bc905b4d1879921c86e6f02450

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $EBFE, RESET $EB00, IRQ $F5FE.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $F6C1. Buttons in `$F5`, `$1C`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
