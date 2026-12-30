# Daiku no Gen San (J)

Daiku no Gen-san (Japan).nes

- MD5: ec27d46b220b2598b408a0a120674ff8
- SHA1: 3309ef78e063a25139868aeaa3d3039de96ba781
- SHA256: f88bf2ac1d6bba5f68f86c46b873c16a105e597f1f18c0e473ad499b99f052fa

## Secrets

### Invincible

Your energy goes back to 3 and hits no longer hurt you. You need both controllers.

1. Let an enemy hit you.
2. Press **Start** while the hero is being thrown back by the hit. The game pauses.
3. In that pause hold **Down + B** on controller 1 and **Up + A** on controller 2, all together and nothing else.
4. The game goes on by itself. That means it worked.

Doing it again switches it off. In a pause at any other moment nothing happens.

Confirmed: tried in the emulator.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $F51B, RESET $FB3E, IRQ $D31D.

Status: **from code; the pause code was run in MesenCE.**

Pad routine: the controllers are read at bank 7 $CEE7. Held `$037C`/`$037D`, new `$013C`/`$013D`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

This is the Japanese version of Hammerin' Harry.

### Secret: invincibility

**Let an enemy hit you, and press Start while the hero is thrown back by the hit. In that pause hold Down+B on controller 1 and Up+A on controller 2
together** ($F78B), with nothing else held.

It works only while `$6E` is $19. This is not a music number, as I first thought, but what the hero is doing: $19 is being thrown back by a hit.
An ordinary hit sets it at bank 4 $9DB2 (it runs at $BDB2). It is also set at bank 4 $8594 and $9349 and bank 7 $B15B, which I did not see run.

It switches `$03DD` on or off. While it is on, hits are ignored ($F0C8, bank 4 $9CA5). It also sets the energy `$04FE` to 3
($F792).

The game goes on by itself when the code is right.

Seen in MesenCE: with the pause during the first hit, `$03DD` becomes 1 and the energy goes back to 3. In a second game an enemy stood on the hero for
10 seconds and the energy stayed at 3. Without the code all lives were gone after 25 seconds. In a pause at any other moment that I tried, nothing happened.
