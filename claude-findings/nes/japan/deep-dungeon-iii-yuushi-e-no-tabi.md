# Deep Dungeon III - Yuushi e no Tabi (J)

Deep Dungeon III - Yuushi e no Tabi (Japan).nes

- MD5: 4ece5014dc8a0b51ad8ab36a1d2ef175
- SHA1: ed0d8f64d6e0c1c16286a1e014abbeb8ae95a654
- SHA256: df6512284e35e8762be5fea6d46474ff20bf91092d0629e33afdba3e6b7784e3

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $FE80, RESET $FFB3, IRQ $FDFF.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 15 $FECC. Buttons in `$00`, `$01`, `$F5`, `$F6`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
