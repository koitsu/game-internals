# Honoo no Toukyuuji - Dodge Danpei 2 (J)

Honoo no Toukyuuji - Dodge Danpei 2 (Japan).nes

- MD5: 56ab159c03869ae06f1439497d97092c
- SHA1: c8132a722875937dd7c49ccf76ec4c2eb9a123bf
- SHA256: 8bad67c4a77703f2b00d41eeece1457c5249a23e3090ceba2682a2721d67ad7d

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 69, 16x16K PRG, 32x8K CHR. NMI $F645, RESET $F536, IRQ $F816.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 2 $9D85, bank 3 $97E8. Buttons in `$F5`, `$F7`, `$11`, `$F8`, `$26`, `$040E`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

A script looked at all uses of the button variables; a person read the first 24 or so and the unusual ones. They are ordinary: menus, movement, pause or leaving a screen.
