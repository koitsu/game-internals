# Kickle Cubicle (U)

Kickle Cubicle (USA).nes

- MD5: 7472b9945c22c56fd2e3835f3a4e34fb
- SHA1: 0c2a482047176bc4877af5b4b0fdbea5ce132cd5
- SHA256: 41894aefb3a52d3f02175a4b5c364c4f6cea356af7b61b3252cd6cff40211912

## Secrets

### Hidden menu: Special Game at once

1. Hold **Down** on controller 1 while you switch the console on or press **Reset**. The screen stays empty and light blue. That is the menu.
2. Press one of these:

| Button | What it does |
|---|---|
| **Start** on controller 1 | begins the first world |
| **Select** on controller 1 | goes straight to the Special Game, which normally comes after the fourth world |
| **Up** on controller 2 | boss fight of world 1 and the scene after it, then back to the menu |
| **B** on controller 2 | sound test |

Confirmed: tried in the emulator, except B on controller 2, which comes from reading the game's code.

### Sound test

1. Hold **A + B** on controller 2 while you switch the console on or press **Reset**.
2. The screen SOUND COLLECTION opens. **A** and **B** change the number, the **D-pad** plays it.
3. Press **Reset** to leave. There is no other way out.

Confirmed: tried in the emulator.

### A jewel that finishes the round

1. Hold **A** on controller 2 at the moment the title opening ends. A different picture appears and a sound plays.
2. Play. In some rounds a small jewel appears after about 10 seconds. Touch it, and the round is finished at once.

It appears only in these rounds. Count the column and the row on the world map from the top left:

| World | Rounds (column, row) |
|---|---|
| 1 | 7,5 |
| 2 | 4,1 / 5,3 / 3,7 |
| 3 | 4,3 / 3,4 / 4,6 |
| 4 | 1,3 / 7,6 |

Partly confirmed in the emulator: the code works, and touching the jewel finished a round, with the round number set there by hand. The rounds in the table come from reading the game's code.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $C190, RESET $FFD0.

Status: **from code; the sound test and the hidden menu were run in MesenCE; the round-clear item was run with the round number set by hand.**

Pad routine: $C976/$C9D4. `$86` controller 1, `$89` controller 2.
A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The program reads the pads right after it starts (bank 3 $8000), so these work at power-on and after every Reset.

### Secret: sound test

Hold **A + B on controller 2** while you switch on or press Reset. The screen "KICKLE CUBICLE / SOUND COLLECTION / SOUND NUMBER"
comes up ($8188).

| Button | What it does |
|---|---|
| A | number +1 |
| B | number -1 |
| D-pad | play |

There is no way out except Reset.

### Secret: hidden menu

Hold **Down on controller 1** while you switch on or press Reset. The game waits in a menu ($801F) that shows no text, only a light blue screen.

| Button | What it does |
|---|---|
| controller 1 Start | begin the first world directly |
| controller 1 Select | go straight to the Special Game, normally reached after the fourth world |
| controller 2 Up | boss fight of world 1, then the scene after it, then back to the menu |
| controller 2 B | the sound test |

Seen in MesenCE: Start begins the first world, Select leads to the Special Game, and controller 2 Up to the hall of Koke, the boss of
world 1.

### Secret: round-clear item

Hold **A on controller 2** at the moment the title opening ends (bank 2 $A0B8). A different picture item appears, sound 4 plays,
and bit 4 of `$010F` is set. From then on, a hidden item appears some seconds after the start of certain rounds. **Touching it finishes the round at
once**: all enemies disappear, grass grows, and Kickle goes on without collecting the bags.

- The item is object $47 (bank 1 $A020), set up at the start of every round (bank 4 $99C1-$99E6). It waits for a short timer (about 10 seconds),
  then takes its place from the table at bank 1 $A6DE. For most rounds the table says $FF, which means no item.
- Rounds that have one, by their place on the world map (column and row of the map's 8x8 grid, counted from the top left):

| World | Rounds with the item (column, row) |
|---|---|
| 1 | 7,5 |
| 2 | 4,1 / 5,3 / 3,7 |
| 3 | 4,3 / 3,4 / 4,6 |
| 4 | 1,3 / 7,6 |

- Without the code the item is set up only when the last digit of `$B3` equals the last digit of `$010C` + 1.

Seen in MesenCE: with A held on controller 2 the item is set up in the first round, without it not. The first round has no place for one, so I set the
round number for the table (`$0119`) to $0B by hand and shortened the timer (`$045A` = 0). The item, a small jewel, then appeared next to Kickle.
Touching it cleared the round, and he flew away with his balloon as after a normal round. The rounds in the table were not played.

### Other checks

Start pauses ($83F1). Select during the pause has no useful effect.

### Reset

The RAM is cleared, so there is no Reset counter. The button checks are the ones above.
