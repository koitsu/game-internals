# America Daitouryou Senkyo (J)

America Daitouryou Senkyo (Japan).nes

- MD5: 910e64778fe0af9b7b57c73ae30937cb
- SHA1: 6bc8cb6056604aa24c0d7060f5c995b87f9048b7
- SHA256: 14a99c1af0cd463e32619f2b44ac914f9c3c64f47dcafb5eb7848e29c9bdf5ab

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C6DB, RESET $C100, IRQ $C808.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 4 $92D4, bank 5 $821F. Buttons in `$12`, `$13`, `$1D`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
