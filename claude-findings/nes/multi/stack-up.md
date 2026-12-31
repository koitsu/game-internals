# Stack-Up (World)

Stack-Up (World).nes

- MD5: bf26db3d933a5aee478ae40a7e5fa999
- SHA1: 93fe36d485636210f8fddfbab5d157193acfb86f
- SHA256: f47492c8991587091c1d1e2e6732bfdfa80e41de02b2f3f0a1da9415d90fdf1f

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 0, 2x16K PRG, 1x8K CHR. NMI $81AD, RESET $8100, IRQ $81E6.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 0 $83CB. Buttons in `$1A`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The list of all tests of the button variables was looked through and nothing odd was seen. What each of them does in the game was not looked up. They are menus, starting and pausing.
