# Taiyou no Yuusha - Fighbird (J)

Taiyou no Yuusha - Fighbird (Japan).nes

- MD5: e3c46ffa56120249d68d54050b2f4ea8
- SHA1: cfed3f8bc2161acb786c008ebffa0303e653a7b6
- SHA256: deb4220c0888943a1e6647779ae9a5ba8069140ab9e18529e68347e91f930927

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $FD69, RESET $FF00, IRQ $FD00.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $D510. Buttons in `$19`, `$18`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
