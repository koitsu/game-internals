# Top Gun - The Second Mission (U)

Top Gun - The Second Mission (USA).nes

- MD5: 90a362efeeb5f4fb60e440148dc7eb1c
- SHA1: 28ec84745e939c7722ded1ff84f72a03af5e5e1b
- SHA256: 99a4eb6cc3fb2f26de3d1b8b49d2936e76b46e4a8ef5da93f61f657a5188000e

## Secrets

### More bonus planes

1. On the title screen press **Up, Up, Down, Down, Left, Right, Left, Right, B, A** on **controller 2**. A sound plays.
2. Start the game. The bonus for a high score, which comes once, now gives you 3 extra planes instead of 1.

Confirmed: tried in the emulator. (The score was set there by hand, just below the limit.)

### Leftover

Two cheats of the makers (your plane cannot be shot down, and a stage select) are still in the game, but they are switched off.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $E8EF, RESET $E87A, IRQ $03E9

Status: **from code; the title screen code was run in MesenCE.**

Pad routine: bank 7 $EA42. New $40/$41 and $F5/$F6, held $42/$43 and $F7/$F8.
Bits: A 80, B 40, Select 20, Start 10, Up 08, Down 04, Left 02, Right 01.

### Secret: Konami code on controller 2

On the title screen, press on **controller 2**:

**Up, Up, Down, Down, Left, Right, Left, Right, B, A**

A sound confirms it. The bonus for a high score then gives 3 extra planes instead of 1.

- The check is bank 4 $B550, with the list at $B545. It sets bit 7 of $03F6.
- The bonus is given once, at $E84C, when the score reaches a limit. It adds 1 to $45, and 2 more if the bit is set.

Seen in MesenCE: at the bonus the planes go from 3 to 6 with the code and from 3 to 4 without it. I set the score just below the limit by hand and then
shot down an enemy. The limit is 200 in the game's own score count (`$03FA`).

### Leftover: two cheats switched off

Right before that routine, bank 4 $B520 is a second one for controller 1: holding A or B while pressing Start on the title.

- **A** would set bit 0 of $03F6: your plane is not shot down ($8BA7 in bank 5).
- **B** would set bit 1: a stage select ($FE0F in bank 7).

The title still calls it ($EDD5), but the call goes to $B51F, where a "return" was put in front of the code. So it never runs. The effects themselves are still in the game.

### Other checks

| Address | Buttons | What it does |
|---|---|---|
| bank 1 $847A, $8493 | Select, Start | title |
| bank 1 $8504-$8551 | D-pad, Select, Start | settings, such as reversed Up and Down |
| $F7D0 | Select | switches $F0, a second kind of pause used only when $51 is set |
| bank 1 $A4EC | Up, Down, A | menus |
