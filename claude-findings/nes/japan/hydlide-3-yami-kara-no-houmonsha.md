# Hydlide 3 - Yami kara no Houmonsha (J)

Hydlide 3 - Yami kara no Houmonsha (Japan).nes

- MD5: 937b48bc01f89e5652c37ccd56906991
- SHA1: b6840a614185f7d0554ea730935bc72ead7cb073
- SHA256: 0c1ca79da880eeee44db44ed6dd34e22de6e182dd12e58703a013f745196764d

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 19, 16x16K PRG, 16x8K CHR. NMI $DEA6, RESET $FFD0, IRQ $DDC2.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 14 $BB0B. Buttons in `$0103`, `$0100`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
