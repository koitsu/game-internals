# Kaiketsu Yancha Maru (J)

Kaiketsu Yancha Maru (Japan).nes

- MD5: 09edc00a5cca82c029984efeeda95896
- SHA1: 06fa9e97fa1c7bccea072d7b442cc40a2acc28ca
- SHA256: a15fb4bc491f65b4ea23cdedde3c93a6192c5e0db548e7d547cbab353c805b61

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 97, 16x16K PRG, no CHR ROM. NMI $8020, RESET $8026, IRQ $8026.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 8 $ABE9, bank 15 $D0D2. Buttons in `$57`, `$0408`, `$040E`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

A script looked at all uses of the button variables; a person read the first 24 or so and the unusual ones. They are ordinary: menus, movement, pause or leaving a screen.
