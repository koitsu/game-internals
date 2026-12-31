# Silver Surfer (U)

Silver Surfer (USA).nes

- MD5: 931b4e588a6ae203a9776c3519decafc
- SHA1: cb8d631b0e795381351e36a668d608e36165926a
- SHA256: 381326a9f70f9de6ce050df99ec4f48fb5f5899192207c000b20163c8f652647

## Secrets

### How to enter a password

The password screen is hidden.

1. On the title picture hold **Up** on **both controllers**.
2. The password screen opens. **A** and **B** change the letter, **Left** and **Right** move, **Start** confirms.

Confirmed: tried in the emulator.

### Cheat passwords

After a cheat password you are back on the password screen. So you can enter several, one after another. They stay on until Reset.

| Password | What you get |
|---|---|
| **KJTTJK** | you are invincible |
| **SJM333** | endless continues |
| **68VKG9** | 8 continues instead of 4 |
| **J8SCL9** | 6 continues instead of 4 |
| **CKWJT4** | every life starts with a small orb at your side and all five dots in the status bar filled |
| **KCHDR4** | harder: enemies take 1 more hit |
| **S4FHFB** | harder still: enemies take 2 more hits |

Confirmed in the emulator: all seven are accepted, and the continues and the orb work. Invincibility and the harder games were not played; they come from reading the game's code.

### Stage passwords

The game has six enemies with three parts each. The face of the enemy is at the bottom right of the screen. After the password, press **Start** at ONE PLAYER GAME.

| Enemy (face) | First part | Second part | Third part |
|---|---|---|---|
| red face, white hair | FPNFR7 | 9KY3FG | GDXK4F |
| green face | 2SKSKQ | B73MSK | PL3ZZ5 |
| green reptile with teeth | MJXT8H | J3PS67 | RNHWDF |
| orange face, dark background | 5QRXD6 | CMN17D | TGQ2JT |
| yellow face | NSLWDF | LNQ283 | 1X1ZTS |
| white face, red background | JMDFWK | H6N7D4 | WVL3R9 |

Confirmed: tried in the emulator. All 18 were tried. That the three passwords of an enemy are parts 1, 2 and 3 in this order comes from the game's own numbers.

## Technical details

Mapper 4, 8x16K PRG, 32x8K CHR. NMI $07FD, RESET $FF60, IRQ $FD82.
Status: **from code; all seven cheat passwords were run in MesenCE, the harder modes and invincibility were not played.**

Pad routine: bank 7 $C95C. One byte per button: $031A-$0321 for controller 1, $0322-$0329 for controller 2, both combined in $032A-$0331.

The secrets are passwords, and the password screen itself is hidden:

**At the title picture, hold Up on both controllers.** The code is at bank 7 $D04D-$D055, which tests `$031D` and `$0325`. A and B change the
letter, Left and Right move, Start confirms. Seen in MesenCE.

### Secret: cheat passwords

The password screen (bank 0 $A769) compares the six characters with a table at $A926. The last seven entries do not lead to a stage; they switch something on. You return to the password screen, so several can be entered one after another.

| Password | Effect | Where |
|---|---|---|
| **KJTTJK** | invincible: the routine that kills the player returns at once | $06E6, $DBBA |
| **SJM333** | endless continues: a used continue is not subtracted | $06F9 bit 2, $D407/$D41D |
| **68VKG9** | 8 continues instead of 4 | bit 4, $D56A |
| **J8SCL9** | 6 continues instead of 4 | bit 3, $D571 |
| **CKWJT4** | start every life with the small orb at your side and all five dots in the status bar filled ($061B, $061D, $061E) | bit 5, $D5BA |
| **KCHDR4** | harder: enemies get 1 more hit point | bit 6, $F300, $FA21 |
| **S4FHFB** | harder still: enemies get 2 more hit points | bit 7, $F300, $FA21 |

Seen in MesenCE:

- All seven are accepted and set their flag.
- The number of lives stays the same (5, shown as x4 in play). The counter these three passwords change is `$05FB` / `$0627`, the **continues**.
  I cut the lives to one and died: with 68VKG9 the counter goes 8, 7, 6 with each continue, with SJM333 it stays at 4. J8SCL9 starts it at 6.
  An earlier version of this file called them lives.
- CKWJT4 gives a small orb that flies beside the surfer, and fills all five dots in the status bar.

The ending shows KCHDR4 as its password. If a harder mode is already on, it shows S4FHFB instead ($B589).

### Stage passwords

The table at $A926 holds them in the order of the list above, read row by row (number 0-17, stored in $06F8). At the start of the game the number is copied to `$05E7` and `$05FD` ($CF57).

### Reset

The flags in $06F9 and $06E6 are cleared when the program starts ($CECF). No reset trick found.

Seen in MesenCE (26 December 2026): all 18 stage passwords were typed. Each gives its number (0-17) in `$06F8` and later in `$05E7`, and that stage begins. The face in the status bar changes every three numbers. The made-up word BBBBBB leaves `$06F8` as it was.
