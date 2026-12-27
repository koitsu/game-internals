# Bird Week (J)

Bird Week (Japan).nes

- MD5: 996b48e317b2824ec8c36850c40e04e3
- SHA1: 733bc20f6e1419e22ae78f373fe20f8db83104b0
- SHA256: 294f8a696924a966489eacf50cf8632017d60065d75584b7d9a50a3004736a4e

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 185, 1x16K PRG, 1x8K CHR. NMI $FD8A, RESET $FD27, IRQ $FD27.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $FEAE. Buttons in `$0A`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
