# Kamen no Ninja - Akakage (J)

Kamen no Ninja - Akakage (Japan).nes

- MD5: 9971d7c2cc6fc1cfc2c8b8a068268e6e
- SHA1: 2d9b39b264da4ac86438dcd78d8d002678cf577a
- SHA256: 2e9a1d7de3beeb9f62d1877908a643c239f3d27e93a543c3910dd2e78ed27abf

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C7B8, RESET $C000, IRQ $C905.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $CCA8. Buttons in `$04`, `$02`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
