# Gun.Smoke (U)

Gun.Smoke (USA).nes

- MD5: 071cee3611e37dfb58fab341bed5e8c6
- SHA1: 57daceeb93cb53c27661a02d8f8e8345b708b632
- SHA256: 8378a94225bbd0be905dd100145de3a0fcd38d17dc4f23d0c1585e6695005395

## Secrets

There are two codes for the title screen. After a wrong button start the code again. **Start** is the last button of both codes and also begins the game.

### Machine gun with 300 shots

1. On the title screen press **A, A, A, A, Select, Select, Select, Select, Right, Right, Start**.
2. In the first stage press **Select**. The machine gun with 300 shots is in your list.

Confirmed: tried in the emulator.

### Aim with the D-pad

Normally B, A or both together choose the direction of your shots. With this code either button shoots, and the D-pad aims.

1. On the title screen press:
   - **A** once
   - **B** twice
   - **Right** 3 times
   - **Left** 4 times
   - **Up** 5 times
   - **Down** 6 times
   - **Start**
2. Hold **Left** or **Right** while you shoot to aim there. Without them you shoot straight ahead.

It stays on until Reset.

Confirmed: tried in the emulator.

### Leftover

A stage select of the developers is still in the game, but it cannot be opened.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $E4C6, RESET $E651.

Status: **from code; both title screen codes were run in MesenCE.**

Pad routine: bank 7 $C15A. `$F5` new, `$F7` held. Controller 1 (both read lines).
A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

Both codes are typed **on the title screen**. Bank 1 $B07F compares every press with two tables at once. A wrong press sends that
code back to its beginning.

### Secret 1: a special weapon with 300 shots

**A, A, A, A, Select, Select, Select, Select, Right, Right, Start**

Table $B244: 80 80 80 80 20 20 20 20 01 01 10. Start belongs to the code and also begins the game. `$4F` is set, and at the start
of the first stage bank 7 $E849 puts the second weapon in your inventory with 300 rounds.

Seen in MesenCE: the weapon is the **machine gun**. The inventory (Select) shows MACHINE GUN 300 next to NORMAL.

### Secret 2: aim with the D-pad

**A x1, B x2, Right x3, Left x4, Up x5, Down x6, then Start**

Table $B22F, 21 presses. `$4C` is set, and it changes how you shoot (bank 7 $EDFB). Normally B, A or both choose the
direction. With the code, either button shoots, to the left or right if you hold Left or Right and straight ahead
otherwise.

`$4C` and `$4F` are only cleared by switching off or Reset (`$4F` also when the weapon is handed out).

Seen in MesenCE: B alone shoots straight ahead with the code. Without it, B alone shoots to the left and A to the right.

### Leftover: a stage select that is never shown

Bank 1 $B0E3 is a small test screen: B changes `$4E` (0-2, the round of play), A changes `$41` (0-5, the
stage), Start begins, and holding Select + Up with Start also sets `$4C`. Nothing in the ROM jumps to it.

### Other checks

| Where | What it does |
|---|---|
| Bank 7 $CB56, $CBC1 | At certain places (one also needs Down held) `$7D` is set for you. These are hidden spots in the game, not codes |
| Bank 7 $F2D6 | Start pauses, Select opens the weapon screen |
| Bank 0 $B812, $BDAA | Weapon screen and shop |

### Reset

RESET clears the zero page without looking at the pad. No Reset counter.

### The Japanese disk version

The [Japanese disk](../../japan/f-j/gunsmoke-fds.md) has the same two lists. There the first code gives 400 shots, and the second one only shows the words ORE GA WARUKATTA ("It was my fault"). The disk also has a code to go on after GAME OVER; its list is not in the American ROM.
