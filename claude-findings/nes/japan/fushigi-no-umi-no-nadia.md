# Fushigi no Umi no Nadia (J)

Fushigi no Umi no Nadia (Japan).nes

- MD5: 5607cf2af4d0327bf39adaa664436937
- SHA1: b530a44b9b72eb4c5b0d686dc9c359081f52fe45
- SHA256: 5dc44812222c2591663dc8751472d3d2ff850994d5d1f2920cce96ef0adefec4

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $CFCC, RESET $FFD8, IRQ $E2D8.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $E7A2. Buttons in `$0282`, `$0283`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
