# Abarenbou Tengu (J)

Abarenbou Tengu (Japan).nes

- MD5: 095f88037d8a37a83ae54a305340e8bd
- SHA1: 8d8453a47c007f9be8e8d420fc8509c2cdea613c
- SHA256: 628802cee1f3dd2a9642cffc0496c31260c6fbfdc4d98cd63a84ea8afcf77cd8

## Secrets

This is the Japanese version of Zombie Nation, and the secrets are the same ([zombie-nation.md](../../usa/u-z/zombie-nation.md)). There they were tried in the emulator; in this version they were only read in the code.

### Refill your health

1. Press **Start** to pause.
2. Press **Up, Up, Down, Down, Left, Right, Left, Right**.
3. Press **Start** again. Your health is full. This works only a limited number of times.

Confirmed: tried in the emulator.

### Invincibility: press Reset 77 times

1. Switch the console on. Then press **Reset** exactly 77 times.
2. Start a game and enter the code above in a pause. Your health is now refilled all the time.

Confirmed: tried in the emulator.

### Choose the round: press Reset 25 times

1. Switch the console on. Then press **Reset** exactly 25 times.
2. On the title screen press **Up, Up, Down, Down, Left, Right, Left, Right**. Do it **twice**, because the game sometimes misses a button. Then press **Start**.
3. The menu SPECIAL ROUND SELECT opens. You choose a round, a boss, the edit mode or the ending. **A + B + Start** on the edit mode should open a viewer for the pictures.

Confirmed: tried in the emulator.

### Sound test

1. Hold exactly **A + B + Up** on controller 1 while you switch the console on or press **Reset**, until the sound test opens.
2. **Left** and **Right** choose the first or the second number, **Up** and **Down** change it.
3. **B** plays the first number, **A** the second. **Start** leaves.

Confirmed: tried in the emulator.

### Self-test of the cartridge

Hold **A + B + Up + Left** on **controller 2** while you switch on or press **Reset**. The game adds up its own data and shows two sums. Any button on controller 1 leaves.

Confirmed: tried in the emulator.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $FC97, RESET $FEDE, IRQ $FE36.

Status: **from code, not yet run.**

Pad routine: the controllers are read at bank 7 $F9CF. `$BE`/`$BF` new, `$BC`/`$BD` held.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

This is the Japanese version of Zombie Nation. All its secrets are the same; see [zombie-nation.md](../../usa/u-z/zombie-nation.md) for how each works.
Only the addresses differ.

### Secret: the title code

**On the title: Up, Up, Down, Down, Left, Right, Left, Right.** The list is at bank 7 $FC8F, newest press first. It sets the
flag `$D1`.

**What it does: entered during the pause, it fills your health up completely.** This works only a limited number of times ($EF4B-$EF60, counter `$0551`).
Entered on the title, it is the second half of the two Reset secrets below.

### Secret: Reset counts

`$010F` goes up by one at each Reset (bank 7 $FBB6).

The Resets alone do nothing. You need the button code as well:

- **25 Resets, then the code on the title, then Start** ($EB23): the hidden round select menu (bank 6 $9C01), where you choose the round or boss to start with. It also has an edit mode, and A+B+Start opens a tile viewer
  (bank 6 $9E4D).
- **77 Resets, then the code during the pause** ($EF4B): invincibility. Your health `$17` is set to full ($7F) every frame ($EF5E), and no refill is used up.

### Secret: sound test

**Hold exactly A+B+Up** on the title ($E7DC, `$C8`). Two numbers appear ($DA46-$DABD):

| Button | What it does |
|---|---|
| Left / Right | choose the first or the second number |
| Up / Down | change it, 0 to 43 (hexadecimal) |
| B | plays the first number |
| A | plays the second number |
| Start | leaves |

### Secret: checksum screen

**Hold A+B+Up+Left on controller 2** at start-up ($FC2A, `$CA`). The game adds up all bytes of its graphics and of its program and shows both sums
(bank 6 $A2A3). Any button on controller 1 leaves.

### Read again in the code (26 December 2026)

The sound test: the buttons are not looked at all the time on the title. $E7D9 to $E7E6 compares the held buttons `$BC` with $C8 once, at the end of the short start of the title ($E780 to $E7D9). So they must be held from power-on or Reset. A match sets `$CA` = 4, which leads to the sound test at $DA46.

In the sound test: B (`$BE` & $40) copies `$72`, the first number, to `$5F`; A (`$BE` & $80) copies `$73`, the second number, to `$5E`. So the table above is right: B = first, A = second.

To test: hold A + B + Up from Reset: `$CA` = 4, two numbers on the screen; Up: `$72` = 1; B: `$5F` = `$72`; Right, Up, A: `$5E` = `$73`; Start: `$C9` = 0 and `$CA` = 0.

Seen in MesenCE (26 December 2026): A + B + Up held from power-on: the screen SOUND TEST SCREEN with B-SW and A-SW came.

Seen in MesenCE (26 December 2026): health `$17` was set to $10 by hand each time. Code in the pause: $7F again, once. With the Reset count `$010F` at 77 (set by hand; 77 real Resets do give $4D) the health went back to $7F every time it was lowered. 25 real Resets, the code twice on the title, Start: SPECIAL ROUND SELECT with ROUND 1, BOSS 1, EDIT MODE, ENDING. After the code once `$D1` stayed 0. A + B + Up + Left on controller 2 from power-on: CHECK SUMS, CHA 136A, PRG 1FB3. The viewer for the pictures was not opened.
