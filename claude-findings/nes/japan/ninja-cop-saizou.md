# Ninja Cop Saizou (J)

Ninja Cop Saizou (Japan).nes

- MD5: 9e6fe39e4e2c54c6bb20df2ebbe8565f
- SHA1: 503750c2accb50790767d2c82295940947afa49b
- SHA256: 090821ddd6526b307d4adc6fe5153535baf23c39ed5195160e1d67be02dca288

## Secrets

### Invincible

1. Switch on. A ninja appears on a black screen, before the title.
2. At once press **B, B, Select, A, Up, Select, Right, Start**. Do not wait too long between the buttons; the screen goes on by itself.
3. The word **MUTEKI** ("invincible") appears.
4. In the game hits still empty the LIFE bar, but you do not die when it is empty.

Confirmed: tried in the emulator. We do not know what happens when you fall into a hole.

### Stage passwords

There is no password screen. When the title shows PUSH START BUTTON, press one of these rows, one button at a time. **Start** at the end belongs to it. The story plays first, then the stage (ROUND) begins.

| Starts at | Press |
|---|---|
| stage 1 | **Down, Up, Down, Up, B, A, Down, B, Start** |
| stage 2 | **A, B, A, A, A, Up, Down, B, Start** |
| stage 3 | **Select, A, B, B, A, Select, Down, Up, Start** |
| stage 4 | **Right, Right, Down, Down, Up, Up, B, Select, Start** |
| stage 5 | **Down, Right, Left, B, A, B, Select, Select, Start** |
| stage 6 | **Up, Left, Left, Right, B, Select, A, Select, Start** |
| the boss of stage 1 | **A, B, A, Select, Select, Select, Right, Up, Start** |

Confirmed: tried in the emulator. All seven were accepted. The stage itself was seen for stages 1, 2, 4 and 6 and for the boss of stage 1. After the last code the later stages should begin at their boss too; this comes from reading the game's code.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $8173, RESET $FFD0, IRQ $FFD8.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: the controllers are read at bank 6 $81EF. new `$3E`, held `$31`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Secret 1: invincible

On the black screen with the ninja, right after switching on, press **B, B, Select, A, Up, Select, Right, Start** (bank 0 $8AEE, table $8B4C). The word **MUTEKI** (Japanese for "invincible") appears and bit 0 of `$39` is set.
Do not wait too long between the presses, the screen goes on by itself.

### Secret 2: passwords

Bank 1 $B446 compares nine presses with seven fixed passwords ($B487):

| Buttons | `$054A` (stage) | `$4A` |
|---|---|---|
| Down, Up, Down, Up, B, A, Down, B, Start | 0 | 0 |
| A, B, A, A, A, Up, Down, B, Start | 1 | 0 |
| Select, A, B, B, A, Select, Down, Up, Start | 2 | 0 |
| Right, Right, Down, Down, Up, Up, B, Select, Start | 3 | 0 |
| Down, Right, Left, B, A, B, Select, Select, Start | 4 | 0 |
| Up, Left, Left, Right, B, Select, A, Select, Start | 5 | 0 |
| A, B, A, Select, Select, Select, Right, Up, Start | 0 | $80 |

The presses are recorded while the title is shown ($F4D4) and checked when Start is pressed ($F446).
The last one starts at the first stage with bit 7 of `$4A` set. At the start of every stage bank 0 $91D7 tests this bit and then sends the player straight to the boss ($92D1).

Seen in MesenCE (26 December 2026): right after switching on a ninja stands on a black screen; the code pressed there about one second after power-on shows MUTEKI and sets bit 0 of `$39`. The same buttons on the ROUND 1 screen do nothing. In stage 1 an enemy then hit the hero until LIFE was empty and went on for more than 1000 frames; the 2 lives stayed. Without the code the same enemy cost a life.

Seen in MesenCE (26 December 2026): stage passwords, typed on the title screen. All seven give the values in the table. ROUND 1, 2, 4 and 6 and those stages came for four of them. With the last one, ROUND 1 begins at once with a big boss. The made-up row A, B, A, A, A, Up, Down, A, Start gives `$054A` = 0 and the normal stage 1.
