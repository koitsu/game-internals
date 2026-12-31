# Klax (Tengen)

Klax (USA) (Unl).nes

- MD5: 745383d990585e2e489036e1851635e6
- SHA1: 852bb8babebb62c27f4045d5e0346c2db8f2cce2
- SHA256: 631379e23854beacda6bdcbd708b3fb12623e8a4082fe35f70792cc5244e91c6

## Secrets

### Restart the game

1. Press exactly **A + B + Select + Start** together, on either controller.
2. The game restarts, as if you had pressed Reset.

Confirmed: tried in the emulator.

### Play a small ball-and-bat game

No code is needed, but it is easy to miss.

1. In the main menu choose **STUFF**, the third line.
2. Move down to **BLOB BALL** and press **A**.
3. Leave it with **Select**.

Confirmed: tried in the emulator.

### Change the music in the pause

1. Pause the game.
2. Press **B** for the next music.

Confirmed: tried in the emulator.

### Hear more sounds

On the line **DRUM TEST** of the STUFF screen, **A**, **B** and **Select** each play another drum sound. The screen tells you so itself.

Partly tried: the line is there in the emulator, but the sounds were not listened to.

## Technical details

Mapper 64, 4x16K PRG, 8x8K CHR. NMI $F57E, RESET $FC59, IRQ $E0C4.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: $E9A0. `$8F`/`$90` held, `$97`/`$98` new.
A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret codes found

### Other checks

| Where | Buttons | What it does |
|---|---|---|
| $F58E | exactly A + B + Select + Start on either controller | restart, like Reset |
| Bank 0 $B353 | Up, Down, A, Start | main menu |
| Bank 0 $B732 | Up, Down, A, B | options; B plays the chosen music on the music line |
| Bank 0 $B8DF | Up, Down, A, B, Select | sounds screen; line 1 has a second sound on B and a third on Select |
| Bank 0 $BD20 | Up, Down, A, B, Select | small ball-and-bat game, a normal line of the sounds screen ($B975); Select leaves |
| Bank 3 $EC11 | B | next music while the game is paused |

The last two are easy to miss, but the game's own menus lead to them. No code is needed.

### Reset

RESET compares 5 bytes at `$06D4` with $FC54. If they match, the options and high values in `$06CE` to `$06D1` are kept.
No Reset counter and no button check.

Seen in MesenCE (26 December 2026): the four buttons restart the game, on controller 1 and on controller 2.

Seen in MesenCE (26 December 2026): the third line of the main menu, STUFF, has the lines DRUM TEST, BLOB BALL, SOUND TEST and EXIT. A on BLOB BALL opens the ball-and-bat game.

Seen in MesenCE (26 December 2026): the line DRUM TEST itself says 'A' 'B' 'SELECT'. The sounds were not listened to.

Seen in MesenCE (26 December 2026): in the pause each press of B raised the number of the music, `$06CF`, from 0 to 1, 2 and 3. The music itself was not listened to.
