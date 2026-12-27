# The Black Bass (J)

Black Bass, The (Japan).nes

- MD5: 23483609cc4517382e4890f24c5d16d0
- SHA1: c95e3303909cd8d2e40e5e09d1b809527a186216
- SHA256: 308653c62a605c0fa726d0555bc7805b98e83b514bb78c4046378fe5a62e549d

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C013, RESET $C010, IRQ $C010.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $AEEC, bank 6 $AB02. Buttons in `$20`, `$06`, `$07`, `$1F`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
