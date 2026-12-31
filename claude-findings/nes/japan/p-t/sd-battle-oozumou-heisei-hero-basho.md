# SD Battle Oozumou - Heisei Hero Basho (J)

SD Battle Oozumou - Heisei Hero Basho (Japan).nes

- MD5: b8d7512be7057df40d1c27f11839c236
- SHA1: 624727a9d94bfca50257d9543a28052a1bb937ab
- SHA256: e2916275b43d2301c64ab35bf6694aac35402bb8570e7386b32537c2f1d1739f

## Secrets

### Throw things at the opponent at any time

1. Wait until the logo is gone and the title is there. You have about 10 seconds.
2. Press **Up, Left, Down, Right, B, A, A, B** as the first eight buttons, then **Start**. Select is not counted.
3. A second menu comes. Leave it on the **first choice** and confirm.

In a fight, get away from the opponent and press **B**. Player 1 throws something at him. Normally this works only when your energy is low (below 9 of 20).

Confirmed: tried in the emulator.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $E282, RESET $E000, IRQ $E004.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: the controllers are read at bank 7 $E2DB. new `$3D`, held `$31`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Secret: a special move without its condition

On the title screen press **Up, Left, Down, Right, B, A, A, B** as the first eight presses, then **Start** (bank 5 $B39C and $8B0D, table $ABC2). `$0735` = 1.
In a fight one action of player 1 is then allowed even when `$03D0` is 9 or more ($A02F). Without the code that value forbids it. It is a throw from a distance, see the end.

Select may be used in between, it is not counted.

Tried in MesenCE (26 December 2026) without success: entered on the title at three different moments, `$0735` stayed 0.

### Read again

- The title loop is bank 5 $B355-$B3B0, 600 frames long (`$0635`/`$0636` = $0258). When it runs out, the demo comes and `$072C` is cleared. The first eight new presses go to `$072D` and the following places; `$072C` must be exactly 8.
- After Start the menu at $B55D follows (`$0679`, Select changes it). Only when it is confirmed with `$0679` = 0 does $8B0D compare the list and set `$0735` = 1. The earlier try looked at `$0735` too early or not on this menu.
- The list 10 40 20 80 02 01 01 02 is at $8BC2 in the bank ($ABC2 when it runs). The move is at $A010-$A050.

To test: code, Start, second menu on the first choice, confirm: `$072C` = 8, `$0735` = 1.

Seen in MesenCE (26 December 2026): eight buttons 900 frames after power-on, Start, Start: `$072C` = 8, `$0735` = 1, then the name screen. The move in a fight was not tried.

Seen in MesenCE (26 December 2026): the first fight, the two wrestlers put apart by hand (`$032C` = $20, `$032D` = $A0), energy `$03D0` = 19. With the code bit 0 of `$0639` was set, and B made the wrestler throw a small object at the other one ($DEB6 ran). With `$0735` = 0 the bit stayed 0 and B did nothing of this kind. The condition: the distance must be $38 (56) or more ($A040), and without the code `$03D0` must be below 9.
