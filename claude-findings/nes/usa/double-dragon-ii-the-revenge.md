# Double Dragon II - The Revenge (U)

Double Dragon II - The Revenge (USA).nes

- MD5: 29a210beb1dc0115db587017747c94a5
- SHA1: 8b247787eeffd5c2bdce7810e5a628b40c7c2d24
- SHA256: 34a818c16e87875a512f78af8055a126fc3b588eac4a5b65a52248fdffdb1078

Double Dragon II - The Revenge (USA) (Rev 1).nes

- MD5: 552aaa7f18694bb1406890a82ac05ec0
- SHA1: 457bf2438e11aa86947e5911c24f7075a9eceaeb
- SHA256: 3e08783757936ddcf4a6ad3f8dd901dda227269e34a56608237172f480702752

## Secrets

### Continue after Game Over

When you have lost, you have about **5 seconds** to enter a code. Which code depends on the mission.

| Mission | Code |
|---|---|
| 2 and 3 | controller 1: **Up, Right, Down, Left, A, B** |
| 4 to 7 | controller 1: **Up, Down, Left, Right, B, A, A** |
| 8 and up | controller 2: **A, A, B, B, Down, Up, Right, Left** |

One wrong button on either controller spoils it until the next Game Over. In mission 1 there is nothing to continue.

Confirmed: tried in the emulator with the code for mission 2 and 3. The other two come from reading the game's code.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $FF60, RESET $FF85, IRQ $EC34.

Status: **from code, not yet run.**

Pad routine: the controllers are read at bank 7 $FDFC. new `$E0`/`$E1`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: continue after Game Over

After you lose, while the game waits, enter the code for the mission you were in. Then you can go on from there ($F110, tables $F178, $F186, $F196):

| Mission | Code |
|---|---|
| 1 to 3 | **Up, Right, Down, Left, A, B** |
| 4 to 7 | **Up, Down, Left, Right, B, A, A** |
| 8 and up | on **controller 2**: **A, A, B, B, Down, Up, Right, Left** |

One wrong button on either controller and you have to wait for the next Game Over. If the time runs out, the game clears bit 6 of `$35`, and with it the chance to continue.

Both versions (first release and Rev 1) are the same here.

### Read again in the code (26 December 2026)

The code confirms the table. The time is `$04A5` = $60 steps of 3 frames, a little under 5 seconds (bank 7 $F0CE). `$FC` is the number of right presses ($FF = spoiled), `$FD` = $FF means that the code was accepted. The buttons must be new presses. A press on the other controller counts as wrong.

The mission number `$0422` starts at 0: 0-2 use code 1, 3-6 code 2, 7 and up code 3. At mission 1 bank 6 $959E gives 0 continues.

To test: Game Over in mission 2 (`$0422` = 1): code 1, `$FD` = $FF, the mission begins again.

Seen in MesenCE (26 December 2026): the last life was taken away by hand and lost in mission 1. At GAME OVER the mission was set to 2 (`$0422` = 1) and the right to continue was given (`$35` = $40) by hand. Up, Right, Down, Left, A, B: `$FD` = $FF and a menu CONTINUE / START came. Without the code the title menu came. The codes for the later missions were not tried.
