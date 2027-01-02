# Mizushima Shinji no Daikoushien (J)

Mizushima Shinji no Daikoushien (Japan).nes

- MD5: 00ecdb10911900b3cedbf77a14fc3c4a
- SHA1: e692b7d11b908a5a71a5fb28713002ff1e9f83b6
- SHA256: f480e33ec3a131a64ee58864e2d117401d629e7d85814ebbff65c689146fe757

## Secrets

None found. The button tests were read in the code. Nothing was tried in the emulator.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $E86B, RESET $FFD8, IRQ $E889.

Status: **read in the code; no secret found.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line. Nothing was run.

Pad routine: bank 15 $F172. New buttons in `$0A` and `$0B`, held ones in `$0C` and `$0D`. `$32` to `$35` are copies, sorted by team.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The uses are ordinary: menus, throwing, batting, running and the pause.

Left over: a sound test at bank 15 $C60F. The buttons in `$35` change the number in `$03C4` (Right and Left by 1, Down and Up by 16), A plays it, and the number is drawn on the screen. No call and no jump to it was found, and the code before it jumps away at $C60C, so it cannot be used.
