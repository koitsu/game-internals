# Solomon's Key (U)

Solomon's Key (USA).nes

- MD5: aa9723abe1852fae86ba7b2a097439ea
- SHA1: 5ef1aa6e8d9a811bf19149df6b23ee3469acb111
- SHA256: 81308ffe54c55508c143d04d0f5ef5e88e1da4d75483d8c43148011647fd0065

## Secrets

### Continue from the same room

1. On the Game Over screen hold exactly **Up + A + B** before the screen ends.
2. You go on in the room you were in, with 3 lives. Your score is cleared.

After room 41 you go back to room 41, and at one point late in the game the continue is refused.

Confirmed: tried in the emulator. (The rooms were set there by hand.)

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $8000, RESET $8C00

Status: **from code; the continue was run in MesenCE.**

Pad routine: $837D. Controllers in $82/$83, combined in $03E4/$03E5.
Bits: A 80, B 40, Select 20, Start 10, Up 08, Down 04, Left 02, Right 01.

### Secret: continue from the same room

On the Game Over screen, hold exactly **Up + A + B** before the screen runs out. The game goes on from the room you were in instead of returning to the title.

- The check is at $C913-$C966: $03E4 must be $C8 while the timer $042D is still 2 or more.
- The score is cleared.
- $0428 is the room number, counted from 0. If it is above 40, you go back to 40, which the screen calls room 41 ($C947).
- If it is above 40 **and** bit 3 of $7C is set ($C94E), the continue is refused. Only one place sets that bit: $BA76, at the end of a scene
  that starts at $BA34. What that scene shows was not looked at. In the rooms up to 40 the bit does not matter.

Seen in MesenCE: with $0428 = 5 the game goes on in ROOM 6 with 3 lives; without the buttons it does not go on. With 45 it goes back to 40. With 45 and
the bit set, the title comes back; with 30 and the bit set, it goes on as usual. The room, the bit and the end of the life counter were set by hand.

### Other checks

| Address | Buttons | What it does |
|---|---|---|
| $CAAB, $CAF0, $CB34 | Select, Start | title and demo |
| $CB31 | none | plays the recorded demo |
