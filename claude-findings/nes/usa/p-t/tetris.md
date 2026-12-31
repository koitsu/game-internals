# Tetris (U)

Tetris (USA).nes

- MD5: 886012ac3b3fbf4a244dead999788fe8
- SHA1: 3026d28b63d94c921fe58364f8b0659d10b5a0ac
- SHA256: ddb876c302cfd4ee19fabff8e3ede0b6801ded70c49980d1682a32d352953082

## Secrets

### Start at level 10 to 19

1. On the level screen choose a level from 0 to 9.
2. Hold **A** and press **Start**. You start 10 levels higher. For example, 0 becomes level 10.

Confirmed: tried in the emulator.

### Back to the first screen without Reset

1. During a game hold **A + B + Select + Start**, and nothing else.

Confirmed: tried in the emulator.

## Technical details

Mapper 1, 2x16K PRG, 2x8K CHR. NMI $8005, RESET $FF00, IRQ $804A

Status: **from code; both secrets were run in MesenCE.**

Pad routine: $AB9D, read until two readings agree. New $F5/$F6, held $F7/$F8.
Bits: A 80, B 40, Select 20, Start 10, Up 08, Down 04, Left 02, Right 01.

### Secret: start at level 10 to 19

On the level screen, choose a level from 0 to 9, hold **A** and press **Start**. You start 10 levels higher.

The check is $8459: Start must be newly pressed and exactly A + Start must be down ($F7 = $90). It then adds 10 to the level in $67.

Seen in MesenCE: with level 0 chosen, the game starts at level 10.

### Secret: reset with the controller

During a game, hold **A + B + Select + Start** (and nothing else). The game goes back to the first screen. The check is $9E16, one of the steps of the game loop.

Seen in MesenCE: the game goes back to the copyright screen.

### Leftover: demo recorder

The demo is a recording of button presses. The code at $9DB0 can still make one, but only if $D0 is $FF, and nothing sets it to that.

### Other checks

| Address | Buttons | What it does |
|---|---|---|
| $8290, $8314-$8377 | Start, D-pad, B | title and menus |
| $889C | Select | shows or hides the next piece |
| $A385 | Start | pause |
| $A28A-$A322 | D-pad, A, B, Start | high score name |
