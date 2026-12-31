# Jackie Chan's Action Kung Fu (U)

Jackie Chan's Action Kung Fu (USA).nes

- MD5: f4c3276f32281b534356ccc193fbe08d
- SHA1: ec54d08c911e81313de9514fb4f2a5ea270ee35b
- SHA256: 63f0c2405b9ffa8f985d6e5f7b22d92c0ab8e89aeae40db495bd1737753bd766

## Secrets

### Stage select and 99 continues

1. After a game over wait for the title screen. The marker stands on **CONTINUE**.
2. Press **Up, Up, Down, Down, Up, Down, B, A**. These must be the first eight buttons you press there.
3. Press **Start** with the marker on CONTINUE. The game does not start. The screen starts again, and a number stands behind START.
4. Hold **Down** or **Up** to choose the stage, 1 to 5.
5. If you like, press **B** on controller 2. You now have 99 continues.
6. Press **Start**. The game begins in the stage you chose.

Confirmed: tried in the emulator. (The energy was kept low by hand to get the game over.)

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $E0A8, RESET $FFDD, IRQ $E1DA.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: the controllers are read at bank 7 $E361. new `$65`, held `$64`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: stage select and 99 continues

On the Continue screen press **Up, Up, Down, Down, Up, Down, B, A** (table $D071). They must be the **first eight presses** on that screen (`$05F0`, $CFB7).
Then put the marker on the **lower** choice with Select and press **Start**. `$0701` is raised by 1 again and the next step of the title begins ($D047). That step is a stage select (see below).

Seen in MesenCE (26 December 2026): the game over was played with `$0702` kept at 1. The title then shows START and CONTINUE 05. After the code and Start the screen comes back with "START 1", and `$0701` is still 5: one is taken away and given back, so the code itself gives no extra continue. This corrects the text above. With the last two buttons swapped the game just goes on with 4 continues. The new screen (bank 5 $BD3C) is a stage select: `$C5` is 1 to 5, checked every 8 frames while Up or Down is held on controller 1. New press B on controller 2 (`$66`) sets `$0701` to 99. Start takes one continue, but leaves at least 5. Stage 4 was chosen and started, with 98 continues left.
