# World Games (U)

World Games (USA).nes

- MD5: 6642fa9afff4a31d4845eca9009f07ed
- SHA1: 6e12413fe1db428a741139930bb22796dcf1bbd0
- SHA256: 59d4e475832f5abb59ce74b3fa25973fa88a1069d40bc14a864a8be67a1b5a37

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 7, 8x16K PRG, no CHR ROM. NMI $07FD, RESET $FF00, IRQ $FFB4.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 1 $8021, bank 1 $9C65. Buttons in `$14`, `$17`, `$11`, `$13`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
