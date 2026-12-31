# The Money Game (J)

Money Game, The (Japan).nes

- MD5: 10472e36965b6e08d401ed60c6d7f9c4
- SHA1: 26f61f9e116738124bc49400dd643673a2b07ac9
- SHA256: f5b11fc474b8dd9e6751b6c4e73a9a65769e43b395620982cea1f19e54208f1f

## Secrets

### See the ending at once

1. On the title screen, press Start and keep it held.
2. Straight after that, within about a tenth of a second, also hold A, Down and Left. (You may hold Down and Left before you press Start; only A must come last.)
3. Keep all four held for about a second, then let go of everything.
4. The screen shows no sign that it worked. Now press these 25 buttons: **B A A A, B A A A, B A A A A, B B A B A, B B A B B A B**.

The game goes straight to the ending. One wrong button cancels the code, and the normal game starts.

### Two tests with both controllers (not confirmed)

One of the choices in the game's menu asks a yes or no question. If you choose the answer that goes on while **A + Left** are held on both controllers, the game opens another question that is not there normally.
With **A + B + Right** held on both controllers, it changes a hidden switch instead. These two were only read in the code; what they are for is not known.

## Technical details

Mapper 155, 8x16K PRG, 4x8K CHR. NMI $FF00, RESET $C000, IRQ $FFC0.

Status: **the ending code was read in the code and tried in MesenCE; the tests with both controllers are from code only.**

Buttons: `$F5` new, `$F7` held (controller 1), `$F8` held (controller 2). Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Ending code

- `$C188` calls bank 0 `$8010` -> `$8019` once, right after the title. `$801C`: controller 1 held (`$F7`) must be `$96` (A + Start + Down + Left).
- `$8023` waits until nothing is held. `$802F`-`$8041` compares each new press (`$F5`) with the 25 bytes at bank 0 `$8049` (40 = B, 80 = A).
- After the last one `$0508` = 2; `$C18B` skips the normal start, and `$C109` jumps to `$C232`, the ending. (`$C232` is entry 2 of the table at `$C111`.)
- MesenCE: with A + Down + Left added 1 to 7 frames after Start, `$0508` became 2 and the ending pictures and text came. With 8 frames or more it stayed 1 and the normal game began.

### Both controllers

Bank 4 `$8661`: `$F7` AND `$F8` (held on 1 and 2). `$82` calls `$86E4` (question number `$12`); `$C1` flips bit 0 of `$074D`. `$074D` is tested at bank 2 `$8110` and bank 3 `$8042`,
where a value other than 0 leaves out one call each.
