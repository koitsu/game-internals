# Major League (J)

Major League (Japan).nes

- MD5: 302fe86f91678dcd76292b9d4c5238c5
- SHA1: 940ac20c70c597ba3aba9151b114fe10d612ae4c
- SHA256: ffe905a65cc8d128518722524caf79cd76ab58b07cdb266f366db7d46ac985dc

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 32, 8x16K PRG, 16x8K CHR. NMI $FD97, RESET $FD3E, IRQ $FD3E.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $FEBB. Buttons in `$0A`, `$0B`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
