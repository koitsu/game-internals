# Ring King (U)

Ring King (USA).nes

- MD5: 76d1648b93c0393ace5c80395455859b
- SHA1: 1dd98b2b9a755341b031f21ea92f624de4dac566
- SHA256: e4b5989bc51d4c970ce52a6bf50c215a1edf58eba025b3882f97b835b3a6b452

## Secrets

### Your boxer never gets tired

The boxer of player 1 (blue, on the left) loses no energy, so he cannot be worn down and knocked out. He can still lose on points. The price: the game no longer gives you a real password, so you cannot save your boxer.

You need two controllers. On the screen where you hand out points before a fight, press these ten buttons in order:

1. Controller 2: **A**
2. Controller 1: **A**
3. Controller 1: **Select**
4. Controller 1: **A**
5. Controller 2: **B**
6. Controller 1: **Select**
7. Controller 2: **A**
8. Controller 2: **B**
9. Controller 1: **B**
10. Controller 1: **B**

After a wrong button start again. The code stays on until Reset. The password shown is then always ANTAWATUYOI (Japanese for "you are strong").

Confirmed: tried in the emulator.

## Technical details

Mapper 206, 4x16K PRG, 8x8K CHR. NMI $C0C4, RESET $FFDA, IRQ $FFDA.
Status: **from code; the code was run in MesenCE.**

Pad routine: bank 1 $9DFF (controller 1 -> $0712) and $9E57 (controller 2 -> $0714). Each pad is read twice and the results ANDed. Previous values are in $0713/$0715.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

$CAEC turns each new press into an event number in $1C.
Controller 1: 1 Up, 2 Down, 3 Right, 4 Left, 5 A, 6 B, 7 Start, 8 Select.
Controller 2: 9 Up, 0A Down, 0B Right, 0C Left, 0D A, 0E B.

### Secret: ten-press code on the point screen

**What it does: player 1's boxer (blue, on the left) no longer loses any energy, so he cannot be worn down and knocked out.** He can still lose on
points. The price: the game no longer gives real passwords, so you cannot save your boxer.

On the screen where you hand out points before a fight ($04AF = 2, code $C1EB/$C232), press these ten buttons in order, using both controllers:

1. Controller 2 **A**
2. Controller 1 **A**
3. Controller 1 **Select**
4. Controller 1 **A**
5. Controller 2 **B**
6. Controller 1 **Select**
7. Controller 2 **A**
8. Controller 2 **B**
9. Controller 1 **B**
10. Controller 1 **B**

The list is at bank 3 $C24D: `0D 05 08 05 0E 08 0D 0E 06 06`. An earlier version of this file had presses 7 and 10 on the wrong controller. $55 counts the progress. Any wrong button starts the code over. A complete code sets $07E7 = 1 ($C259, the only place that writes it).

What $07E7 does:

- $AF9F (bank 0): the boxer whose record has bit 0 of byte 0 clear no longer loses stamina.
- $ACEA: the damage calculation is skipped when the attacker has that bit set, so the other boxer appears not to be hurt.
- $BB50: the password shown is always the fixed text at bank 2 $BC84, "ANTAWATUYOI" (Japanese "anta wa tsuyoi", "you are strong"), instead of a real one.

Seen in MesenCE, in a training fight where player 1 only stands there: with the code his energy bar stays full after 41 hits. Without it the bar
is nearly empty after 23 hits, and later he is knocked down. After the fight (lost on points) the password reads ANTAWATUYOI. The
round clock was shortened by hand to get there.

Nothing found clears $07E7 except a reset.

### Other checks

| Where | What |
|---|---|
| Title | Start and the menu directions only |
| Password | Real passwords carry checksums ($CCD8-$CD48); no special word found |

### Reset

Reset clears RAM. There is no warm-boot check and no reset counter.
