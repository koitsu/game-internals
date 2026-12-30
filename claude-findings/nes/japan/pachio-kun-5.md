# Pachio-kun 5 - Jr no Chousen (J)

Pachio-kun 5 (Japan).nes

- MD5: 2ea08086a562b70d16156954cd92ce7f
- SHA1: c298f5d3846d47394e274fe66dde497c847b17f5
- SHA256: 165117767371a68bdea81cd5070783795c40655002d3627a0daf3613a093d8dd

## Secrets

### Switch on the makers' mode

1. Hold **A on both controllers** and switch the game on. Keep A held for about two seconds. Press nothing else.
2. On the next screen hold **B + Start on controller 1** and **B on controller 2**, until you leave the screen. A sound plays.

Confirmed: tried in the emulator.

### Win a machine at once (makers' mode)

1. Sit down at a machine in a shop and press **A**. The game asks あそびますか? (do you want to play?).
2. Hold **A + Select + Start** together, and keep them held until the picture changes (about 4 seconds).

The machine counts as beaten.

In the small rooms behind some doors of the shops the machines are won without any buttons. This second part comes only from reading the game's code.

Confirmed: tried in the emulator.

### Machine test (makers' mode)

1. Sit down at a machine and press **A**. At the question press **A** for はい (yes), let go of A, and at once hold exactly **Select + Down + Left** for about two seconds.
2. A black page with the name of a machine comes. Choose one of 17 machines with **Up** and **Down**. **Left** and **Right** change a number that belongs to the machine.
3. **B** switches ろっく (lock) on or off: by the code the balls are then shot by themselves. **A** or **Start** plays the machine.

Confirmed: tried in the emulator.

### The other customers stand still (makers' mode)

1. With the makers' mode on, start a game. After the first scene hold **Select** or **Start** (or both) until you can walk or choose something.

In the shops nobody walks around. **Be careful:** by the code the small rooms behind the doors then hang, because your opponent never comes. Do not use it if you want to finish the game.

Confirmed: tried in the emulator. We set the switch by hand; the buttons and the warning come from reading the game's code.

## Technical details

Mapper 4, 16x16K PRG, 16x8K CHR. NMI $C000, RESET $FFD0, IRQ $CD51.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: the controllers are read at bank 15 $C126. `$29` new, `$2A` held, `$2C` controller 2 held.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: the makers' mode

1. **Switch on while holding exactly A on both controllers** (bank 15 $D05D).
2. **On the next screen hold exactly B+Start on controller 1 and B on controller 2** ($D09A and before).

A sound plays and `$FB` is set. Then:

| Where | Buttons | What it does |
|---|---|---|
| $CDE2 | Select+Start at the start of the bedroom scene | Sets `$07A6` = $30. Not a password check: the only place that reads it is $E282, which then leaves out a routine. Its effect is not known |
| $F3B0 | none | Each machine counts as beaten as soon as you start it (`$CB` = 4), and `$07AC` goes up by 1 ($F439). A test for A+Select+Start follows at $F3B4, but it is never reached with the mode on, and does nothing with it off |
| $E15E | Up+Down+Select | Takes almost all machines out of use, as in Pachio-kun 2 (not possible on a normal pad) |
| $EEAE | B+Up+Down | Puts another customer at the machine you have chosen, as in Pachio-kun 2 (not possible on a normal pad) |

Seen in MesenCE: `$FB` becomes 1. The next screen asks which kind of controller you use, and step 2 counts at the moment you leave
it. Keep A held for about two seconds in step 1. I did not try the functions in the table.

### Leftover: the machine test

Bank 9 $8AE4 still has a test screen where you can play any of 17 pachinko machines, but **as far as I can see it can never be opened**. It needs the makers'
mode and Select+Down+Left while a machine starts ($8AF0, sets `$FC`). With the makers' mode on, $F3B0 counts every machine as beaten and jumps past
the call at $F3CE that would open it. The only other call is at $D0C6, in a routine that nothing calls.

| Button | What it would do |
|---|---|
| Up / Down | choose the machine (`$CA`, 0 to 16, names at bank 9 $8CC7) |
| Left / Right | a number from 0 to 49 (`$069E`), one of 50 sets of 12 chance values for the machine ($8547, used at $DC70) |
| B | switches ロック (lock) on or off (`$F3`): the balls are shot by themselves and the strength of the shot no longer drops ($D42A-$D45C, $D4F5) |
| A or Start | plays the machine |

This is from code only.

### Read again

$F3AE looks only at `$FB`: `$CB` = 4 at once, two marks in `$C3` are set ($30), `$07AC` + 1.

An earlier try reached no machine: the game starts in a bedroom. To get past the name screen: enter one letter, then choose the last line (end).

To test: makers' mode (`$FB` = 1), start a machine: `$CB` = 4, `$07AC` one higher.

Seen in MesenCE (26 December 2026): from the bedroom まちにでる (go out) leads to the map, and the shop ちんじゃら てん was entered. In front of the machines A did nothing, so no machine was started and `$F3AC` was not reached.

### Corrections

- **Winning a machine:** $F38B sends only the maps $15 to $1A (`$CC`, small rooms with a scene) to $F3B0. All other machines go to $F3B4: `$FB` not 0 and held `$2A` exactly $B0 (A + Select + Start) wins.
- **The machine test is no leftover:** without these buttons $F3CE runs $D182, which calls bank 9 $8AE4. Held exactly $26 opens the test.
- **`$07A6`:** Select or Start alone is enough. With it $E27C leaves out $E2CD and $E49B (customers) and also $E3A4, which plays the scenes in the small rooms.
- A does something only when you stand on the seat in front of a machine ($F324).

Seen in MesenCE (26 December 2026): first shop, machine 020. A + Select + Start held: $F3BE ran, `$CB` = 4, `$07AC` = 1, and the page of the shop showed one beaten machine. With A alone the machine started. A, then Select + Down + Left: `$FC` = 1 and the page ぱちんこ じょーず 006; Down chose another one, B showed ろっく. `$07A6` = $30 by hand: all customers stayed where they were for 600 frames; with 0 they walked.
