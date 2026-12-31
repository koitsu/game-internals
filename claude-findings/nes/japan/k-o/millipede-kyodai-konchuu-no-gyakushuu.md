# Millipede - Kyodai Konchuu no Gyakushuu (J)

Millipede - Kyodai Konchuu no Gyakushuu (Japan).nes

- MD5: d9af87d289bd1210824e8e4bba933db3
- SHA1: e978ba5dc26a38dfcbc4d9301954717a888573f4
- SHA256: d54ca5f1b76587c54470e1390ba713db4eb912571ec2584c3438a31a0d612d18

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

Mapper 0, 1x16K PRG, 1x8K CHR. NMI $C7EB, RESET $C735, IRQ $FFF0.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 0 $F08F. Buttons in `$74`, `$00`, `$0A`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

All uses of the button variables that were found are ordinary: menus, movement, pause or leaving a screen.
