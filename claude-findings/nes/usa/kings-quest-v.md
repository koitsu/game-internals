# King's Quest V (U)

King's Quest V (USA).nes

- MD5: 9b7c41be8c9b87ba9f85113945928c1c
- SHA1: 3cf076080861e25a8f404e0f2ab0c6d9c84afa24
- SHA256: 9198b34aba0eb5938d4e4c07d07c8339348884899c3283f36ba54210d1391edc

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 4, 16x16K PRG, 32x8K CHR. NMI $07F9, RESET $FFC0, IRQ $07FD.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 15 $C3DF. Buttons in `$4C`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
