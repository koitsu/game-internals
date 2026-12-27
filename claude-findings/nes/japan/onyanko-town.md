# Onyanko Town (J)

Onyanko Town (Japan).nes

- MD5: 1da89a0017d0c891786aac293101b091
- SHA1: 76dcc217a1619fec7216873d6bc93f864ac636b9
- SHA256: 68aab41b49f4b107da8b153dbfb7560c60ca42531c6a334f34acda901c0ab7d8

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 0, 2x16K PRG, 1x8K CHR. NMI $80A1, RESET $8000, IRQ $8000.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $82CF. Buttons in `$69`, `$6A`, `$6B`, `$6C`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
