# Double Dragon (U)

Double Dragon (USA).nes

- MD5: 3d04d732c9f6940e43de656cb75e2786
- SHA1: 4315f8c3338367efca0adf695f1003e67cadb5dc
- SHA256: 0fb38127f0df4345d91895e3ea582ac07907671090da798f6f465fa570041e4d

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

Pressing **Reset** skips the opening screens and goes straight to the title menu. That is all it does.

## Technical details

Mapper 1, PRG 8x16K, CHR 16x8K. NMI $FF16, RESET $FFE8 (-> $FF3D), IRQ $E165. Last bank fixed at $C000.

Status: **from code, not yet run.**

### Result: no secret codes found

Pad routine $FD3D: new `$F5`/`$F6`, held `$F7`/`$F8` (pad 1 / pad 2; standard + expansion bit).
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

| Address | Check | Use |
|---|---|---|
| $E2C9 / $E311 | Select / Start | title menu: next of 4 options (`$0527`, wraps) / choose (table $E34E) |
| $E3D0 / $E429 | directions / A, B | selection screen in the second game mode: 6 choices |
| $E58E | Start | pause (`$48`); not in the demo |
| $E0DA | Select | screens without play: back to the title |
| $E11E | Select | demo only (`$33`=0): back to the title |
| bank 6 $A723 | directions, A, B | play, copied to `$0408` (direction), `$0410` (held A/B), `$040E` (new A/B) |
| bank 6 $AC50, $B39D | A+B together | play: a separate move |

Every caller of the pad routine was read ($E0D7, $E2C6, $E3CD, $E586, $E841). None compares input with a stored
sequence, counts presses, or tests an unusual combination. The menu options are all visible on screen.

### Reset

$FF3D checks a signature: `$0102` = $35 with `$0103` = $AC or $53 means the console was already on.
RAM $01-$F8 is then kept, and $E1A1 skips the opening screens and goes straight to the title menu ($E21A).
The value does not count presses, so a second Reset does the same as the first.
