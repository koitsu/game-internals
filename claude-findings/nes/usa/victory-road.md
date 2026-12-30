# Ikari Warriors II - Victory Road (U)

Ikari Warriors II - Victory Road (USA).nes

- MD5: be95baf77e7b656ab6ff6634c4e44d64
- SHA1: 8a4784068b0fff1b27f6b71f7a7902e6032dbdde
- SHA256: 89e90543ecefb313d43d795c5b46a89158ba613986b82ea8db1199069e4cd4f8

## Secrets

### Continue, or join in

1. When you are dead, wait until the death scene is over.
2. Press **A, B, B, A** on your own controller. Let go of each button before the next.
3. You come back at the same place with full energy. Your score and money are gone, and so are your weapons and items.

- If nobody is alive, you have about 5 seconds. If your partner still plays, there is no hurry.
- After a wrong button start again.
- You can do it as often as you like. Only at the final boss it works just three times.
- In a game for one player, **A, B, B, A** on controller 2 brings in the second player.

Confirmed: tried in the emulator. (The death, and the final boss, were set there by hand; the real final boss was not reached.)

## Technical details

Mapper 1 (MMC1), 16 x 16K PRG, CHR-RAM. Addresses are in the fixed bank (bank 15) unless noted.
Status: **from code; A B B A was run in MesenCE. The final boss limit was run too, but in the first area with a stand-in for the boss.** Joypad/Reset secrets only.

Buttons: `$41` / `$43` = held, P1 / P2 (`$C2F5`); copied to `$59` / `$5A` for gameplay
(`$D945`, and bank 13 `$BD80`).
A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.
Cooperative tasks, as in Ikari Warriors; `$C3AE` yields until the next tick (`$BE` = 3 frames
in play).

### 1. A B B A: continue, or join in

Code `$FE34-$FED7`, table `80 40 40 80` at `$FF23`. A player who is dead presses
**A, B, B, A** on their own controller.

Input rules (`$FE53-$FE77`):
- Release everything between presses. Input is sampled once per 3-frame tick, so each press and
  each gap must last at least 3 frames.
- Only A and B are compared (`AND #$C0`). A+B together, or a D-pad/Start/Select press without the
  right button, counts as wrong.
- A wrong press only restarts the sequence; there is no lockout.
- Presses during the death animation are not read. The wait starts after it (`$FC91`).

Effect:
- That player's score is cleared (`$FE7F`) and money goes to 0 (`$F8/$FA`).
- Energy is refilled to `$60` (`$FEC9`) and play resumes at the same place.
- Weapons and items were already reset at death (`$FBDB-$FC05`), so they do not come back.

Time limit: with nobody alive, `$CDC0-$CDD9` counts 100 ticks (about 5 seconds) and then the
game ends. While a partner is alive the count is held at 100, so there is no hurry.

**Final boss limit.** No limit applies in the rest of the game, but while object `$46` is on screen
each continue is counted in `$C8,x` (`$FE8E-$FEB1`). Three work; the fourth removes the player
for good. Continuing here also gives weapon 3 (`$06BF`). Object `$46` is the final boss: when it
dies it sets `$06FE` = `$80` (bank 12 `$A644`), which sends the main loop to the ending (`$CD3A`).

Seen in MesenCE, in the first area, not at the real boss: I made the check find object `$46` by hand each time A B B A was entered. Three continues
worked, the fourth did not, and GAME OVER followed. Without the object a fifth continue still worked. Weapon 3 was not confirmed: `$06BF` read 0
about a second after each continue.

**Joining a 1-player game.** In a 1-player game `$CCD6` marks player 2 as `$FF`, and `$F855` then
sends player 2's task straight to the same wait. So A B B A on **controller 2** brings in player 2;
`$FED5` sets 2-player mode (`$AD` = 1).

Seen in MesenCE: after death (energy set to 0 by hand) A B B A brings the player back at the same place with energy `$60`; without it GAME OVER
follows. On controller 2 it brings in the second player.

### 2. Nothing else hidden found

- **No area-select code.** Unlike Ikari Warriors, the title screen (`$C4D1-$C566`) reads only
  Start and Select.
- **Reset does nothing special.** A signature `14 22` at `$AB/$AC` marks a warm boot (`$C0A1`);
  it only stops `$AB-$FF` (scores, 1P/2P choice) being cleared. Nothing counts resets.
- Other pad reads are normal controls: pause (Start, controller 1, `$E158`), the item screen
  (Select, controller 1, `$D94E`), shop and other menus, and gameplay (banks 7 and 15).
- `$5B` guards look like a demo mode, but the only store found writes 0 and the demo input
  routine (bank 13 `$BD94`) is a bare `RTS`. Looks like a leftover.
- No sound test found.
- Indirect accesses to the pad variables were not searched for.
