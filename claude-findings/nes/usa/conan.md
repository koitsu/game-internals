# Conan (U)

Conan (USA).nes

- MD5: 8d703834a6f0679951e6cc1021cf3ee7
- SHA1: 446c022c26028a51f20cff6b589df300a49316f5
- SHA256: d110ab263617fb30f4656ef32a658626c5ba75cd1bbe5887992b6b89b5db9f5d

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $CAA6, RESET $CAFB, IRQ $CAE2.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $CCA8. Buttons in `$00`, `$10`, `$11`, `$12`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
