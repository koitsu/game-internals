# Wit's (J)

Wit's (Japan).nes

- MD5: 0278c3118348526765965ed951d2266f
- SHA1: 77c4de4d3681cea01194525ae7706cb63177b39b
- SHA256: 34352cb9090fd00d1d677308dd3adbdfd4e76622de21bb48dffbffe19df9f195

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C07A, RESET $C000, IRQ $C079.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Buttons: `$1E`/`$1F` new. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The odd tests at $FE6A are no button code: after the 8 buttons of each controller and those of players 3 and 4, the game reads 8 more bits and compares them with 10 and 20. That is how an adapter for four players tells that it is there.
