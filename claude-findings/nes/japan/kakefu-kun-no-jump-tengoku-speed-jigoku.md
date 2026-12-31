# Kakefu-kun no Jump Tengoku - Speed Jigoku (J)

Kakefu-kun no Jump Tengoku - Speed Jigoku (Japan).nes

- MD5: f54385b856ef353f3fa6de978940b821
- SHA1: 9fe3e158759db6b3f6fef4e1266b4adc9c126099
- SHA256: 43aa48467fe613ad3a8584b1940f5aaaab66486e7152b66382964313a4583244

## Secrets

None found. A script searched the game's code for unusual button checks, and the places that it found were read. The rest of the code was not read, so there may still be a secret. Nothing was tried in the emulator.

The program still holds a stage select screen with 22 places, but no code that leads to it was found.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C154, RESET $C000, IRQ $C154.

Status: **the unusual button checks that the script found were read in the code; no secret found.** Nothing was run.

Buttons: `$C9` new, `$C7` held. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

Bank 2 $9F00 is a complete screen that chooses one of 22 places (`$0F`: A + 1, B - 1, Start ends; tables at $9FA0 and $9FCC). No jump to it was found. The bytes read are the same in Kid Kool and Kakefu-kun.
