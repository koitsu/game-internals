# Fisher-Price - I Can Remember (U)

Fisher-Price - I Can Remember (USA).nes

- MD5: 3be1639efaa554fee4389135539ea260
- SHA1: ab4ac444fd3fce70fe1c2675d8d894402ada377e
- SHA256: f41b079e46218cc52c1cd56d4b3c13d2c0b8a0c10cf37321a58b68510853a742

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $B711, RESET $AEBC, IRQ $B714.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $B6D6. Buttons in `$0309`, `$030A`, `$030B`, `$030C`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
