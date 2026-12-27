# Choujinrou Senki - Warwolf (J)

Choujinrou Senki - Warwolf (Japan).nes

- MD5: 5b724e95910db8881e8a4ef5097a4489
- SHA1: 62b99b5affa448ccd25a39bfa3b2155a5419aa8d
- SHA256: 46ddd7ed2f7ab2b8dd9a5d0e7c62710f36baffd42ae857bc6f58960d4b744d3c

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

The game's text contains the words SECRET. They may belong to an ordinary menu; no button code that leads to them was found.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $C014, RESET $FF00, IRQ $C077.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C115. Buttons in `$1F`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words in the program

These words were found as text: SECRET. They can be part of an ordinary menu; no button code that leads to them was found.
