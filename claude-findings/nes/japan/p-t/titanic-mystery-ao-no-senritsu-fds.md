# Titanic Mystery - Ao no Senritsu (J) (disk)

Titanic Mystery - Ao no Senritsu (Japan).fds

- MD5: 089d20e91e17a0c9c1871cad1a7bb0f4
- SHA1: 716786692cf9cba9c5b02745025d648237571c43
- SHA256: 7d934ef9cc8f4504e6d32412e94d571c22547b3b00e38ec6694b1c645a93bc8c

## Secrets

### Test mode

You need two controllers.

1. In the room with the calendar go to the left door, **DIVE**, and press **A**. Turn the disk to side B when the game asks for it.
2. While it loads, hold exactly **A + B + Select + Start** on controller 1 and exactly **A + B** on controller 2, until you see the diver.

A small number at the bottom left now shows the place in the ship where you are. By the code a check for doors is also left out, probably the one for locked doors.

Confirmed: tried in the emulator. The number appeared; the doors come from reading the code and were not tried.

## Technical details

Status: **read in the code; confirmed in MesenCE.**

`$11` new, `$12`/`$13` held on controllers 1 and 2. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code (file 8)

$77C4, at the start of every dive: `$12` = $F0 and `$13` = $C0 set bit 7 of `$10`.

- $903E: with it `$0602` (the place; the deck is `$0601`) is written as a decimal number.
- $748B: the check for `$0601` = 5 is skipped.
- $8A02: jumps past the check of `$06E9`,x and `$A2`,x.

Seen in MesenCE (31 December 2026): with the buttons held $77D0 ran, `$10` = $80, and 29 was shown (`$0602` = $1D, A-DECK). Without them `$10` = 0 and no number. Holding them when the new game was made did nothing.
