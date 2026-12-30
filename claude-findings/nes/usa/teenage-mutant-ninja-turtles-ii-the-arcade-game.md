# Teenage Mutant Ninja Turtles II - The Arcade Game (U)

Teenage Mutant Ninja Turtles II - The Arcade Game (USA).nes

- MD5: 2805945f74fcd4fe068f29a6a2625eab
- SHA1: 78e552f3d881451cead6060e4bfa9211c070d281
- SHA256: d4540da6c0ad508a1bb46e01c8724b43d7a03e973e79e011f1816fd79bd6e51f

## Secrets

### 10 lives and stage select

Enter one of these codes on controller 1, on the title screen where you choose 1 or 2 players. Then press **Start**.

| Code | What you get |
|---|---|
| **Up, Right, Right, Down, Down, Down, Left, Left, Left, Left, B, A** | 10 lives. The screen shows REST 9 |
| **Down** 5 times, **Right** 7 times, **B, A** | stage select |
| **B, A, B, A, Up, Down, B, A, Left, Right, B, A** | both |

In the STAGE SELECT, which comes after you choose a turtle, **Left** and **Right** change the stage and **A** begins.

After a wrong button start again. A new code replaces the one before.

Confirmed: tried in the emulator.

### Leftover

More buttons for the stage select (such as losing no energy) are still in the game, but they do nothing.

## Technical details

Mapper 4, 16x16K PRG, 32x8K CHR. NMI $FE0C, RESET $FDA1, IRQ $0050

Status: **from code; the three title screen codes were run in MesenCE.**

Pad routine: bank 15 $FEE0. New $38/$39 and $F8/$F9, held $3A/$3B and $FA/$FB.
Bits: A 80, B 40, Select 20, Start 10, Up 08, Down 04, Left 02, Right 01.

### Secret: three codes on the title screen

Enter them on controller 1 at the title screen where you choose 1 or 2 players, then press Start.

| Code | Effect |
|---|---|
| **Up, Right, Right, Down, Down, Down, Left, Left, Left, Left, B, A** | 10 lives |
| **Down x5, Right x7, B, A** | stage select menu |
| **B, A, B, A, Up, Down, B, A, Left, Right, B, A** | both |

The code at $CB36 follows all three lists at once (tables at $CB05, $CB12 and $CB21). A wrong button starts that list over. The result goes to $25: 1, $80 or $81. Entering another code replaces the first, which is why the third one exists.

- **Lives**, $D18C: if bit 0 of $25 is set, both players start with 9 in the lives counter instead of 2. The screen shows REST 9, and with the turtle in play that makes 10.
- **Stage select**, $D8CE: if bit 7 is set, a menu opens before the game starts. A begins the game.

| Button in the menu | What it does |
|---|---|
| Left, Right | stage |
| A | begin |

Seen in MesenCE: all three codes work. The first and third give REST 9. After the choice of a turtle, the second and third open STAGE SELECT, where Right
changes the stage, and the game begins there.

### Leftover: more functions for the stage menu

The code at $D970, right behind the menu's own code, adds three buttons: Up and Down for the position inside the stage ($B4), B for one more
life, and Select for a switch, $06D6. With the switch on, the turtles would lose no energy ($EBF2, bank 14 $8EDA) and enemies would lose all
of theirs with one hit ($EAA7). The menu's code ends before it, at $D964, and nothing in the ROM calls or points to $D970, so these buttons
do nothing. Seen in MesenCE: Up, Down, B and Select change nothing. An earlier version of this file said that they work.

### Other checks

| Address | Buttons | What it does |
|---|---|---|
| $CB80, $CB94 | Select, Start | title |
| $D3D1 | Start | pause |
| bank 9 $B889 | Start, Select, Up, Down | continue or end |
| bank 14 $8333-$892F | D-pad, A, B | moving and fighting |
