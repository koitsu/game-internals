# WWF WrestleMania - Challenge (J)

WWF WrestleMania - Challenge (Japan).nes

- MD5: bc5a276429d3d67eceb33892f3700e53
- SHA1: 50edd95b48b5cb2ab25343fcdcb4fe90b4d36cc2
- SHA256: eff845222700ec873d7936579b320d7f348f111b0d97a996b1c69961b40c08d3

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C000, RESET $FFB5, IRQ $C018.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C298. Buttons in `$03DE`, `$03E4`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
