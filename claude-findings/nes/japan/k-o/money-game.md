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

### The contest mode

You need two controllers.

1. In your room press **Select**. The game asks whether you want to save. Go down to the second answer, おねがいします (please do).
2. Hold **A + Left** on controller 2. Then press **A + Left** on controller 1 in the very same moment, and let go quickly. If A comes even a little too early, the game just saves.
3. The game asks こんぺ もーどに はいるのじゃな? (do you want to enter the contest mode?). Choose the second answer again.
4. Enter an ID of five characters, with **A** after each.

A page shows your level, the stage, your fortune and a secret code (あんごう) of 11 letters. The game tells you to write it on a postcard and send it in, without a mistake. It was probably made for a contest of the publisher.

Confirmed: tried in the emulator.

### No waiting for the share prices

1. As above, but hold **A + B + Right** on controller 2 and press **A + B + Right** on controller 1 in the same moment.
2. Nothing is shown and nothing is saved. But from now on the next stage begins at once: the screen "株価 へんどうちゅう" (the share prices are changing) is left out.

Do the same again to switch it off.

Confirmed: tried in the emulator. Switching it off comes from reading the code.

## Technical details

Mapper 155, 8x16K PRG, 4x8K CHR. NMI $FF00, RESET $C000, IRQ $FFC0.

Status: **read in the code; confirmed in MesenCE.**

Buttons: `$F5` new, `$F7` held (controller 1), `$F8` held (controller 2). Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Ending code

- `$C188` calls bank 0 `$8010` -> `$8019` once, right after the title. `$801C`: controller 1 held (`$F7`) must be `$96` (A + Start + Down + Left).
- `$8023` waits until nothing is held. `$802F`-`$8041` compares each new press (`$F5`) with the 25 bytes at bank 0 `$8049` (40 = B, 80 = A).
- After the last one `$0508` = 2; `$C18B` skips the normal start, and `$C109` jumps to `$C232`, the ending. (`$C232` is entry 2 of the table at `$C111`.)
- MesenCE: with A + Down + Left added 1 to 7 frames after Start, `$0508` became 2 and the ending pictures and text came. With 8 frames or more it stayed 1 and the normal game began.

### Both controllers

Bank 4 `$8661`: `$F7` AND `$F8` (held on 1 and 2). `$82` calls `$86E4` (question number `$12`); `$C1` flips bit 0 of `$074D`. `$074D` is tested at bank 2 `$8110` and bank 3 `$8042`,
where a value other than 0 leaves out one call each.

The question belongs to Select in the room: $C975 puts $16 in as the entry number, and the table at $C3ED leads to bank 4 `$8055` -> `$8630`. The second answer leads to `$8661`. `$86E4`: question $12, then two names of five characters at `$0634` and `$0639`, the stage `$63B3` and the money `$63B4`-`$63B7`.

Seen in MesenCE (31 December 2026): A + Left in one frame gave `$F7` = `$F8` = $82 at `$8661`, and `$86E4` ran; with Left one frame later `$F7` was $80 and the game saved. A + B + Right set `$074D` to 1; going to the next stage then left out bank 2 `$866A`, which ran without it.

[The Money Game II](money-game-ii-the-kabutochou-no-kiseki.md) has no compare with $82 or $C1 like this.
