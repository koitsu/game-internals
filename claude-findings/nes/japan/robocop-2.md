# RoboCop 2 (J)

RoboCop 2 (Japan).nes

- MD5: 8164ba64125570ff4d5539f37a49eff1
- SHA1: a400edf8392cb8b56d5a6c5bf0710314069fcee4
- SHA256: b8880fef90f4c1c9c198fa5cc04f42f41d018d220c8801d506d8c0bd5f706669

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

The game's text contains the words SECRET. They may belong to an ordinary menu; no button code that leads to them was found.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $FE4B, RESET $FF64, IRQ $FE76.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $DBC2. Buttons in `$02`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words in the program

These words were found as text: SECRET. They can be part of an ordinary menu; no button code that leads to them was found.
