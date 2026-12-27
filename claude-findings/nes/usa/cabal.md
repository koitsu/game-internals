# Cabal (U)

Cabal (USA).nes

- MD5: cca9b041385c61ad6e8291ddee9cd499
- SHA1: 8d87dd517d1df1b21b90127beec61f05bc3dddf4
- SHA256: df62f3e4fba0a7c03778ff7e18de5ac51530084fd7c6307d1e458c36d2b35bd2

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 7, 8x16K PRG, no CHR ROM. NMI $FFDE, RESET $FFEE, IRQ $FF53.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $A7C5, bank 0 $A83A. Buttons in `$3A`, `$2F`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
