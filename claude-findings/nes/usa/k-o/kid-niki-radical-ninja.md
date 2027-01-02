# Kid Niki - Radical Ninja (U) (PRG1)

Kid Niki - Radical Ninja (USA) (Rev 1).nes

- MD5: c312b0c68f7ae04eb39197bd60306929
- SHA1: 59a48b521520cb707fbc8a36be4deab87d130fce
- SHA256: 2b735aa52a07fa01aa24f1ab12b781f9b7f488a79bbc951f96d69b80da85b588

Kid Niki - Radical Ninja (USA).nes

- MD5: 456ac6fe477d1f88c7d7ad6fe38abe34
- SHA1: ea9549bf7fdee0b7a9d8c1d590d58d0aaf2518e8
- SHA256: 07677045fdbe4107633151326772c1e69bcbafbb24bc76d7f4a8b528a5fe50a1

## Secrets

There are no button codes, but rounds 1 to 7 have hidden places. Most of them are **shortcuts**: you go through a small room and come out several screens further on. Each works once per player.

### Hidden places

Screens are counted from 1, as at the bottom of the screen ("ROUND 1-9"). X and Y are the spot on that screen, counted from the top left corner, from 0 to 255. Touch the spot and do what the table says.

| Round-screen | X, Y | What you do there | You come out at |
|---|---|---|---|
| 1-9 | 24, 128 | **B** facing left, then **B** facing right | 1-11 |
| 1-10 | 136, 160 | **Down**, then **A**, then **B** facing right, then **B** facing left | 1-10 |
| 2-6 | 80, 24 | only touch it; it is high up | 2-9 |
| 2-10 | 128, 80 | in the air: **B** facing left, then **B** facing right | 2-11 |
| 3-8 | 16, 96 | press **A** four times | 3-10 |
| 3-4 | 192, 144 | touch five spots in turn: this one, (176, 80), (208, 144), (176, 80), (208, 144) | 3-4 |
| 4-1 | 40, 80 | hold **Down** for 3.5 seconds | 4-8 |
| 4-11 | 56, 128 | press **A** three times, then touch (112, 168), where something appears | 4-12 |
| 5-5 | 216, 136 | hold **Down** for 2 seconds | 5-5 |
| 5-8 | 80, 144 | hold **Down** for 1.6 seconds, then make noise in the Famicom microphone (not possible on a NES) | 5-12 |
| 6-4 | 128, 184 | only touch it | 6-7 |
| 6-9 | 184, 128 | touch eight spots in turn: this one, then (224, 72) and (184, 120) by turns | 6-9 |
| 7-3 | 96, 136 | hold **Down** for 2 seconds | 7-6 |
| 7-4 | 0, 136 | hold **Down** for 2 seconds | 7-6 |
| 7-4 | 160, 136 | hold **Down** for 2 seconds | 7-6 |
| 7-5 | 64, 136 | hold **Down** for 2 seconds | 7-6 |
| 7-5 | 224, 136 | hold **Down** for 2 seconds | 7-6 |

Confirmed: tried in the emulator, all of rounds 1 to 6 and one place in round 7 (the others there work the same way). The spots were moved to the hero for that, so their positions come from the code. For 5-8 the noise in the microphone was imitated; without it the place stayed closed.

## Technical details

Mapper 1, 16x16K PRG, CHR RAM. NMI $8020, RESET $FFC8.

Status: **from code; the hidden rooms were looked at in MesenCE, and so were the ways to open them (end of this file).**

Pad routine: $9064/$90B1. `$57` held, `$59`/`$5A` controller 2; the game uses `$5B`/`$5C`.
A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no button codes, but hidden places

### Hidden places

Rounds 1 to 7 have hidden places. **Most of them are shortcuts**: you go through a small room and come out several screens further on.
Each works once per player (`$05E0`).

Screens are counted from 1, as at the bottom of the screen ("ROUND 1-9"). X and Y are the spot on that screen, from the top left corner,
0 to 255. You have to touch the spot (about 24 pixels around it).

| Place | Round-screen | X, Y | What you do there | What is inside | You come out at |
|---|---|---|---|---|---|
| 0 | 1-9 | 24, 128 | B facing left, then B facing right | cave with skeletons | 1-11 |
| 1 | 1-10 | 136, 160 | Down, then A, then B facing right, then B facing left | room with candles | 1-10 |
| 2 | 2-6 | 80, 24 | only touch it; it is high up | no room, you are moved at once | 2-9 |
| 3 | 2-10 | 128, 80 | in the air: B facing left, then B facing right | cave with skeletons | 2-11 |
| 4 | 3-8 | 16, 96 | press A four times | night sky with clouds and birds | 3-10 |
| 5 | 3-4 | 192, 144 | touch five spots in turn: this one, (176, 80), (208, 144), (176, 80), (208, 144) | small closed cave | 3-4 |
| 6 | 4-1 | 40, 80 | hold Down for 208 frames (3.5 seconds) | purple cave with white boulders, eggs and small enemies | 4-8 |
| 7 | 4-11 | 56, 128 | press A three times, then touch (112, 168), where something appears | the inside of an animal, with a pipe at the end | 4-12 |
| 8 | 5-5 | 216, 136 | hold Down for 128 frames (2 seconds) | room with candles | 5-5 |
| 9 | 5-8 | 80, 144 | hold Down for 96 frames, then **make noise in the Famicom microphone** | hall with golden Buddhas, a ladder at the end | 5-12 |
| 10 | 6-4 | 128, 184 | only touch it | red room with three white figures | 6-7 |
| 11 | 6-9 | 184, 128 | touch eight spots in turn: this one, then (224, 72) and (184, 120) by turns | room with things that fly | 6-9 |
| 18 | 7-5 | 64, 136 | hold Down for 128 frames | five flying things | 7-6 |
| 19 | 7-4 | 160, 136 | the same | five black birds | 7-6 |
| 20 | 7-3 | 96, 136 | the same | a cat that throws things | 7-6 |
| 21 | 7-4 | 0, 136 | the same | a giant Buddha that counts down from 5 to 0 | 7-6 |
| 22 | 7-5 | 224, 136 | the same | as in place 18 | 7-6 |

- **Place 9 cannot be opened on a NES**, because a NES controller has no microphone.
- The spots of 5, 7 and 11 are on the same screen, one after the other.
- In the candle rooms the five candles go out one after the other. Then the room flashes, and you leave at the left edge ($90EC).
- Round 8 has no hidden place: its only entry lies outside the level. Places 12 to 17 are not used by any round.

**Where this comes from:** the spots are at bank 1 $B245-$B2B3 (read at $B206), the way to open each place at bank 10 $A905, and the rooms at bank 1 $AB45, with their
contents at bank 10 $898F. The positions of the spots are from code only.

Seen in MesenCE: I opened every place in the table by a memory change and looked at the room. The last column was read after making the game leave the room at once, the way its own
exits do (`$6B`). I did not play through the rooms, so I do not know how you leave 5, 10, 11 and 18 to 22, or what you can win there.

### Leftover code

Bank 0 $87E7 goes to the next level when you press Select. Nothing calls it.

### Reset

No button check and no Reset counter.

### Version: PRG0

The button code is the same. A lot of code moved, so the addresses in this file, which are for PRG1, do not fit here.
I did not compare the data of the hidden places.

### Read again in the code (26 December 2026)

The way to open the places was checked once more at some points: place 2 only needs a touch; "hold Down" counts frames in `$040E,x` as long as Down is held in `$5B` and starts again at 0 when it is let go ($AC3E for $80 frames, $AAE4 for $D0 frames). Only while you touch the spot; the first touch sets `$040C,x`. A place that was used has its bit in `$05E0`-`$05E2` (player 1) or `$05E3`-`$05E5` (player 2).

To test: easiest are 2-6, touch (80, 24), and 5-5, hold Down for 128 frames at (216, 136): a new bit in `$05E0`-`$05E2`, and `$05E7` = $80 when a room opens.

Seen in MesenCE (26 December 2026): the round was chosen by a change of the program in memory (the value 0 at bank 0 $81E6), the spot was moved to the hero at the start of the round (`$04A2`, `$04A4`, `$04A5` for the first spot of a round, `$0492`, `$0494`, `$0495` for the second), and other objects were switched off. Then only buttons:

| Place | Result |
|---|---|
| 0 (1-9) | `$05E0` bit $01, skeleton cave |
| 1 (1-10) | bit $02, candle room |
| 2 (2-6) | bit $04, at once on screen 2-9 |
| 3 (2-10) | bit $08, grey cave. The two B presses may be in two different jumps |
| 4 (3-8) | on screen 3-10 after four presses of A |
| 6 (4-1) | bit $40, purple cave |
| 8 (5-5) | `$05E1` bit $01, candle room |
| 10 (6-4) | `$05E1` bit $04, red room |
| 5 (3-4) | `$05E0` bit $20 after the five touches, small closed cave |
| 7 (4-11) | `$05E0` bit $80, the inside of an animal |
| 9 (5-8) | `$05E1` bit $02, hall with golden Buddhas |
| 11 (6-9) | `$05E1` bit $08 after the eight touches, room with things that fly |
| 20 (7-3) | `$05E2` bit $10, a room with things flying about |

In several runs an enemy hit the hero before the button sequence was finished, so clear the enemies first.

For places 5, 7 and 11 the spot was kept at the hero, so every touch came by itself. For place 9 the two reads of the microphone (bank 10 $ABBD and $ABCE) were replaced by reads of a counter that changes all the time (`$15`).

### The Japanese version

[Kaiketsu Yancha Maru](../../japan/k-o/kaiketsu-yancha-maru.md) has the same hidden places, with the same spots and the same ways out. On the Famicom the place in 5-8 can be opened, because controller 2 has a microphone.
