# Batsu & Terry - Makyou no Tetsujin Race (J)

Batsu & Terry - Makyou no Tetsujin Race (Japan).nes

- MD5: 2ed5959c6c54f479d2ff91731cd89bce
- SHA1: febce83a1561df1ce8e697a5955a826b9b8ff881
- SHA256: 50044769e392cd59b446ed65118dbc8c2b54b030ce1c010817f2d3b90593aabe

## Secrets

All codes are entered with **controller 2** on the title screen, before you press **Start** on controller 1. Enter them soon after the title appears, because it does not stay for ever. A wrong button means that you have to start that code again. Only one code works at a time: do not press anything else on controller 2 after it.

### Stage select

1. On controller 2 press **Up, Down, Left, Right, Up, Down, Left, Right**.
2. Press **A** on controller 2 as many times as the number of stages that you want to skip: once for stage 2, twice for stage 3, up to 7 times.
3. Press **Start** on controller 1.

More presses go further: 16 to 23 times for the last stages. With 8 to 15 times you get the same as with 0 to 7.

Confirmed: tried in the emulator.

### 99 lives

On controller 2: **A, A, B, A, B, B, A, B, B, B, B, B**, then **A + B** together 4 times. Then Start on controller 1.

Confirmed: tried in the emulator.

### More hit points

On controller 2: **Left** 4 times, **Right** 4 times, **Left** 4 times, **Right** 4 times. Both heroes get 5 hit points instead of 1.

Confirmed: tried in the emulator.

### More power

On controller 2: **A, Up, B, Up, A, Down, B, Down, A, Left, B, Left, A, Right, B, Right**. Both heroes start with power 2 instead of 0.

Confirmed: tried in the emulator.

### 99 items

On controller 2: **Up** 4 times, **Right** 4 times, **Left** 4 times, **Down** 4 times. You have 99 of the item that gives a life at 100.

Confirmed: tried in the emulator.

### 30 seconds more

On controller 2: **A, Up, Left, Left, B, A, Right, Down, Right, Left, Right, Up, A, Down, A, Up**. You have about 30 seconds more time for each life.

Confirmed: tried in the emulator.

### Go on from the last world

After a game over hold **A** on controller 1 and press **Start** on the title. You start at the first stage of the world where you were.

Confirmed: tried in the emulator.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C000, RESET $C003, IRQ $C074.

Status: **from code, not yet run.**

Pad routine: the controllers are read at bank 7 $C219. `$F5`, `$F6` (new), `$F7`, `$F8` (held).
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secrets: codes on controller 2

The game compares every press on **controller 2** with a set of lists (bank 3 $ABBB, table $AC35):

| Code on controller 2 | What you get |
|---|---|
| Up, Down, Left, Right, Up, Down, Left, Right, then A as often as you like | another colour for the hero; each A changes it (wrong: it is the stage, see below) |
| Left x4, Right x4, Left x4, Right x4 | 5 hit points for both heroes (normal: 1) |
| A, Up, B, Up, A, Down, B, Down, A, Left, B, Left, A, Right, B, Right | power 2 for both heroes (normal: 0) |
| Up x4, Right x4, Left x4, Down x4 | 99 of the item that gives a life at 100 |
| A, Up, Left, Left, B, A, Right, Down, Right, Left, Right, Up, A, Down, A, Up | 30 is put into `$49`, which the game adds to a value when a life starts ($CB2D); purpose unknown (it is time, see below) |
| A, A, B, A, B, B, A, B, B, B, B, B, then **A+B together** 4 times | 99 lives |

The results are set in $ABED. I did not work out at which moment the codes are read ($8742) and applied ($8756), probably on the title screen and at the start of the game.

### Reset

RESET checks `$5D` for 2. No button is involved.

### Read again in the code (26 December 2026)

**When:** the title loop is $C61F. In every frame it runs $C73C (bank 3 $ABBB, compares a new press of controller 2 in `$F6`) and then looks for Start on controller 1 (`$F5` & $10). After Start $C656 runs $C750 (bank 3 $ABED), which applies the codes. $C61C (bank 3 $ABAD) clears `$49` and the counters `$B8` to `$BF` when the title begins.

So the code is only read while the title loop runs. A code entered before that is lost (`$84` = $0F: the title gives up after a while and starts again, $C670).

Every code has a counter `$B8` + n. It must be exactly $10 at Start. A further press compares with the next entry ($80, A): A makes it $11, anything else makes it 0. So a finished code is lost by one more press on controller 2.

**The first code is a stage select, not a colour.** `$0301` and `$0302` are the number of the stage: $CD19 raises them after a stage, $CC62 and $CD2B compare them with $17 and $18 (the end of the game), $FA69 divides them by 4 for the world, and $FAFB has the time for each. $ABED: (`$B8` - 8) & $17. The mask leaves out bit 3, so 8 to 15 presses give the same as 0 to 7, and 16 to 23 give stage 17 to 24.

**`$49` = 30 is time.** $CB28: `$58` = $FAFB[stage] + `$49` + 1. `$58` is the clock: $CA1D lowers it every 64 frames, below 60 the music changes, and at 0 the life is lost (`$84` = 9).

A + Start on controller 1 ($C633): `$0301` & $FC, so the first stage of the world.

`$51` = lives (2 at the start), `$52`/`$53` = hit points, `$56`/`$57` = power, `$50` = items.

To test: title with the loop running, controller 2: first code and A x2: `$B8` = $0A; Start on controller 1: `$0301` = 2. Lives code: `$BD` = $10, after Start `$51` = $63. Time code: `$BC` = $10, `$49` = $1E.

Seen in MesenCE (26 December 2026): each code was entered on controller 2, then Start on controller 1. Stage select with A x2: `$0301` = 2 and another stage. Lives: `$51` = $63, the screen says LFT 99. Hit points `$52`/`$53` = 5, power `$56`/`$57` = 2, items `$50` = $63, time `$49` = $1E. Without a code: 0, 2, 1, 0, 0, 0.

Seen in MesenCE (26 December 2026): on the title `$0301` was set to 9 by hand. A + Start: `$0301` = 8, the first stage of that world. Start alone: 0.
