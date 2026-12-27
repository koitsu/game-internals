# Kaguya Hime Densetsu (J)

Kaguya Hime Densetsu (Japan).nes

- MD5: e1b9a8a74b4c85bef1062aaa28140e23
- SHA1: 083ef41cd1660daf3d1a203d6c2a191ba749ac70
- SHA256: 92eaeed907033948bf17a1590242ba089bc941e986046fc9563cb03b7b619e3b

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $C000, RESET $FF1E, IRQ $51DF.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 15 $C1F8. Buttons in `$38`, `$5F`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
