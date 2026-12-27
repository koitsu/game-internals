# Challenger (J)

Challenger (Japan).nes

- MD5: 365e2dff439f5250ad6e733031cedd9f
- SHA1: 05618355ac5c3094be3d072d0ef56ba74657a9b1
- SHA256: deaf33683f93a75a1f44846d96e6d8e2a1bc5d150196c3ba8b1188fe98712063

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 0, 2x16K PRG, 1x8K CHR. NMI $8004, RESET $8000, IRQ $8003.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $80EA. Buttons in `$10`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
