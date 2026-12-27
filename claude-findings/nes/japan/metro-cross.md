# Metro-Cross (J)

Metro-Cross (Japan).nes

- MD5: 54b5091a521ff99c78948395ca5c963f
- SHA1: c396ceb2c52e9dbc227c05f6a3e39f7c39c33547
- SHA256: 974ad23c1998f17c3d5c7f3232a8d1467207c0d3fbaa55f0503278beab9c4985

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 206, 2x16K PRG, 4x8K CHR. NMI $C876, RESET $C800, IRQ $0000.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 1 $C054. Buttons in `$10`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
