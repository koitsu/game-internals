# NARC (U)

NARC (USA).nes

- MD5: 50b8a833b33731e81b848db96607217a
- SHA1: faa91c6dd76507338e6b050b8cb7882f6c145279
- SHA256: 7503a02b2acc73d31921d70d7e70552b45e6fa2a438a275ca75ca468ede5e55d

## Secrets

### Continues

Normally there are none in this game.

1. On the title screen, on controller 1, hold **A + B + Select + Up**, and nothing else.
2. Press **Start**. Each player now has 2 continues.
3. When you have no lives left, TO CONTINUE and a countdown from 9 appear. Press **Start** before it ends, and no other button.

It stays on for later games. To switch it off, hold **A + B + Up** and press **Start** on the title screen, or press Reset.

Confirmed in the emulator: the code brings the countdown. The number of continues and switching it off come from reading the game's code.

## Technical details

Mapper 7, 8x16K PRG, 8K CHR RAM. NMI $8177, RESET $FFED, IRQ $8668.

Status: **from code; the title screen code was run in MesenCE.**

Pad routine: 16K bank 1 $8F9B. `$15` / `$16` controllers 1 and 2 held.
A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: continues

Normally there are none: when your lives are gone, GAME OVER appears. A combination on the title screen turns them on.

On the title screen, on controller 1:

| Buttons | Effect |
|---|---|
| hold **A + B + Select + Up**, then press **Start** | starts the game with **2 continues for each player** |
| hold **A + B + Up**, then press **Start** | starts the game with continues switched off again |
| **Start** alone | starts the game and leaves the setting as it was |

With continues on, "TO CONTINUE" and a countdown from 9 appear when a player has no lives left. Pressing **Start**, and no other button, before it runs out gives
that player new lives.

How it works: $821C compares the held buttons with $F8 and $D8 and puts 2 or 0 into `$0657`. That number is 0 after power-on or Reset. When a player is out of lives, $A23A
shows GAME OVER unless it is 2. The continues left are in `$0310` and `$0311`, which begin at 2.

The buttons have to match exactly, so no other direction may be held.

Seen in MesenCE: after the last life the countdown with PRESS START TO PLAY appears. Without the code the list of best scores comes instead.

### Other checks

| Where | Buttons | What for |
|---|---|---|
| bank 1 $9BA1 | controller 2 Start | second player joins |
| bank 6 $9140 | Start | pause |
| bank 0 $8C35 to $8D61, bank 5 $A680 | D-pad, A, B | play |
| bank 5 $A7CE | D-pad | moving a sight |

### Reset

No button is read there. All variables are cleared.
