# Wario's Woods (U)

Wario's Woods (USA).nes

- MD5: 6d3b1536daad89bef456600c2abe79e5
- SHA1: 0d6bc457ca0da0210ff45f966dc8116e407e1336
- SHA256: 6f265e6433ba432e033eb397b11abf3f759178742dc644fd21e6ac29d1f8b3a6

## Secrets

### Back to the menu without Reset

1. Hold **Select** and press **Start** on controller 1. The GAME MODE menu comes back.

Confirmed: tried in the emulator.

### Leftover

A function of the developers for ending a round at once is still in the game, but it cannot be used.

## Technical details

Mapper 4, 16x16K PRG, 32x8K CHR. NMI $C6BC, RESET $FFB0, IRQ $C710

Status: **from code; the reset with the controller was run in MesenCE.**

Pad routine: bank 15 $CC84. Held $4B/$4C, repeating $4D/$4E, new $4F/$50.
Bits: A 80, B 40, Select 20, Start 10, Up 08, Down 04, Left 02, Right 01.

### Secret: reset with the controller

Hold **Select** and press **Start**, or the other way round, on controller 1. The game goes back to the GAME MODE menu. The check is bank 0 $82CC, called at the start of the main game loop ($8000).

Seen in MesenCE: the GAME MODE menu comes back, not the title. An earlier version of this file said "first screen".

### Leftover: finish the round

Bank 0 $82EC: with Start held, A or B would set both players' counters $7B40/$7B41 to 99, choose a result in $6DAA and end the round. Nothing calls this routine.

### Leftover: demo recorder

Bank 2 $BA60 stores the buttons pressed on controller 1 in $7B7A and up. Nothing calls it. The part that plays demos back is used ($BB31).

### Other checks

| Address | Buttons | What it does |
|---|---|---|
| bank 0 $823E | Start | pause |
| bank 0 $8592 | Select, Start | menu |
| bank 1 $9C12 | Select | opens a list of rounds to start from |
| bank 1 $80D3-$81C1 | A, B | menus |
| bank 8 $8438-$9523 | D-pad, A, B, Start | menus and result screens |
