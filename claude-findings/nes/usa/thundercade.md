# Thundercade (U)

Thundercade (USA).nes

- MD5: d0021853fecf564f366cb3490467689f
- SHA1: c62c26b77142f5ac25ff463b19751d71617299a8
- SHA256: 83c9e83933c88d079801b00253d3fc7e612e9806e2ae6257955b6d5c0783dfb2

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C0B1, RESET $C008, IRQ $C008.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C2AE. Buttons in `$43`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
