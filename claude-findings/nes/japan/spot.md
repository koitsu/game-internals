# Spot (J)

Spot (Japan).nes

- MD5: 46c1f468d355f4d3499b8f72ca7c4fc7
- SHA1: e01b5ba1d79f7de0e77b025295a8486a3d4df144
- SHA256: b7c9fc15595c08190089d2bd1023df7b7ab1266e20a4e29e723faea0cc6e3872

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 8x16K PRG, no CHR ROM. NMI $D482, RESET $C000, IRQ $D480.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $FE57. Buttons in `$00`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
