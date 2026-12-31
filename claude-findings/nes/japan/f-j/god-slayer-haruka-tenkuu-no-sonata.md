# God Slayer - Haruka Tenkuu no Sonata (J)

God Slayer - Haruka Tenkuu no Sonata (Japan).nes

- MD5: 6cc6e1115cc3695fdaa13f29c0d792ce
- SHA1: 518a51f79d3df096ff9c705d5c031e66f5df490a
- SHA256: d060dcfae261bac4b6fb9b603faee2702dd89ca4d508c44538836bdb53ffa531

## Secrets

### All items and level 15

1. Switch the console off long enough for it to forget its memory. Pressing Reset is not enough.
2. Hold exactly **A + B** on controller 1 while you switch the console on.
3. During play open the status screen with **Start**.
4. Press a button on **controller 2**:
   - **any direction**: all empty item places are filled, you get level 15 and the most money possible. The money and level at the bottom of the screen do not change at once.
   - **A**: the hero walks much faster.

This works only in this Japanese version, not in the American [Crystalis](../../usa/a-e/crystalis.md).

Confirmed: tried in the emulator. (Switching on was imitated there.)

### Warp to other places

1. During play hold exactly **A + B** on controller 1.
2. Press **A** on controller 2. Each press takes you to the next of 16 places.

This works at any time, without the first secret.

Confirmed: tried in the emulator.

### Freeze the game

1. During play press **B** on controller 2. The game stops.
2. Press **B** on controller 2 again to go on.

Confirmed: tried in the emulator.

## Technical details

Mapper 4, 16x16K PRG, 16x8K CHR. NMI $F3AA, RESET $F2A2, IRQ $F433.

Status: **from code; the items and the warp were run in MesenCE, the freeze was not.** This is the Japanese version of Crystalis; see [crystalis.md](../../usa/a-e/crystalis.md).

Pad routines: $FE80 and $FEE0. `$43` / `$44` controllers 1 and 2 held, `$4B` / `$4C` new.
A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret 1: items and level 15

1. Hold **exactly A + B on controller 1 while switching the console on** ($F381). It must have been off long enough to forget its memory; Reset is not enough.
2. During play open the status screen with Start.
3. On **controller 2**:

| Button | Effect |
|---|---|
| any direction | all empty item places are filled, level 15, money at the maximum |
| A | the hero walks much faster: his speed `$0340` becomes 9 instead of 6 (`$0341`, the speed of a second object, too) |

Seen in MesenCE: a direction fills the item pages, sets the level `$0421` to 15 and the magic points to 255. The money and level shown at the bottom did
not change at once. After A the hero ran out of the first cave in half a second; without it he had only just left the steps. To imitate a cold start I cleared the "USO" mark by hand and pressed Reset.

The code is at $BF86 in bank 7. In Crystalis the same code is still there, but it has been cut off, so the trick works only in this version.

### Secret 2: warp between areas

During play **hold exactly A + B on controller 1 and press A on controller 2** ($CBC7). Each press goes to the next of 16 places. No preparation is needed. Same as in Crystalis.

Seen in MesenCE: one press leads to a town with an inn.

### Secret 3: freeze the game

During play press **B on controller 2** ($CBC1). The same button lets the game go on. Same as in Crystalis.

### Other checks

The other places that read the pads are the ordinary menus, shops, name entry and play.

### Reset

$F353 looks for "USO" in RAM. If it is there, the opening logo and the check of A + B are skipped.

Seen in MesenCE (26 December 2026): after B on controller 2 the hero no longer moved with the pad; after a second B he walked on.
