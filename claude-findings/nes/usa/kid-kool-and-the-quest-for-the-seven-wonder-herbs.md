# Kid Kool and the Quest for the Seven Wonder Herbs (U)

Kid Kool and the Quest for the Seven Wonder Herbs (USA).nes

- MD5: 28e477d198c238a4395a08df044bd4eb
- SHA1: e8ec291946d01260f877ca3308020391194b7600
- SHA256: c6ae2f280fadbdf4c1aa933208d0b0cb83723d6eec3cd041694da9f86c51d166

## Secrets

None found. A script searched the game's code for unusual button checks, and the places that it found were read. The rest of the code was not read, so there may still be a secret. Nothing was tried in the emulator.

The program still holds a stage select screen with 22 places, but no code that leads to it was found.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C154, RESET $C000, IRQ $C154.

Status: **the unusual button checks that the script found were read in the code; no secret found.** Nothing was run.

Buttons: `$C9` new, `$C7` held. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

Bank 2 $9F00 is a complete screen that chooses one of 22 places (`$0F`: A + 1, B - 1, Start ends; tables at $9FA0 and $9FCC). No jump to it was found. The bytes read are the same in Kid Kool and Kakefu-kun.
