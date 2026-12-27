# Castle Quest (J)

Castle Quest (Japan).nes

- MD5: 927c28956ba98f31e4fb96193007975e
- SHA1: de15b351f9eadb2ae05579640cb41530136b31e4
- SHA256: 15e779bc80a6778407bc829e35df1494c32aabfd48c84d6e42b08554a47d7940

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $FC5F, RESET $FB36, IRQ $FB36.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $CC2A. Buttons in `$2F`, `$2D`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
