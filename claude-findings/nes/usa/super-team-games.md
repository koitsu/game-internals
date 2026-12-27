# Super Team Games (U)

Super Team Games (USA).nes

- MD5: 3793a0e2084b127840a1f4402871ca4b
- SHA1: d1c000018d5f1bd781d1485e4a02df65e10d0314
- SHA256: 41cd68d0b19220dbd1ee69256b3e88c019e901fc35cada2222c52d4e6b5e5a84

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $FAA9, RESET $F977, IRQ $FFF0.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $903A. Buttons in `$0327`, `$0326`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
