# Nangoku Shirei!! - Spy vs Spy (J)

Nangoku Shirei!! - Spy vs Spy (Japan).nes

- MD5: bfb103c79648955a9dcfb2c3c190495d
- SHA1: 5f1ebdf65aeedaee4f08fed18f61beb700581654
- SHA256: b4fd0445870cffd33d8899a4debd8772f1c01e3881af141f26fc1a3772f5f3fa

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $EF65, RESET $CB9F, IRQ $CC9B.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 6 $802B, bank 7 $D159. Buttons in `$F5`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
