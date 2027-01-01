# Super Mario Brothers 2 (Japan) (disk)

Super Mario Bros. 2 (Japan) (En).fds

- MD5: 7f38210a8a2befb8d347523b4ff6ae7c
- SHA1: 20e50128742162ee47561db9e82b2836399c880c
- SHA256: ff8afb9ae6b705b4e51dbcb193dcebadf4c049800a71003d3a45052648e52eda

Super Mario Bros. 2 (Japan) (En) (DV 2).fds

- MD5: f62909ad7125ed94ef0fc1d44164a518
- SHA1: 08927227b6ff67f42e759505d176cd924931bd14
- SHA256: f3ee3d18c3686edc0b77cb3121276b8ba0e91d6f357929c0537d424395f70a1c

## Secrets

### Worlds A to D

1. Finish the game 8 times or more. The title shows one star for each time.
2. When there are 8 stars or more, hold **A** and press **Start** on the title screen.
3. The game starts in world A.

With fewer stars you start in world 1 as usual.

Confirmed in the emulator. (The 8 stars were set there by hand.)

### World 9

Finish the last castle of **every world from 1 to 8** in the same game, without a warp that leaves one out. After the ending the game goes on to World 9, and you have only one life.

Confirmed in the emulator, with the marks for the finished worlds set by hand. When one of them was missing, the title came back.

Both dumps of the game have the same secrets.

## Technical details

Famicom Disk System image, 1 side. No mapper.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: the controllers are read at file 0 $6CE6. `$06FC`/`$06FD`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: worlds A to D

**When the title shows 8 stars or more, hold A and press Start** (file 0 $C480-$C48E).

`$07FB` becomes 1 and the game starts in world A. The stars count how often you finished the game (`$D29F`, saved on the disk). With fewer
stars the check is skipped and you start in world 1.

### Secret: World 9

$6305: the end of every castle sets one bit of `$07FA`, for the world in `$075F` (table $62F7: 01 02 04 08 10 20 40 80). $C477 clears it at the title. In the program of the ending, $C781: when `$07FA` = FF and `$07FB` = 0, $C793 clears it, sets `$075A` (lives) to 0 and goes to $63D7, which adds 1 to `$075F`, at most 8: World 9.

### Version: DV 2

All the code named here is at the same addresses in both dumps. `$D29F` = 8 with A + Start gave WORLD A-1 in MesenCE, `$D29F` = 7 gave WORLD 1-1.

### Other checks

| Where | What it does |
|---|---|
| $C494 | Title: Select chooses Mario or Luigi |
| $C1C2 | Game Over: Select moves between continue and retry, Start chooses |
| $6204 | Start pauses |

Seen in MesenCE (26 December 2026): with the star count `$D29F` set to 8 by hand, A + Start on the title began WORLD A-1. Without the stars the same buttons began WORLD 1-1.

Seen in MesenCE (31 December 2026): World 8-4 was loaded by changing `$075F`, `$075C` and `$0760` and losing a life; then the end of the castle was started by hand (`$0770` = 2, `$0772` = 0). With `$07FA` = FF `$075F` became 8 and WORLD 9-1 began. With F7 (world 4 missing) the title came back. The disk marked DV 2 did the same with `$07FA` = FF.
