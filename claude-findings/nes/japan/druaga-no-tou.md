# Druaga no Tou (J)

Druaga no Tou (Japan).nes

- MD5: b63a55584796c106bcfd3e2c08ea1e3c
- SHA1: 77c2d6556ad70ae2f7a05a40fd211baa7ab28f48
- SHA256: 528a82d5b5078ed21096d16733efab2a5e0b213387805accdf4ad33cfc1880b7

## Secrets

### The second quest

The tower then has other rules for its treasures, and some floors are different.

1. On the title screen press **Up 6 times**, **Left 4 times**, **Right 3 times**.
2. A sound plays, and the word DRUAGA turns from grey to **green**.
3. Start the game.

Confirmed in the emulator: the code is accepted. The second quest itself was not played.

### Treasure editor

Gives you or takes away any treasure of the game. You need both controllers.

1. On the title screen press **Up, Down, Left, Right, Down, Up, Right, Left, Left, Right, Down, Up, Right, Left, Up, Down** on controller 1.
2. At the last press these must be held: **A** on controller 1, and **Left + B** on controller 2 (but not A on controller 2). The title looks the same as before.
3. Start the game. On controller 2:
   - **Up** and **Down** choose a treasure, 1 to 60. It begins with the number of the floor you are on. The number is not shown on the screen.
   - **A** gives you the treasure.
   - **B** takes it away.

Confirmed in the emulator, in two separate tests: the code is accepted, and the editor works (there it was switched on by changing the game's memory).

## Technical details

Mapper 0, 2x16K PRG, 1x8K CHR. NMI $828E, RESET $8000, IRQ $843F.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: the controllers are read at bank 0 $846F. one byte for each button: `$30`-`$37` (pad 1) and `$38`-`$3F` (pad 2), in the order A, B, Select, Start, Up, Down, Left, Right.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Secret 1: the second quest

On the title screen press **Up 6 times, Left 4 times, Right 3 times** (bank 1 $C11E, table $C138). A sound plays and `$0D` is set to 1. The tower then has other rules:
$8FEA uses another routine for the treasures, and some floors behave differently ($B6A1, $CBC5).

Seen in MesenCE (26 December 2026): the code sets `$0D` to 1 and the word DRUAGA on the title turns from grey to **green**.

Seen in MesenCE (26 December 2026): the treasure editor works. On floor 1, Up on controller 2 moved the number `$D8` to 2 and A on controller 2 switched treasure 2 on (`$0482` = 1). Nothing on the screen shows the number. For this test `$1B` was set by hand; that the button code sets it was seen before.

### Secret 2: test mode

On the title screen press **Up, Down, Left, Right, Down, Up, Right, Left, Left, Right, Down, Up, Right, Left, Up, Down** ($C0DC, table $C10A), and at the last press have these held:
**A on controller 1, Left and B on controller 2, but not A on controller 2** ($C0E9).

`$1B` is set to 1. In this mode ($879B) controller 2 works as an editor for the treasures: **Up and Down** choose a number from 1 to 60, **A** switches that treasure on and **B** switches it off
(the list at `$0480`). The number starts at the floor you are on.

Seen in MesenCE (26 December 2026): the code is accepted (`$1B` = 1) when A is held on controller 1 and Left + B on controller 2 at the last press. The title looks the same. The functions of the mode were not tried.

### Other checks

Some treasures appear when you press directions in a certain order; the game compares the same list of presses with other tables ($8CD4, $8DA8). Those belong to the game's normal puzzles.
