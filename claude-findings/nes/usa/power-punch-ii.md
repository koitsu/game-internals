# Power Punch II (U)

Power Punch II (USA).nes

- MD5: a70e90c1ead8d4411d8749456c2367e7
- SHA1: af17e140da8a98693d66a3cc7a39d4c334d7fa0d
- SHA256: d16db03fd2e5deb5256971205dc3be51b733484c3d69f78db058f5cb1cf64916

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 4, 8x16K PRG, 32x8K CHR. NMI $E0E0, RESET $E000, IRQ $E0EB.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $CDAF. Buttons in `$69`, `$67`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
