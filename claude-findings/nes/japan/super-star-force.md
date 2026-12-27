# Super Star Force (J)

Super Star Force (Japan).nes

- MD5: 8c866fbeb5aa63ec94d4a4f38284c837
- SHA1: 1b168b514a1291ede70d11ace81a38db121727f2
- SHA256: 2a72925ccb71d4a56ce5b8bc805fe08bf85925570996e46648963598a8c1eb46

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

The game's text contains the words SECRET. They may belong to an ordinary menu; no button code that leads to them was found.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C07A, RESET $C012, IRQ $C07A.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C0E4. Buttons in `$40`, `$44`, `$45`, `$47`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words in the program

These words were found as text: SECRET. They can be part of an ordinary menu; no button code that leads to them was found.
