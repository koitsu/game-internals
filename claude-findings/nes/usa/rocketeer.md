# The Rocketeer (U)

Rocketeer, The (USA).nes

- MD5: 65a171441eb9fa208d5a5424fc536d24
- SHA1: 60275936257d0ac799b2e7fc8e35e73c0fc08285
- SHA256: d6e455164bc1574d0a0e3df97a0d963f9f1b280844cb459dee2a4e14712ef324

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

The game's text contains the words SECRET. They may belong to an ordinary menu; no button code that leads to them was found.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $C000, RESET $FFA2, IRQ $FFA2.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 15 $FABC. Buttons in `$05A1`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words in the program

These words were found as text: SECRET. They can be part of an ordinary menu; no button code that leads to them was found.
