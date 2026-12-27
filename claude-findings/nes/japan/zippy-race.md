# Zippy Race (J)

Zippy Race (Japan).nes

- MD5: 919d050851fcab93143844a287b8bb4c
- SHA1: ed7fe2ed7b722f6e5d4fc2330ff57d213302b1f8
- SHA256: 025ccab9a6bbdb653eb46a314ef01fda5f88abb646d7297f882011c733d5d489

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 0, 1x16K PRG, 1x8K CHR. NMI $855F, RESET $8000, IRQ $85DD.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $C460. Buttons in `$83`, `$84`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
