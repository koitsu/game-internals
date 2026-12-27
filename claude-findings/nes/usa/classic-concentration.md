# Classic Concentration (U)

Classic Concentration (USA).nes

- MD5: f810221f37ff3186806dc872495a83d6
- SHA1: 2cf2270d0a68b449bb61e2f6500a7357bc804b83
- SHA256: 37f6292f579356df4fd32a86bb7c755202da3febb66572c466e22bd925f58042

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C85D, RESET $C854, IRQ $C85C.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $D996. Buttons in `$3C`, `$3D`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
