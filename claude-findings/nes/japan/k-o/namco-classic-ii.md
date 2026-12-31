# Namco Classic II (J)

Namco Classic II (Japan).nes

- MD5: a3d3d345280ff9f57ac028bb0314e63e
- SHA1: 0c6fca3a305bffc5e10ba0ed3ef2e6302472e066
- SHA256: 96033356847e63132f28fce77bf5166088b1370a068e4255d9d586947a6fc73a

## Secrets

### Play the hole again

When the golfer stands at the ball, before you swing, press **A + B + Select** at the same moment. The hole starts again from the first shot, and the shots that you already made do not count.

Confirmed: tried in the emulator. It worked in the practice game (れんしゅう) and in a real round of stroke play (ラウンドプレイ): there shot 3 became shot 1. The wind can be different after it.

## Technical details

Mapper 19, 16x16K PRG, 32x8K CHR. NMI $FCFC, RESET $F4A3, IRQ $FFA4.

Status: **read in the code; tried in MesenCE.**

Buttons: `$16` held, `$17` the ones before. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Code

- Bank 15 $E464: when Select is new, `$83` is 0, bit 0 of `$3C` is 1 and `$45` is 0, the game compares `$16` with 07 (A + B + Select). If it is the same, `$3C` = $CB.
- $F808 sees $CB and jumps to $F619, the start of a hole.

### Seen in MesenCE

Seen in MesenCE (31 December 2026): in a round for one player, A + B + Select at the third shot changed `$3C` from 01 to 00, and the hole began again. A + Select did nothing. `$83` and `$45` were 0 in the round. By the code ($E48A) the player has no control at all while `$83` is not 0, so this condition does not get in the way.
