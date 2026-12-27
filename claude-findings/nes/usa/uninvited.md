# Uninvited (U)

Uninvited (USA).nes

- MD5: c56e69b033bf6376af3787ba9dc9d58d
- SHA1: ec00a5904b1d5863d95b4423ea11778b0a8080b9
- SHA256: 1fae8d1e161eb88b55e57a952667b2c340650d5aa407d63887fa1d42e2f533e0

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $ECC7, RESET $E800, IRQ $EB49

Status: **from code, not yet run.**

Pad routine: bank 7 $EB77, read until two readings agree. New $F5/$F6, held $F7/$F8.
Bits: A 80, B 40, Select 20, Start 10, Up 08, Down 04, Left 02, Right 01.

### Result: no secret codes found

The game is played with a pointer. No button combination or sequence is tested.

### Other checks

| Address | Buttons | What it does |
|---|---|---|
| bank 2 $B517, $B556 | Up, Down, A | start menus and saved games |
| bank 2 $B9AD, $B9B6 | A, B, Start | waits for a press and a release |
| bank 6 $A4FB-$A669 | D-pad, A, B | moves the pointer and picks |
| $E36C, $E392 | A, B | goes on with the text |
