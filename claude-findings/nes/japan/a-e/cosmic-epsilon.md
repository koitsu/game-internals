# Cosmic Epsilon (J)

Cosmic Epsilon (Japan) (Famicom 3D System).nes

- MD5: 38fee4532eab431395547a3d77671844
- SHA1: b70a2086551a78a0d7bdbcb5ecd55ed11af668e8
- SHA256: 861746e938bf3695ea1c93d56b0b6a6fc81bd88ab3b7db48dea2854efcbf00ed

## Secrets

There are five codes, and a continue after Game Over (at the end of the list). Enter the codes on the title screen, then press **Start**. You can enter more than one. A sound confirms each code, and most also show a text at the bottom of the screen.

### Invincible

Enemies and shots no longer hit you.

1. On the title screen press **Up, A, Right, B, Down, A, Left, B, Up, Select**.

Confirmed: tried in the emulator.

### Stage select

1. On the title screen press **A, B, Right, Left, Right, Left, Down, Down, Up, Up**.
2. STAGE SELECT and a number appear. Change it with **Up** and **Down** (1 to 8).
3. Press **Start**.

Confirmed: tried in the emulator.

### Hard mode in other colours

1. On the title screen press **Up, Down, Left, Right, A, Down, Up, Left, Right, B**.
2. The title shows ANOTHER WORLD! and all colours change.

Confirmed in the emulator: the text and the colours. From the code only: enemies shoot more often, and shots hit you from further away.

### Two texts for fun

- Press **Up, Up, Down, Down, Left, Right, Left, Right, B, A**: the title says "I AM NOT KONAMI".
- Enter the code for invincibility first, then press **Select, Up, B, Left, A, Down, B, Right, A, Up**: the title says "(C)1989 HOME DATA".

Confirmed: tried in the emulator.

### Continue after Game Over

1. After Game Over, when the picture stands still, hold **Select** and press **Start**.
2. The title comes back. Press **Start**: the new game begins at the stage where you died.

With **Start** alone you begin at the first stage again.

Confirmed: tried in the emulator.

## Technical details

Mapper 4, 8x16K PRG, 32x8K CHR. NMI $FF52, RESET $FF3D, IRQ $FFDC.

Status: **from code; all five codes were run in MesenCE.**

Pad routine: the controllers are read at bank 6 $A157. `$18` new, `$16` held.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: five title codes

On the title screen bank 6 $A80A keeps the last ten presses (`$06AC`, newest first) and compares them with five lists at $A8B8.
You can enter more than one code. A sound confirms each one, and most also show a text at the bottom of the title screen. Then press Start.

| Code | What it does |
|---|---|
| **Up, A, Right, B, Down, A, Left, B, Up, Select** | `$CA` = 1: enemies and shots no longer hit you (bank 6 $AE2A skips the test) |
| **A, B, Right, Left, Right, Left, Down, Down, Up, Up** | `$DA`: stage select. Up and Down now change a number from 1 to 8 on the title (`$20`, bank 6 $A841) |
| **Up, Down, Left, Right, A, Down, Up, Left, Right, B** | `$DB`: hard mode in other colours. The palette is shifted (bank 6 $A2DF), enemies shoot more often (bank 7 $CD41), and you are hit from further away ($20 instead of $19, bank 6 $A8FA) |
| **Up, Up, Down, Down, Left, Right, Left, Right, B, A** | Only a joke: the text "I AM NOT KONAMI" (text $92) |
| **Select, Up, B, Left, A, Down, B, Right, A, Up** | Only a text: "(C)1989 HOME DATA" ($94), and only when the first code is on. Without it nothing appears |

The stage select code is the Konami order played backwards.

Seen in MesenCE:

- First code: standing still, the player still had PL 2 after about 2,000 frames of stage 1. Without the code PL was down to 0.
- Stage select: the title shows STAGE SELECT and the number; with 5 the game started in space instead of over the sea.
- Hard mode: the title shows ANOTHER WORLD! and all colours change, also in play. More shots and the larger hit distance come from the code only.
- Joke code: I AM NOT KONAMI. Last code after the first one: (C)1989 HOME DATA.

### Other checks

| Where | What it does |
|---|---|
| Bank 6 $A358 | Title: Start |
| Bank 6 $A397 | Demo: Select or Start ends it. The demo also uses `$CA` |
| Bank 6 $A453 | Game Over: Start goes on. If Select is held too, the number of the stage (`$40`) is copied to the starting stage `$20` through the list at $A469; otherwise `$20` = 0 |

Seen in MesenCE (26 December 2026): a game started at stage 4 of the stage select was left alone until Game Over. With Select + Start `$20` stayed 4 and the next game began at the same place in space. With Start alone `$20` became 0 and the next game began at the first stage over the sea.
