# Defenders of Dynatron City (U)

Defenders of Dynatron City (USA).nes

- MD5: 5947539f80f7cd780ea177ea6ccb89a7
- SHA1: e500c60f712d9e2bde8cabe093c308aa7f5f27d2
- SHA256: 3e6202a89fe2465fce8bbbe13b28804ef40b187bec8c43c97b41ac5e10964a49

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $C08E, RESET $FFF2, IRQ $FE80.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 4 $80CD. Buttons in `$54`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
