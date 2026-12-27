# Super Jeopardy! (U)

Super Jeopardy! (USA).nes

- MD5: fc67c207615e35c5a857ae154f87ec1e
- SHA1: 263f93d6f2046021901944f23ffef4766356c64e
- SHA256: ed74b17caa1270a5f5d0d78371b458968d2ba159613afc3b046355b8d2f2ab76

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C4A2, RESET $FFF0, IRQ $FFF0.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $F0E7. Buttons in `$0741`, `$0746`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
