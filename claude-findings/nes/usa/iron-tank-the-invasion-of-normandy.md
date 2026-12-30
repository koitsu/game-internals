# Iron Tank - The Invasion of Normandy (U)

Iron Tank - The Invasion of Normandy (USA).nes

- MD5: babd12e16b426f97be1d8889ec92f628
- SHA1: ee6efe22c12f354ba6d99507f4871362204a79bc
- SHA256: e219538626a929b5b6c570b9b2d9843afba171d3032de0bd3122f38077a71184

## Secrets

### Start anywhere in the game

The game shows a 7-digit code at the end of a game, so that you can go on from the same place. It never checks if you really got there, so you can use any code from this list.

1. On the title screen choose **PASS WORD**.
2. Enter one of the codes below.

The numbers follow the map, from the start of the game (1) to the last start place (78). Whether you visit the places in this order in a real game was not checked.

| No. | Code | You start in | | No. | Code | You start in |
|---|---|---|---|---|---|---|
| 1 | **2655337** | the beach where the game starts | | 40 | **3012891** | forest |
| 2 | **1637316** | white walls | | 41 | **2000036** | islands with wooden bridges |
| 3 | **0629531** | white walls | | 42 | **2655340** | islands with wooden bridges |
| 4 | **7619215** | white walls | | 43 | **1645024** | islands with wooden bridges |
| 5 | **6603733** | railway | | 44 | **7619226** | islands with wooden bridges |
| 6 | **6590870** | valley | | 45 | **6601161** | concrete area |
| 7 | **5583093** | railway | | 46 | **5588262** | harbour |
| 8 | **4570230** | railway | | 47 | **4567622** | forest |
| 9 | **3559914** | railway | | 48 | **2544407** | forest |
| 10 | **2546971** | forest | | 49 | **1531500** | forest |
| 11 | **1531497** | forest | | 50 | **0513443** | concrete area |
| 12 | **0516015** | large bridge | | 51 | **5472163** | forest |
| 13 | **7500533** | forest | | 52 | **4456681** | forest |
| 14 | **6487670** | park in a town | | 53 | **2438624** | concrete area |
| 15 | **4461872** | concrete area | | 54 | **1423142** | harbour |
| 16 | **3446390** | forest | | 55 | **0410243** | forest |
| 17 | **2430916** | large bridge | | 56 | **7399927** | highway |
| 18 | **1415434** | forest | | 57 | **6374121** | highway |
| 19 | **0399952** | park in a town | | 58 | **5363805** | highway |
| 20 | **6387017** | concrete area | | 59 | **3338007** | forest |
| 21 | **5361211** | forest | | 60 | **3332841** | forest |
| 22 | **4348356** | valley | | 61 | **2325085** | islands with wooden bridges |
| 23 | **3340571** | railway | | 62 | **1319927** | islands with wooden bridges |
| 24 | **2327716** | railway | | 63 | **0304445** | islands with wooden bridges |
| 25 | **1317333** | railway | | 64 | **7283805** | islands with wooden bridges |
| 26 | **1309636** | forest | | 65 | **6265740** | concrete area |
| 27 | **5260571** | forest | | 66 | **4250266** | harbour |
| 28 | **4242550** | forest | | 67 | **3237367** | forest |
| 29 | **3227076** | canyon | | 68 | **3227043** | highway |
| 30 | **0188335** | valley | | 69 | **1201245** | highway |
| 31 | **5149674** | forest | | 70 | **0190921** | highway |
| 32 | **4136731** | forest | | 71 | **7172864** | forest |
| 33 | **3126415** | highway | | 72 | **5149641** | forest |
| 34 | **1100617** | highway | | 73 | **4136742** | forest |
| 35 | **1090293** | highway | | 74 | **3121260** | concrete area |
| 36 | **0072272** | forest | | 75 | **2108361** | forest |
| 37 | **6049013** | forest | | 76 | **1092887** | forest |
| 38 | **5036150** | forest | | 77 | **7072247** | town street |
| 39 | **3018057** | concrete area | | 78 | **7069664** | town square |

Confirmed: all 78 codes were tried in the emulator. Each one started the game at the place in the list.

### Other secrets

No secret button code and no other special number was found.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C21D, RESET $C000.

Status: **from code; the codes for all 78 start places were run in MesenCE.**

Pad routine: $EDEA. `$30` held, `$22` new, `$20` direction.
A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret codes found

No sequence check and no hidden combination. No special number is built into the 7-digit code screen either.

### How the 7-digit code works

The game shows a code at the end of a game, so you can go on from the same place. $FF6A checks it and $C568 makes it.

- The five digits in the middle are one number, H x 256 + L. H is the place in the game. L holds one more bit, b.
- L must be 2 x (H XOR b) + b, cut to one byte.
- S = H + L + $AB, cut to one byte. The first digit is bits 4-6 of S, the last digit is bits 0-2.

The check does not ask whether you ever reached that place, so **you can start anywhere in the game with a code from the list below**.

H and b together are a screen number. $C8AB looks it up in the last row of the map pages (bank 0, $A0F0 and on) and gets the number of a start place; the table at
bank 1 $BF30 has the real start screen for each one. There are 78 different places. Many codes lead to the same place; the list has one for each.

#### Codes for every start place

Choose PASS WORD on the title and enter the code. The list follows the map from the start (1) to the last start place (78). I did not check\nwhether real play visits the places in this order.

| No. | Code | H/b | You start in | | No. | Code | H/b | You start in |
|---|---|---|---|---|---|---|---|---|
| 1 | 2655337 | FF/1 | the beach where the game starts | | 40 | 3012891 | 07/1 | forest |
| 2 | 1637316 | FC/1 | white walls | | 41 | 2000036 | 05/1 | islands with wooden bridges |
| 3 | 0629531 | F8/1 | white walls | | 42 | 2655340 | 01/1 | islands with wooden bridges |
| 4 | 7619215 | F4/1 | white walls | | 43 | 1645024 | FF/0 | islands with wooden bridges |
| 5 | 6603733 | F1/1 | railway | | 44 | 7619226 | F9/0 | islands with wooden bridges |
| 6 | 6590870 | EB/1 | valley | | 45 | 6601161 | F1/0 | concrete area |
| 7 | 5583093 | E6/1 | railway | | 46 | 5588262 | EA/0 | harbour |
| 8 | 4570230 | E3/1 | railway | | 47 | 4567622 | E4/0 | forest |
| 9 | 3559914 | DE/1 | railway | | 48 | 2544407 | DD/0 | forest |
| 10 | 2546971 | D9/1 | forest | | 49 | 1531500 | D4/0 | forest |
| 11 | 1531497 | D5/1 | forest | | 50 | 0513443 | CF/0 | concrete area |
| 12 | 0516015 | CF/1 | large bridge | | 51 | 5472163 | C8/0 | forest |
| 13 | 7500533 | C9/1 | forest | | 52 | 4456681 | B8/0 | forest |
| 14 | 6487670 | C3/1 | park in a town | | 53 | 2438624 | B2/0 | concrete area |
| 15 | 4461872 | BD/1 | concrete area | | 54 | 1423142 | AB/0 | harbour |
| 16 | 3446390 | B4/1 | forest | | 55 | 0410243 | A5/0 | forest |
| 17 | 2430916 | AE/1 | large bridge | | 56 | 7399927 | A0/0 | highway |
| 18 | 1415434 | A8/1 | forest | | 57 | 6374121 | 9C/0 | highway |
| 19 | 0399952 | A2/1 | park in a town | | 58 | 5363805 | 92/0 | highway |
| 20 | 6387017 | 9C/1 | concrete area | | 59 | 3338007 | 8C/0 | forest |
| 21 | 5361211 | 94/1 | forest | | 60 | 3332841 | 84/0 | forest |
| 22 | 4348356 | 8D/1 | valley | | 61 | 2325085 | 82/0 | islands with wooden bridges |
| 23 | 3340571 | 88/1 | railway | | 62 | 1319927 | 7E/0 | islands with wooden bridges |
| 24 | 2327716 | 85/1 | railway | | 63 | 0304445 | 7C/0 | islands with wooden bridges |
| 25 | 1317333 | 80/1 | railway | | 64 | 7283805 | 76/0 | islands with wooden bridges |
| 26 | 1309636 | 7B/1 | forest | | 65 | 6265740 | 6E/0 | concrete area |
| 27 | 5260571 | 77/1 | forest | | 66 | 4250266 | 67/0 | harbour |
| 28 | 4242550 | 63/1 | forest | | 67 | 3237367 | 61/0 | forest |
| 29 | 3227076 | 5E/1 | canyon | | 68 | 3227043 | 5C/0 | highway |
| 30 | 0188335 | 58/1 | valley | | 69 | 1201245 | 58/0 | highway |
| 31 | 5149674 | 47/1 | forest | | 70 | 0190921 | 4E/0 | highway |
| 32 | 4136731 | 3A/1 | forest | | 71 | 7172864 | 4A/0 | forest |
| 33 | 3126415 | 35/1 | highway | | 72 | 5149641 | 43/0 | forest |
| 34 | 1100617 | 31/1 | highway | | 73 | 4136742 | 3A/0 | forest |
| 35 | 1090293 | 27/1 | highway | | 74 | 3121260 | 34/0 | concrete area |
| 36 | 0072272 | 23/1 | forest | | 75 | 2108361 | 2F/0 | forest |
| 37 | 6049013 | 1C/1 | forest | | 76 | 1092887 | 2A/0 | forest |
| 38 | 5036150 | 13/1 | forest | | 77 | 7072247 | 24/0 | town street |
| 39 | 3018057 | 0E/1 | concrete area | | 78 | 7069664 | 1B/0 | town square |

Seen in MesenCE: all 78 codes were typed on the code screen. Each one was accepted and started the game at the place in the table.

### Other checks

| Where | What it does |
|---|---|
| $C0ED | Start pauses |
| $C625 | Title menus |
| $FEAA | Code screen: D-pad and A or B |
| $FB5F | Select closes the weapon and map screen |

### Reset

RESET keeps the high score if `$01D8`/`$01D9` hold $59 $4B. No button check, no Reset counter.
