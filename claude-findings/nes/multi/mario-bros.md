# Mario Bros. (World)

Mario Bros. (World).nes

- MD5: 5d7bcc400a2fb5fa27346da345d3bb62
- SHA1: 314b6e46e814f955b52ac954f67dab849582fe77
- SHA256: a2a0aa437a735cd36ed29a8e7c5b3dfa10590c6203e893f1668c7995bad2b309

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 0, 1x16K PRG, 1x8K CHR. NMI $C07D, RESET $C000, IRQ $C000.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 0 $CCD6. Buttons in `$00`, `$18`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The list of all tests of the button variables was looked through and nothing odd was seen. What each of them does in the game was not looked up. They are menus, starting and pausing.
