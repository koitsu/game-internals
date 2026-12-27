# M.C. Kids (U)

M.C. Kids (USA).nes

- MD5: 46c7809226188bb038459cc0057381b0
- SHA1: 2766870370fef9f77d8e083870a019bf0eb511f5
- SHA256: 8b80e3f98ef6ab71bb8be0f0eb27741b7881f622d71e6d246cf8191a80f408aa

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

The game's text contains the words SECRET. They may belong to an ordinary menu; no button code that leads to them was found.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $C66C, RESET $FF80, IRQ $C61C.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $E4F9. Buttons in `$042F`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words in the program

These words were found as text: SECRET. They can be part of an ordinary menu; no button code that leads to them was found.
