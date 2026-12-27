# Desert Commander (U)

Desert Commander (USA).nes

- MD5: c1b2e3bdc4d2fb2f1ddef25b38abb65c
- SHA1: 33e64e8a112f065556dc1b579507e5e7e34b3d92
- SHA256: 195339dddde367a67a62d3a0e5b2e8219fba66148c47e0b2423c47c5d57bf12c

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $E8E9, RESET $FFED, IRQ $F74E.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $F788. Buttons in `$F5`, `$1C`, `$10`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
