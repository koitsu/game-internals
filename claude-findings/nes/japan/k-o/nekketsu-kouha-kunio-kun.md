# Nekketsu Kouha Kunio-kun (J)

Nekketsu Kouha Kunio-kun (Japan).nes

- MD5: 9703e4f24dcb6660b1b2bdcfef8bb3d0
- SHA1: 4dd1d17de13c53dd5f526d78a9755351488860ad
- SHA256: 7ef5bc6b6e07650f7e85cb377f4ba14fc1a6e261e0cb8075cff3f590fd108c68

## Secrets

### Start at stage 2, 3 or 4

1. Press **Select** on the title. The screen comes where you choose 1 or 2 players and the level.
2. Hold one direction on **controller 2**, and press six directions on **controller 1**:

| Start at | Hold on controller 2 | Press on controller 1 |
|---|---|---|
| stage 2 | **Left** | Down, Up, Right, Up, Left, Up |
| stage 3 | **Down** | Up, Down, Left, Down, Right, Down |
| stage 4 | **Up** | Down, Down, Up, Up, Right, Left |

3. Press **Start**.

You have one attempt each time you come to this screen.

Confirmed: tried in the emulator.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $FE71, RESET $FE98, IRQ $D600.

Status: **from code, not yet run.**

Pad routine: the controllers are read at bank 7 $FDAD. new `$F5`/`$F6`, held `$F7`/`$F8`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: a code with both controllers

On the title screen hold a direction on **controller 2** and press six directions on **controller 1** (bank 7 $D946, table $D99A). There is only one attempt.

| Hold on controller 2 | Press on controller 1 | `$0700` / `$0709` |
|---|---|---|
| Left | Down, Up, Right, Up, Left, Up | 0 |
| Down | Up, Down, Left, Down, Right, Down | 1 |
| Up | Down, Down, Up, Up, Right, Left | 2 |

The number is written for both players. It is most likely the **stage where the game starts** (0 is the normal start), from code only.

### Reset

RESET compares `$0102`/`$0103` with $35/$53. No button is involved.

### Read again: the screen after the title

The code is not read on the title (an earlier try there had no effect) but in the loop at $D8A9 of the player and level screen ($D874; Select changes `$30`, A or B changes the level `$0702` / `$070B`). The six directions go to `$04A6` and the following places, their number is in `$04A5`.

The table above is wrong about the numbers: they are 1, 2 and 3, because the program adds 1 before it stores them. $ED52 copies the block at `$0700` to `$32`, which is the stage (0 to 3; $E0D9 adds 1 after each stage). A normal start has 0.

To test: Start on the title, controller 2 Left held, controller 1 Down, Up, Right, Up, Left, Up: `$0700` = `$0709` = 1. After Start `$32` = 1.

Seen in MesenCE (26 December 2026): Select, held for half a second on the title, opened the menu with 1PLAYER GAME; Start at the same moment did not. The three codes gave `$0700` = `$0709` = 1, 2 and 3, and after Start `$32` had the same number: a car park by the water, a street with a door KODO, and a street with a shop. An ordinary game begins at the station.
