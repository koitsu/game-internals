# Bases Loaded II - Second Season (U)

Bases Loaded II - Second Season (USA).nes

- MD5: 7987d3624a51c4707b1dcb4a1eb2b2f3
- SHA1: f85894afb9e64ca3017f65c5502d488e78e82fca
- SHA256: 8fb48d4be73928a5bba48b5ef3a937417a7935f3bb7c0a74b124bd0c08fc1527

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

Mapper 1, 16x16K PRG, 16x8K CHR. NMI $85F0, RESET $8001, IRQ $8694.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Buttons: `$55`/`$58` held, `$57`/`$5A` previous, `$56`/`$59` new, `$5B`-`$5E` batting and fielding. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

All uses are ordinary. Leftover: a button test at bank 0 $8771 that is switched off (`and #$00`).
