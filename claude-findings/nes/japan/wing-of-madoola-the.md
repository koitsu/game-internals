# Wing of Madoola, The (J)

Madoola no Tsubasa (Japan).nes

- MD5: 1436e1643ba61e7ec06fe85f7e49e4b9
- SHA1: 7ac0430121f61fcf8469ef98de795dd84072a487
- SHA256: 57abe0373bba73b412d32f061bf685a4a0035a5be58e34b5398ba8970a9263a7

## Secrets

### Continue after Game Over

You keep your items and power-ups, and your life points are set to 1000.

1. After Game Over wait for the title screen.
2. Hold **Select** and press **Start**.
3. If you had passed the first stage, a screen with the stage number appears.

It also works after Reset. After the ending it does not work; a new game starts then.

Confirmed: tried in the emulator. (The items and the stage reached were set by hand.)

## Technical details

Mapper 184, 2x16K PRG, 4x8K CHR. NMI $B4E6, RESET $B499, IRQ $B572.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: the controllers are read at bank 0 $B418. `$F5` new, `$F1` held.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: continue

**After Game Over hold Select on the title and press Start** (bank 0 $A986).

The game skips the part that sets everything to its first value ($A9C3), so you keep your items and power-ups. Your life points are
set to 1000. If you had passed the first stage, a stage number screen appears ($B2EB, `$A8` is the highest stage you reached).

It needs `$AB` = 1 and `$AC` = 2, which every normal start sets. Reset does not clear them, so it also works after Reset. After the ending
`$AB` is 0 and a new game starts instead.

### Leftover: everything at maximum

If `$AB` is 1 but `$AC` is not 2, the same check gives you 9999 points of life and magic, all items at level 3 and all 16 stages ($A9A3).
The game never writes anything but 2 to `$AC`. So this was for the makers, or needs luck with the memory after switching on.

### Other checks

| Where | What it does |
|---|---|
| $AB96, $AB9F | Start pauses; Select opens the item screen |

Seen in MesenCE (26 December 2026): Game Over was reached by playing. On the title `$90` = 2 and `$92` = 3 were written by hand. With Select held and Start the item screen showed these items and life 1000/1000; with Start alone they were gone. With `$A8` = 3 by hand the screen CONTINUE FROM - 1 - came; Up raised the number, and Start began stage 2. Reset and the ending were not tried.
