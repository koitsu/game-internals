# Zelda II - The Adventure of Link (U)

Zelda II - The Adventure of Link (USA).nes

- MD5: e6dd4104fa46eb4bef2cb52dc341dd38
- SHA1: 08fa60f23e477752fdd850b1fd4171c6ca025127
- SHA256: 9fca03064a5113e6a92f550d9f42bac9ac1ae248a84df1f653d7cd7f76a1803d

## Secrets

### Save without dying

1. Press **Start** to pause.
2. Hold **Up + A** on **controller 2**, and nothing else.
3. The screen where you can continue or save appears.

It works on the map, and in towns, caves and palaces.

Confirmed: tried in the emulator on the map and in the North Palace.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C07B, RESET $FF70, IRQ $FFF0

Status: **from code; the pause code was run in MesenCE.**

Pad routine: bank 7 $D349, read until two readings agree. New $F5/$F6, held $F7/$F8.
Bits: A 80, B 40, Select 20, Start 10, Up 08, Down 04, Left 02, Right 01.

### Secret: save without dying

Pause the game with **Start**, then hold **Up + A** on **controller 2** (nothing else). The game goes straight to the screen where you can continue or save.

- On the map, the check is bank 0 $A19F. In towns, caves and palaces it is $A1DD, while the window with the spells is open.
- $F8 must be exactly $88. The code then sets the game state to 2 ($076C, $076D) and calls up that screen ($0736 = 5).

Seen in MesenCE: the CONTINUE / SAVE screen comes up, both on the map and in the North Palace. Without the pause the same buttons do nothing.

### Other checks

| Address | Buttons | What it does |
|---|---|---|
| bank 5 $A795 | Start | leaves the title |
| bank 5 $B290-$B8C4 | Start, Select, D-pad, A, B | choosing, naming and erasing saved games |
| bank 0 $9D9D, $9F3D, $A25D | Start | opens and closes the pause |
| bank 0 $8DD6 | Select | casts the chosen spell |
| $CA77 | Start | goes on after losing |

The names you enter are not compared with anything.
