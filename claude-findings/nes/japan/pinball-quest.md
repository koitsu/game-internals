# Pinball Quest (J)

Pinball Quest (Japan).nes

- MD5: 2db26dbf4fa69e9f075198a96c1f7f67
- SHA1: 81a0c1310c5da880cea5ce798eab103eba8935c9
- SHA256: 77f1c004e5dad8e481c0a93faa3460a41f92c2d9f7bc41833f2707aaf812bc5d

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 72, 8x16K PRG, 16x8K CHR. NMI $C495, RESET $C000, IRQ $C5C8.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $CD95. Buttons in `$81`, `$7A`, `$7C`, `$7D`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
