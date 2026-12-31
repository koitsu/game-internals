# Stinger (U)

Stinger (USA).nes

- MD5: ad9b8b8c5bac5ccf124fe52628c6543f
- SHA1: 6358a6f38cf6b63adc077037b5c62f24e818ec93
- SHA256: 0cb8c7d8e98a3ecad734008d2922f33542c3ceafcd08be217e696d16602b6b4b

## Secrets

### Skip the ending

1. During the ending, after the last stage, press **A** and **B** at exactly the same moment.
2. The next round of the game starts at once.

Confirmed: tried in the emulator. (The ending was started there by hand.)

### Leftover

A game for three players is still in the cartridge, but it cannot be chosen.

## Technical details

Mapper 2, PRG 8 x 16K (bank 7 fixed), CHR RAM.

Status: **from code; the ending shortcut was run in MesenCE.**

Pad routine bank 7 $C562. Held: `$F1`/`$F2`. Newly pressed: `$F5`/`$F6`. In one-player mode both pads are ORed together.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: only one small shortcut works

**During the ending (after the last stage), press A and B on the same frame to skip the rest of it.**

- Bank 4 $A485: once the ending is past its first step (`$18` >= 1), new presses `$F5` containing both A and B jump to $A497,
  which ends the sequence and starts the next loop of the game.
- Normally you wait for the last step, where Start does the same thing ($A595).

Seen in MesenCE with the ending started by hand: during "THANK YOU FOR SAVING MY LIFE." A+B jumps straight to the next stage card. Without it the text stays.

There is no title-screen code, stage select or Reset trick.

### Unreachable: three-player mode, with a rejoin code

The game still contains a three-player mode, which reads a third pad from the Famicom expansion port ($C5BF).

- Title selection `$E8` picks the mode from table $C610: `40` (1 player), `60` (2 players), `70` (3 players).
- Select ($C5E7) wraps from 1 back to 0, so `$E8` never reaches 2 and `70` is never chosen.

A held-button check belongs to that mode ($CBAF). When a player's GAME OVER marker runs out (255 frames), the held buttons are compared with table $CBD8:

| Player | Must be holding |
|---|---|
| 1 | A + B + Up |
| 2 | A + B + Left |
| 3 | A + B + Right |

A match clears that player's score and gives them new lives (`$38,x` = 2). It also needs `$64` >= 2, meaning two other players still
have lives. With two players at most, `$64` can only be 1 there, so **it can never trigger**.

### Reset

$C078 clears RAM but checks `$07F0-$07FF` for the values `F0`..`FF`. If they match, page 7 from `$07D0` up is kept (high score).
There is no Reset counter.

### Button consumers

| Address | Use |
|---|---|
| $C5C8 | title: Start, Select |
| $C582 | pause toggle |
| $C99E-$C9F8, $D1E5 | movement |
| $D2E2, $D47C, $D514-$D5E0 | shooting |
| $DF65 | continue screen: Select chooses, Start confirms |
| $CBBE | rejoin check (unreachable) |
| bank 4 $A48B, $A595 | ending |
| $FB61 | Start or Select stops the demo |
