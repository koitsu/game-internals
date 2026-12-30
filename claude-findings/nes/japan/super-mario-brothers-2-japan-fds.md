# Super Mario Brothers 2 (Japan) (disk)

Super Mario Bros. 2 (Japan) (En).fds

- MD5: 7f38210a8a2befb8d347523b4ff6ae7c
- SHA1: 20e50128742162ee47561db9e82b2836399c880c
- SHA256: ff8afb9ae6b705b4e51dbcb193dcebadf4c049800a71003d3a45052648e52eda

## Secrets

### Worlds A to D

1. Finish the game 8 times or more. The title shows one star for each time.
2. When there are 8 stars or more, hold **A** and press **Start** on the title screen.
3. The game starts in world A.

With fewer stars you start in world 1 as usual.

Confirmed in the emulator. (The 8 stars were set there by hand.)

## Technical details

Famicom Disk System image, 1 side. No mapper.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: the controllers are read at file 0 $6CE6. `$06FC`/`$06FD`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: worlds A to D

**When the title shows 8 stars or more, hold A and press Start** (file 0 $C480-$C48E).

`$07FB` becomes 1 and the game starts in world A. The stars count how often you finished the game (`$D29F`, saved on the disk). With fewer
stars the check is skipped and you start in world 1.

### Other checks

| Where | What it does |
|---|---|
| $C494 | Title: Select chooses Mario or Luigi |
| $C1C2 | Game Over: Select moves between continue and retry, Start chooses |
| $6204 | Start pauses |

Seen in MesenCE (26 December 2026): with the star count `$D29F` set to 8 by hand, A + Start on the title began WORLD A-1. Without the stars the same buttons began WORLD 1-1.
