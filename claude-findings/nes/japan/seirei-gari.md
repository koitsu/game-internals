# Seirei Gari (J)

Seirei Gari (Japan).nes

- MD5: c2cafa01ec4b5f8f4e9912fd075ddfe4
- SHA1: 4e12e3cca303f5c06509ead3c0b79a2117714371
- SHA256: 1b78813efd0993ea64877f5e6e0b80d29b88306c54c6603e4134644751b50c1c

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 2, 16x16K PRG, no CHR ROM. NMI $CE29, RESET $C010, IRQ $CE9C.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 15 $FE82. Buttons in `$034A`, `$034C`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
