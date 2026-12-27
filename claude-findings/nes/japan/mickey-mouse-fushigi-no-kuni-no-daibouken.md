# Mickey Mouse - Fushigi no Kuni no Daibouken (J)

Mickey Mouse - Fushigi no Kuni no Daibouken (Japan).nes

- MD5: 7e3a664caa9786fee2a05a2f2d396177
- SHA1: 4c25c0b3ae4d4bde0b7b72ff7b084592227b60fe
- SHA256: cb048cb34ff75ad0884d7e096162be332282d9aba21aa80ad2619054de88d3bd

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $8003, RESET $8000, IRQ $8060.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $8037. Buttons in `$57`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
