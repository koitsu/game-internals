# Capcom Barcelona '92 (J)

Capcom Barcelona '92 (Japan).nes

- MD5: a17eef159c7a743deaeac453eb09ba4c
- SHA1: 8a17081f0a9b31f70f4046b00e9f2444ce68c72a
- SHA256: f87747ac697d34f6742783849c3acd650f919916c1af00a0690889128e84824a

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $C0F8, RESET $FFD8, IRQ $C1F9.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Buttons: `$85`/`$86` held, `$89`/`$8A` new, copies in `$6E5A`-`$6E5D`. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

All uses of the button variables that were found are ordinary: menus, movement, pause or leaving a screen.
