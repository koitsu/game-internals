# Short Order + Eggsplode! (U)

Short Order + Eggsplode! (USA).nes

- MD5: bada8b1e8483ac6293af91be331138a2
- SHA1: 197ebd6c2cd570272e81c13232eaa417c98315a3
- SHA256: 02edf1fdf1097641bf941c0aa93f06c13513c087cc3ea328a0e5c4a33b531b84

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 1, 4x16K PRG, 4x8K CHR. NMI $C4AF, RESET $FFB0, IRQ $C4EE.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 3 $C5BA, bank 3 $C632. Buttons in `$11`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

Buttons: `$1A` and `$11`; the game is played on the Power Pad, whose rows are read separately.
