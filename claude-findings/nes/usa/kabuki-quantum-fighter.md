# Kabuki - Quantum Fighter (U)

Kabuki - Quantum Fighter (USA).nes

- MD5: 9c524de9fe9604740d6e502b359b3d12
- SHA1: cf9eeb5d3f50e0663e2121c558cbb68f62905d1c
- SHA256: 4a2dc8b1c166aa309fda6ee1058c0699ab3039446fd48861508a90f290f88b15

## Secrets

### Level select and help from controller 2

1. On the title screen, on **controller 2**, press **A exactly 8 times**, then **B exactly 4 times**, then **Right exactly 16 times**.
2. Start the game on controller 1.
3. On the ROUND START screen choose the round with **Up** and **Down** on controller 1. Press **A**, **B**, **Select** or **Start** to begin.
4. During play use controller 2:
   - **Up** and **Down**: more or less energy
   - **A**: finishes the level at once

ROUND C is the last one that works; it is a fight against a large boss. Do not choose ROUND D or E: the screen stays black and only Reset helps.

Confirmed in the emulator, except the energy buttons, which come from reading the game's code.

### Sound test

1. During the opening, hold exactly **B + Select + Down** on controller 1 while the **second page** of the text is shown. You can hold the buttons from before the text begins.
2. **Up** and **Down** choose a sound from 0 to 17, **A** plays it.
3. Press **Reset** to leave. There is no other way out.

The same screen comes after the ending when you press **B**.

Confirmed: tried in the emulator from the opening.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $F8B1, RESET $F747.

Status: **from code; the title screen code and the sound test were run in MesenCE.**

Pad routine: $F34A/$F355. `$037E,x` held, `$0380,x` new.
A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: level select and help from controller 2

On the title screen, use **controller 2**:

1. press **A exactly 8 times**,
2. then **B exactly 4 times**,
3. then **Right exactly 16 times**.

The three counts are in `$06C3`, `$06C4` and `$06C5` (loop bank 6 $BBBE, check $BC1B). They pass when their OR is $1C ($BCC2).
Then start the game on controller 1. You get:

| Where | Button | What it does |
|---|---|---|
| Screen before the level ($BC8E) | controller 1 Up / Down | start level `$068B` +1 / -1 |
| Same screen | controller 1 A, B, Select or Start | begin |
| In the game ($C658) | controller 2 Up / Down | energy `$068E` up / down (0 to 30) |
| In the game | controller 2 A | the level is finished at once (`$7A` = 4) |

The code does not limit the level number. The level tables cover 0 to 12, so stay between the first level and ROUND C.

Seen in MesenCE: the three counts reach 8, 4 and 16. On the ROUND START screen Up changes the round, and A on controller 2 finishes the level at once.
The highest usable choice, ROUND C (`$068B` = 12), is a fight against a large boss. ROUND D and ROUND E are shown too, but
then the screen stays black (watched for 1100 frames); only Reset helps.

### Secret: sound test

While the **second page of the opening text** is shown (about 3 seconds, loop bank 6 $B905), hold exactly
**B + Select + Down** on controller 1.

The sound test (bank 5 $9D41) has 18 sounds, 0 to 17. Up and Down choose, A plays. There is no way out except Reset.
The game shows the same screen after the ending, when you press B ($BDB2).

Seen in MesenCE: the screen shows SOUND 00 and the words "I'll be back. Watch for my next adventure." You can hold the three buttons from before the
opening text on.

### Leftover test code

Bank 4 ($8932, $8942, $AAB7) and bank 6 ($80E1) move objects with controller 2. I did not prove that the game can reach them.

### Reset

No button check and no warm-start signature.
