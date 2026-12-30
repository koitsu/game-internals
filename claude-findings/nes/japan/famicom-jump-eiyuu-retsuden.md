# Famicom Jump - Eiyuu Retsuden (J)

Famicom Jump - Eiyuu Retsuden (Japan).nes

- MD5: 8d8f6600197f0f4e9f92c5ef72ec9b9d
- SHA1: fc99b28e592abd17af7d9f4cc0a5f0f12442888b
- SHA256: 976e9b665a274b05ad7fb3d179226ea9b8ab1f584a8f08c21ede1e716c617dc1

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

Mapper 16, 16x16K PRG, 16x8K CHR. NMI $C30C, RESET $C259, IRQ $C3B0.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Buttons: `$60`/`$61` held, `$62`/`$63` new. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

All button uses that were found are ordinary. One scene uses the microphone: a noise sets a counter back, and the scene goes on after some silence (bank 3 $A6BD). Which scene it is was not followed. Leftovers: tests of controller 2 that are switched off.
