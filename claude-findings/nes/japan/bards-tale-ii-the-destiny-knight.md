# The Bard's Tale II - The Destiny Knight (J)

Bard's Tale II, The - The Destiny Knight (Japan).nes

- MD5: ae8bd0c7392906c3a7aabb10c2c06141
- SHA1: e581d73d3c876400b6ea4da6ba22e87dc9de6b36
- SHA256: 170feb711cbb214cbbb6caf1d07fc1c8352c6f075cc8ef2bcddbf5d28589fa43

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $C2DC, RESET $C000, IRQ $C000.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 15 $D978. Buttons in `$044C`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
