# Skate or Die! (U)

Skate or Die (USA).nes

- MD5: 929b6473618183570cebf8e3b7530587
- SHA1: 284079ed0ada09e9dab4af4150972ce8f7b3027c
- SHA256: 4cb65e4db9fdc3035be376645d32f6fae24b8d3cc810720a7dc1758bb301cfc6

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

An animation viewer of the developers is left in the game, but no way to open it was found.

To leave an event, pause with **Start** and press **Select**.

## Technical details

Mapper 2, 8x16K PRG, CHR RAM. NMI $C072, RESET $C001, IRQ $C0E2

Status: **from code, not yet run.**

Pad routine: bank 7 $C7C5. New $F5/$F6, held $F7/$F8.
Bits: A 80, B 40, Select 20, Start 10, Up 08, Down 04, Left 02, Right 01.

### Result: no secret codes found

### Leftover: animation viewer

Bank 1 $821F-$82CB is a test tool. With $2D = 5, A and B step through $0100 (0 to 7) and $0101 (0 to 5), which pick a sprite picture, and the numbers are drawn on screen. It is only called from $C1C0, and no code that reaches $C1C0 was found.

### Other checks

| Address | Buttons | What it does |
|---|---|---|
| $D0D5 | Start | pause |
| $D0D5 | Select while paused | quits the event |
| $C380, $C3B8 | Start, Select | skips the title |
