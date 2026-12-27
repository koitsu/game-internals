# Cadillac (J)

Cadillac (Japan).nes

- MD5: 65c4a7c351264de113d5893f517d5f31
- SHA1: 9601b823c47870e572a519f7cdd2bfa7ac2cab9e
- SHA256: 12decf5185b832144c01e6619f07ac06d564783e45ac2989fac7623db641181a

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $C192, RESET $C100, IRQ $C19D.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 1 $E2AA. Buttons in `$00`, `$01`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
