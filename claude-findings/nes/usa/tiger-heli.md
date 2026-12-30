# Tiger-Heli (U)

Tiger-Heli (USA).nes

- MD5: be73f5f4261c6d24ad9bdf71aa81034e
- SHA1: f28cbc01faac6af383eecca72e8d759628386bd6
- SHA256: 9d8f8976f71e9d2250192117a19da4f828d948be9306511776274808ae8d370b

## Secrets

### Continue

1. When the game is over, hold **A + B** on controller 1 until the game over screen ends.
2. The next game starts at once, at the stage you had reached. The score and the lives start over.

In a game for two players it is also controller 1.

Confirmed: tried in the emulator. (The stage and the last life were set there by hand.)

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $80A9, RESET $8004, IRQ $8004

Status: **from code; the continue was run in MesenCE.**

Pad routine: $81ED. Held $4C (controller 1) and $4E (controller 2).
Bits: A 80, B 40, Select 20, Start 10, Up 08, Down 04, Left 02, Right 01.

### Secret: continue after game over

When the game is over, hold **A + B** on controller 1 until the game over screen ends. You start again from the stage you had reached, instead of going back to the title.

The check is $B73C. If both buttons are down it sets $E9 to $FF and jumps back to the start of the game. That start normally clears the stage number $0521, but skips this when $E9 is not 0 ($B6FA). The score and lives start over. The two-player game ends in the same place, and also looks at controller 1 only.

Seen in MesenCE: with A + B held the next game starts at once, in the later area I had set by hand (`$0521` = 2). Without the buttons the title
comes back and a new game starts over the water at the beginning. The helicopters were also set to 0 by hand.

### Other checks

| Address | Buttons | What it does |
|---|---|---|
| bank 1 $EDE1 | Select | 1 or 2 players |
| bank 1 $EE13 | Start | starts the game |
| bank 1 $C273-$C28B | Start | pause |
