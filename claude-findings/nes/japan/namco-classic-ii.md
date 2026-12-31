# Namco Classic II (J)

Namco Classic II (Japan).nes

- MD5: a3d3d345280ff9f57ac028bb0314e63e
- SHA1: 0c6fca3a305bffc5e10ba0ed3ef2e6302472e066
- SHA256: 96033356847e63132f28fce77bf5166088b1370a068e4255d9d586947a6fc73a

## Secrets

### Play the hole again

When the golfer stands at the ball, before you swing, press **A + B + Select** at the same moment. The hole starts again from the first shot, and the shots that you already made do not count.

Confirmed: tried in the emulator. Tried in the practice game (れんしゅう): shot 2 became shot 1. The other kinds of game have the same check, but there is a condition that can switch it off; what it stands for was not found out.

## Technical details

Mapper 19, 16x16K PRG, 32x8K CHR. NMI $FCFC, RESET $F4A3, IRQ $FFA4.

Status: **read in the code; tried in MesenCE.**

Buttons: `$16` held, `$17` the ones before. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Code

- Bank 15 $E464: when Select is new, `$83` is 0, bit 0 of `$3C` is 1 and `$45` is 0, the game compares `$16` with 07 (A + B + Select). If it is the same, `$3C` = $CB.
- $F808 sees $CB and jumps to $F619, the start of a hole.
