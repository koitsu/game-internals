# Ballblazer (J)

Ballblazer (Japan).nes

- MD5: 2ff8c8ec53ac7f821d62bbfaed4705dd
- SHA1: e40e81626e7ae8638d44e4367188df7859861e36
- SHA256: 9a5bb89d6810840caf57b16df1b37f0e8825e15c4dcfdde35428a8c16f523dde

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $0109, RESET $C9F0, IRQ $F256.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Buttons: `$0400`/`$0401` and `$0580`/`$0581` held. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

All uses of the button variables that were found are ordinary: menus, movement, pause or leaving a screen.
