# Shikinjou (J)

Shikinjou (Japan).nes

- MD5: d2b173c03655258aa42919374d699240
- SHA1: 46bc15e30d2ac5a9333b7fab85669d1c33f2e711
- SHA256: 8656ef0a7bd47705a8a31ac003e7c0f01be75c2dd2a26779bb1e72ddd98eec79

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 1, 8x16K PRG, no CHR ROM. NMI $C006, RESET $FFB0, IRQ $C003.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 7 $D3A5. Buttons in `$8E`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The list of all tests of the button variables was looked through and nothing odd was seen. What each of them does in the game was not looked up.
