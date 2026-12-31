# Spot (J)

Spot (Japan).nes

- MD5: 46c1f468d355f4d3499b8f72ca7c4fc7
- SHA1: e01b5ba1d79f7de0e77b025295a8486a3d4df144
- SHA256: b7c9fc15595c08190089d2bd1023df7b7ab1266e20a4e29e723faea0cc6e3872

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

Mapper 1, 8x16K PRG, no CHR ROM. NMI $D482, RESET $C000, IRQ $D480.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Buttons: `$01` to `$06` by controller. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

Bank 7 $FE8C looks at the third byte of the controller ports, `$08` to `$0B`. This finds a Four Score or a Famicom adapter for four players; it is no code. The compared rows of 20 bytes are places on the board.
