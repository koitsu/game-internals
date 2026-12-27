# Family Trainer 2 - Running Stadium (J)

Family Trainer 2 - Running Stadium (Japan).nes

- MD5: 61a3749acdee25f43d02370eea5cd798
- SHA1: a9045fa7fb8c2e2fdc15b5b43f0f69e08ca42bf1
- SHA256: 5e2f76d3556413743fb66fe51345236811b013ced714478bd5781cb47a7d619f

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $F831, RESET $F72E, IRQ $FFF0.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $806D. Buttons in `$0189`, `$0188`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
