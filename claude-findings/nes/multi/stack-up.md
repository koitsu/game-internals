# Stack-Up (World)

Stack-Up (World).nes

- MD5: bf26db3d933a5aee478ae40a7e5fa999
- SHA1: 93fe36d485636210f8fddfbab5d157193acfb86f
- SHA256: f47492c8991587091c1d1e2e6732bfdfa80e41de02b2f3f0a1da9415d90fdf1f

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 0, 2x16K PRG, 1x8K CHR. NMI $81AD, RESET $8100, IRQ $81E6.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $83CB. Buttons in `$1A`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
