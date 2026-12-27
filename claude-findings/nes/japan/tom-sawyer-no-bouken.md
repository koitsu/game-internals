# Tom Sawyer no Bouken (J)

Tom Sawyer no Bouken (Japan).nes

- MD5: 514c21f764ef09ca501da06fe593572f
- SHA1: e5681af4479d6ef091ae9c8032b4a1259da39a8d
- SHA256: 6491c18742e3a456e36482b43b4b04bb9e815d018842097a42732107ea7c2e90

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $F8AD, RESET $F800, IRQ $4CD1.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $E091. Buttons in `$00`, `$01`, `$02`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
