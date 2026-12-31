# Harlem Globetrotters (U)

Harlem Globetrotters (USA).nes

- MD5: 290b95b93b196303c4af542a3768007d
- SHA1: abe84d80cacfbb127a2a9deeaae96ae26c87f345
- SHA256: 5fb0fa8b06472c882ad7dbd6f0635b9dbd2ca57ceb93613359aa44d9fdb6f8b0

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C7AF, RESET $BFC5, IRQ $C729.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 5 $96B4, bank 7 $F0CA. Buttons in `$32`, `$05B3`, `$33`, `$34`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

5:$96A3 reads 24 bits from both controllers when the game starts. The last eight must be 10 and 20: this is the signature of the four-player adapter, not a pair of buttons (in MesenCE the values were there with nothing held). `$05B2` then allows the questions how many players are on each team.
