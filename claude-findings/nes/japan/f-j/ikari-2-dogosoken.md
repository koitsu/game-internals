# Ikari 2 - Dogosoken (J)

Ikari II - Dogosoken (Japan).nes

- MD5: 23105c71298a221c82059efafe66e214
- SHA1: 25e0ad89692c8a18c929a6311e2d7ec2b30ad671
- SHA256: bc45f9186f80c16f6609653107a01e16fc491e08a5dca1468decfaec7adfd4c7

## Secrets

### Continue

1. When you are dead, wait until the death scene is over.
2. Within about 5 seconds press **A, B, B, A, A, A, A, A, A, B** (A, two times B, six times A, B). Let go of each button before the next.
3. You come back at the same place.

In a game for one player the same code on **controller 2** brings in the second player.

The code is longer than in the American version, which needs only **A, B, B, A** ([victory-road.md](../../usa/u-z/victory-road.md)).

Confirmed: tried in the emulator.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $C000, RESET $FF40, IRQ $51DF.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: the controllers are read at bank 15 $C30D. `$41`/`$43` held.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

This is the Japanese version of Victory Road.

### Secret: continue

**When you are dead, press A, B, B, A, A, A, A, A, A, B.** The table is at bank 15 $FF23. The American version has the same table but stops after four presses; the second
player also uses the code to join. See [victory-road.md](../../usa/u-z/victory-road.md).

Seen in MesenCE (26 December 2026): the player died in a normal game in the first area, nothing was set by hand. A, B, B, A alone did nothing and GAME OVER came. With all ten presses the player came back at the same place. The same ten presses on controller 2 in a game for one player brought in the second player. In the code: $FE80 compares the count with $0A, so ten presses are needed; the table at $FF23 is 80 40 40 80 80 80 80 80 80 40.
