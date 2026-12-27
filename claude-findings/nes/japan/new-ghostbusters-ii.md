# New Ghostbusters II (J)

New Ghostbusters II (Japan).nes

- MD5: 3144ac8ec3f7b9fe674d434c93900971
- SHA1: 81f13c913f065e1710f42154b264d4fcf3812fd4
- SHA256: e5f3bf014d22297940da3df304e55aa0b9a0efdfd3080b8276de4ec240b62771

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $FA7E, RESET $C000, IRQ $FB84.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $FA64. Buttons in `$19`, `$0200`, `$0201`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
