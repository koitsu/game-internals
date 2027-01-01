# Rainbow Islands - The Story of Bubble Bobble 2 (U)

Rainbow Islands (USA).nes

- MD5: 819469b51c584dd30eff840b87d89b68
- SHA1: 01ac9f2dacdb8c9f2226d77d6048e7e31592a618
- SHA256: 10b438f1c6f26d91f7055d52680b6d232da4e487172e8de874ff8fd0c76176bb

## Secrets

There are three codes, all on controller 1. A sound plays when a code is right. Press one button at a time and let go before the next. Two buttons down together spoil the code.

### Island select

1. On the title screen press **Left, B, Right, Up, Down, Left, Right, B**. WORLD and a number appear.
2. Press **A** to change the island (1 to 7).
3. Press **Start** to begin there.

After island 7 you can then choose an island again instead of seeing the ending, unless you have all the large diamonds.

Confirmed: tried in the emulator. (The end of island 7 was forced there by hand. The exception with the diamonds comes from reading the game's code.)

### All three power-ups

You walk faster, your rainbows are longer and they come out faster.

1. Press **Start** to pause.
2. Press **Up, Down, Left, Right, A, A, B, B**.

It works once. After a continue or in a new game you can use it again.

Confirmed: tried in the emulator.

### Sound test

1. On the title screen press **Up, Left, Right, Down, A, B, A, Up**. The screen SOUND SELECT opens.
2. **A** goes up and **B** goes down (0 to 40), **Start** plays the sound.
3. Press **Reset** to leave. There is no other way out.

Confirmed: tried in the emulator.

### The boss of the eighth island gives up

1. When its boss appears, tap **Select** again and again. It works for about one second, and again each time the boss changes its direction.
2. One hit is now enough.

Not tried in this version: this comes from reading the code. The code is the same as in the [Japanese version](../../japan/p-t/rainbow-islands-the-story-of-bubble-bobble-2.md), where the button was tried.

## Technical details

Mapper 2, 8x16K PRG, CHR RAM. NMI $E74C, RESET $DE59, IRQ $E796.

Status: **from code; both title screen codes, the end of island 7 and the pause code were run in MesenCE.**

Pad routine: bank 7 $DF6F. New presses $F5/$F6 (controller 1/2), held $F7/$F8.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

There are three button codes, all on controller 1. $D9D3 keeps the last eight presses, newest first, in $05AD-$05B4. $D9ED compares them with a list of eight bytes, and also plays a sound when they match. Press one button at a time and let go before the next one: every change of the held buttons is stored, so two buttons down together count as an extra press.

### Secret: sound test

On the title screen: **Up, Left, Right, Down, A, B, A, Up**.

A screen headed "SOUND SELECT" comes up ($D96E). A goes up, B goes down (0 to 40) and Start plays the sound. There is no way out except Reset.

List at $DA0E: `08 80 40 80 04 01 02 08` (backwards, as stored).

Seen in MesenCE: SOUND SELECT and the number appear on the title screen, and A raises the number.

### Secret: island select

On the title screen: **Left, B, Right, Up, Down, Left, Right, B**.

"WORLD" and a number come up in place of the start text ($DA26). A changes the island (1 to 7), Start begins there.

List at $DA16: `40 01 02 04 08 01 40 02`.

The game remembers that this was used ($05AA). After island 7 you then get a screen to choose an island instead of the ending ($CECA), unless $0598 (the large diamonds) is full.

Seen in MesenCE: WORLD 1 appears, two presses of A make it WORLD 3, and Start begins there. Finishing island 7 (forced in memory) leads to a screen
"SELECT WORLD 7". With `$05AA` set back to 0 by hand the ending comes instead.

### Secret: all three power-ups

While the game is **paused**: **Up, Down, Left, Right, A, A, B, B**.

It sets bits 0, 1 and 2 of $24 ($D964). These are the lasting power-ups you normally get from items:

- bit 0: faster walking ($C0A0 moves the player twice in every second frame)
- bit 1: longer rainbow ($C7E1)
- bit 2: rainbow comes out faster ($C821, a step every 2 frames instead of every 4)

It works once ($05B5). Starting a new game or using a continue makes it available again ($CDFC).

List at $DA1E: `40 40 80 80 01 02 04 08`.

Seen in MesenCE: `$24` becomes 7. The player walks further in the same time, and one press of B makes two rainbows instead of one.

### Other checks

| Where | Buttons | What it does |
|---|---|---|
| $D861 | Start | Begins the game |
| $CDE8 | Start | Continue |
| $D200 | A, Start | Choice of island on the continue screen |
| $E60C, $E6F1 | Start | Pause |
| Banks 5, 6 $BADE, $BC20, $AE00 | Start | After the ending, back to the title |
| $C044 | A, B, Left, Right | Playing |

### Reset

$DE59 starts over. No warm-boot check.

### Select against the boss of world 8

Bank 5 $A102, as in the Japanese version: a new press of Select (`$F5` = $20) sets `$38`, the energy of the boss, to 1. It runs from $9FE3 while bit 2 of `$39` is set. The table of the bosses at $8052 is also the same. Read on 31 December 2026, not run.
