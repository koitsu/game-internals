# Mappy (J)

Mappy (Japan).nes

- MD5: 9b805ec23480a676dc6538b5a927d7cd
- SHA1: b808a6a7aee80097406c5fba7867018b7748d36e
- SHA256: 55c329a225849af40c4b839ff59ea977f640124e4df08c467131126d483e6725

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 0, 1x16K PRG, 1x8K CHR. NMI $C2EF, RESET $C031, IRQ $C304.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 0 $C24B. Buttons in `$10`, `$11`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

A script looked at all uses of the button variables; a person read the first 24 or so and the unusual ones. They are ordinary: menus, movement, pause or leaving a screen.
