# Paperboy (J)

Paperboy (Japan).nes

- MD5: 51a21e5e31242b406eb9ff83ae3a6045
- SHA1: 8bddf9f5d74ed1c227e10c68a712874575f1fb3d
- SHA256: ab737d9a0c2a2a94b2012b03dff219dda5f092227a72db8940cd44fad6a2f60d

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $86B1, RESET $86FE, IRQ $86FD.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $8019. Buttons in `$0D`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
