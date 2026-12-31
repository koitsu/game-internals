# Chou-Wakusei Senki - MetaFight (J)

Chou-Wakusei Senki - MetaFight (Japan).nes

- MD5: 5d99ba50e30caea3a4d762a5b807617b
- SHA1: db2e5ee4dcb76416f1075fc9ef9ccf2db279899f
- SHA256: f4e12449b411fab57f33b50a4e390ae0505a672ca1ebb3f59504d94fd2b829f9

## Secrets

No secret button code that works was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

Test buttons of the developers on controller 2 are left in the game, but they are switched off.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $F4A6, RESET $FFF4, IRQ $F4BF.

Status: **from code, not yet run.**

Pad routine: the controllers are read at bank 7 $F259. `$F3`/`$F4` new, `$F7`/`$F8` held.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

This is the Japanese version of Blaster Master.

### Result: no working secret codes found

### Leftover: the makers' buttons on controller 2

$C365 looks at controller 2 only if bit 6 of the byte at $FFF3 is set. In this ROM the byte is 0, so it is always skipped. It
would do this:

- A: `$03FB` = $FF
- Up: event 3
- B: `$C3` = $FF
