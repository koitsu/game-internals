# Magic of Scheherazade, The (U)

Magic of Scheherazade, The (USA).nes

- MD5: 5bc50446bebdad2a65551769f03a062a
- SHA1: 59b16dd7cd2694eef6a69786f9a9df921dbf3506
- SHA256: 3285b58b5aa8c0ab1b9a52402425f5ad0351dfaf09e71594562ec3fdeea03ce6

## Secrets

### Special passwords

1. On the password screen enter one of these, and nothing else.
2. Press **Start**.

| Password | What you get |
|---|---|
| **1W** | start in world 1 with a ready-made character, level 5 |
| **2W** | world 2, level 10 |
| **3W** | world 3, level 15 |
| **4W** | world 4, level 20 |
| **5W** | world 5, level 25, with 255 / 255 |
| **END** | the ending |
| **SOUND** | sound test, see below |

For the worlds the game asks for a name and for a class: Fighter, Saint or Magician. The password decides your level, weapons and items.

**Sound test:** **Up** or **Left** raises the number, **Down** or **Right** lowers it, **Start** plays it. Press **Reset** to leave.

Confirmed: tried in the emulator, except 4W, which comes from reading the game's code.

### The fourth wrong password is accepted

1. Enter only **W5** as the password. (W1 to W4 choose the other worlds.) The game refuses it.
2. Enter it again, **four times in a row**.
3. The fourth time the game says "If the password still does not work, I will allow you to start in that world." You start there with the same ready-made character as above.

Confirmed in the emulator up to that message. The start itself comes from reading the game's code.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $E3C9, RESET $E19B, IRQ $E19B.

Status: **from code; most of the special passwords and the fourth wrong password were run in MesenCE.**

Pad routine: $E4D0, controller 1 (the expansion port pad counts too). `$C0` held, `$C2` new.
A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Secret: special passwords

On the password screen, enter one of these and press Start:

| Password | Effect |
|---|---|
| **1W** | start in world 1 with a ready-made character |
| **2W** | the same for world 2 |
| **3W** | the same for world 3 |
| **4W** | the same for world 4 |
| **5W** | the same for world 5 |
| **END** | play the ending |
| **SOUND** | sound test |

The list is at bank 6 $B7CC and is compared at $B78C, before the ordinary password check. The length must match too, so enter nothing else.

- **World start** ($BAD1): sets the world (`$82`) and fills in level, equipment and items from the table at $BB1F. The stored level value
  is 4, 9, 14, 19 or 24 for worlds 1 to 5.
- **You choose the character yourself.** The game asks for a name and then for a class: Fighter, Saint or Magician. The password decides the level and what you own.
- Seen in MesenCE with a Fighter:

| Password | Chapter | Level | H / M | Weapons |
|---|---|---|---|---|
| 1W | 1, Water World Mooroon | 5 | 82 / 78 | Simitar, Flame |
| 2W | 2, Desert World Alalart | 10 | 132 / 115 | Dragoon, Stardust |
| 3W | 3, Forest World Samalkand | 15 | 172 / 185 | Kashim, Cimaron |
| 5W | 5, Evil Magician Sabaron | 25 | 255 / 255 | Legend, Isfa |

  4W was not tried; by the table it gives level 20 in world 4. The magic, the companions and the other items grow with the world too.
- Seen in MesenCE: END shows the ending text for ISFA, SOUND a number on the password screen.
- **END** ($BA25): puts the name "ISFA" in the save data and jumps to the ending at $BC7F.
- **SOUND** ($BA3C): Up or Left raises the number, Down or Right lowers it, Start plays it. There is no way out but Reset.

### Secret: the fourth wrong password is accepted

Real passwords begin with W and the world number. If you enter a wrong password that at least begins with **W1 to W5**, the game counts it
in `$0C`. The first three are refused. The **fourth in a row** is accepted, and you start in the world you named, with the same ready-made
character as above (bank 6 $B239 to $B252). A password that does not begin like that sets the count back to 0.

So entering just **W5** four times should have the same effect as 5W.

Seen in MesenCE: the first refusal says the password is wrong, the second and third that it is still wrong. After the fourth the game says
"If the password still does not work, I will allow you to start in that world." The start itself was not followed further.

### Leftover: free movement after a pause

After you unpause with **B + Start** held, the code at bank 6 $8B5D would enter a mode where the D-pad moves the player's map position
directly (`$AB`) and Select ends it. It first checks that the ROM bytes $FFF0 and $FFF1 are both zero. In this ROM they are $18 and $C8, so it
never happens. With both set to 0 it would work.

### Other checks

| Where | Buttons | What for |
|---|---|---|
| bank 6 $8B07, $8B27 | Select, Start | item menu, pause |
| bank 1 $AD8A | Select | leave a screen |
| bank 6 $B0B1, $B1D5, $B334 | A, B, D-pad, Start | password and name entry |
| bank 5 $846D to $AD09 | A, B, D-pad | play |

No name typed at the start is treated specially.

### Reset

RAM is cleared and no button is read.
