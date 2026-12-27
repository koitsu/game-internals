# Home Alone 2 - Lost in New York (U)

Home Alone 2 - Lost in New York (USA).nes

- MD5: 9b322f84556ee52233d5b9ca83f1efdd
- SHA1: 62668e95b3bf97571ee7067874bf525cc752462f
- SHA256: 151ca6786e5a107e2f1162674a09a53c0d4e55ac705b917141cc25f24102b3a7

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $C121, RESET $FFDB, IRQ $C18F.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C4DD. Buttons in `$0493`, `$26`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
