# Legendary Wings (U)

Legendary Wings (USA).nes

- MD5: 7fddfd4a58335f17dccf86209077c885
- SHA1: a87cc03208de69a69d67c59a8b1926e03b3fd598
- SHA256: 417576acd75aa2768e3a3bf45e9c6afefeda8ac3d4060b4a7e911e84bfab811b

## Secrets

### Pause without the status screen

1. During play hold **Select** and press **Start**.
2. The game pauses, but the picture stays. With Start alone another screen covers it.

Confirmed: tried in the emulator.

### Leftover

Endless lives and a stage select of the developers are still in the game, but they do not work any more. Tried in the emulator: A + B + Up on controller 2 with Start on the title screen has no effect.

## Technical details

Mapper 2, 8x16K PRG, CHR RAM. NMI $C19D, RESET $C100.

Status: **from code; the title screen code that does nothing was run in MesenCE.**

Pad routine: $C31E. `$20`/`$21` held, `$22`/`$23` new.
A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Small secret: pause without the status screen

Hold **Select** and press **Start** during play ($C2AB). The game pauses, but the picture stays. With Start alone, the pause
draws another screen over it.

### Leftover: endless lives and stage select, both disconnected

`$FF` is a cheat flag. If it is not 0, dying does not take a life ($B196), and with bit 7 set the same holds in the other
kind of stage (bank 6 $92C5). With bit 6 set, one of the collision checks is skipped (bank 3 $80DA).

- **Title screen:** if you hold exactly A + B + Up on controller 2 when you press Start, the game does set `$FF` to $80
  ($875B). But the code right after the title sets it back to 0 ($8945) before the stage begins. So **the code does nothing**.
- Bank 6 $894A is a stage select (B changes the stage from 1 to 5, Start begins). Nothing calls it.
- Bank 6 $8983 sets the same flag from controller 2 (B, or A + Right). Nothing calls it either.

In the demo the game sets `$FF` itself.

Seen in MesenCE: with A + B + Up on controller 2 and Start, `$FF` becomes $80 and is 0 again one second later. The code does nothing.

### Other checks

| Where | Buttons | What it does |
|---|---|---|
| Bank 6 $8752 | Select, Start | title |
| Bank 6 $8280 | Select, Start | continue screen |
| Bank 3 $AD08 | Start | skip scenes |

### Reset

No button check and no Reset counter.

Seen in MesenCE (26 December 2026): with Select + Start the picture stays. Start alone shows the score and hides the player.
