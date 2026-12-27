# Mickey's Adventure in Numberland (U)

Mickey's Adventure in Numberland (USA).nes

- MD5: 68e9b8fe724e50db7747683758abc936
- SHA1: 666a2495993bf2fae4ab0ff399e2c53ed6fd8728
- SHA256: 97d449fbc8c88a2eeeeb3a32dfa7cdaa670610965145f551ce0a31e8ee233ab1

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $E091, RESET $E000, IRQ $E08E.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $ECCF. Buttons in `$0389`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
