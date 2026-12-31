# Pachio-kun 4 (J)

Pachio-kun 4 (Japan).nes

- MD5: bdfdfcd3303b12e2db890adaf3a2ec64
- SHA1: c1c5337b8b99b22dcd50e6619f51c7dcac84dfb7
- SHA256: b0348c8b86b94e09dbc50f8360543c1ddaafca0d62f94e609f1bad7095b22c0e

## Secrets

### Switch on the makers' mode

1. Hold **A on both controllers** and switch the game on. Keep A held for about two seconds. Press nothing else.
2. On the next screen hold **B + Start on controller 1** and **B on controller 2**, until you leave the screen. A sound plays.

Confirmed: tried in the emulator.

### The other customers stand still (makers' mode)

1. With the makers' mode on, start a game. After the first scene hold **Select** or **Start** (or both) until you can walk or choose something.

In the shops nobody walks around, takes your machine or gets in your way.

Confirmed: tried in the emulator. We set the switch by hand; the buttons come from reading the game's code.

### Win a machine at once (makers' mode)

1. Go to a machine in a shop and press **A**. The game asks あそびますか? (do you want to play?).
2. Hold **Select + Start** and press **A** for はい (yes). Keep them held for about a second.

The machine counts as beaten.

Confirmed: tried in the emulator.

### Machine test (makers' mode)

1. Go to a machine and press **A**. At the question press **A** for はい (yes), let go of A, and at once hold exactly **Select + Down + Left** for about two seconds.
2. A black page with the name of a machine comes. Choose one of 24 machines with **Up** and **Down**.
3. **B** switches ろっく (lock) on or off: by the code the balls are then shot by themselves. **A** or **Start** plays the machine.

Confirmed: tried in the emulator.

## Technical details

Mapper 4, 32x16K PRG, no CHR ROM. NMI $C000, RESET $FFD0, IRQ $0000.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: the controllers are read at bank 31 $C0F1. `$29` new, `$2A` held, `$2C` controller 2 held.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: the makers' mode

1. **Switch on while holding exactly A on both controllers** (bank 31 $D074).
2. **On the next screen hold exactly B+Start on controller 1 and B on controller 2** ($D0AC and before).

A sound plays and `$FC` is set. Then:

| Where | Buttons | What it does |
|---|---|---|
| $CD07 | Select+Start at the start of the town part | Sets `$07CB` = $30. Not a password check: the only place that reads it is $E147, which then leaves out a routine ($E150). Its effect is not known |
| $EE77 | Select+Start | The machine counts as beaten at once (`$CE` = 4), and your count `$C8` goes up by 1 ($EECC) |
| $E07B | Up+Down+Select | Takes almost all machines out of use, as in Pachio-kun 2 (not possible on a normal pad) |
| $EB29 | B+Up+Down | Puts another customer at the machine you have chosen, as in Pachio-kun 2 (not possible on a normal pad) |

Seen in MesenCE: `$FC` becomes 1. The next screen asks which kind of controller you use, and step 2 counts at the moment you leave
it. Keep A held for about two seconds in step 1. I did not try the functions in the table.

#### The machine test

**In the makers' mode, hold Select+Down+Left while a machine starts** (bank 24 $879B, called from $D20A). This sets `$FD` and opens a
test screen ($87AB) where you can play any of 24 pachinko machines:

| Button | What it does |
|---|---|
| Up / Down | choose the machine (`$CD`, 0 to 23, names at bank 24 $89CC) |
| B | switches ロック (lock) on or off (`$F4`) |
| A or Start | plays the machine |

- **With the lock on, the machine plays by itself**: the balls are shot without holding A ($D43D), and the strength of the shot no longer drops ($D4F8).
  If the lock was on when you started, Start switches it off and on during play ($D42E).
- Left and Right would change a number from 0 to 49 (`$069E`), which picks one of 50 sets of 12 chance values for the machine ($DC43). They only
  work if `$FF` is not 0, and nothing in the game sets it.

This is from code only. `$FD` also opens a second screen for some machines ($8539-$85D6), which I did not work out completely.

### Other checks

| Where | What it does |
|---|---|
| Bank 24 $89C1 | B+Select+Start sets `$069F`, which makes a display move. It does not need the makers' mode |

### Read again: exact conditions

- $EE77 reads the held buttons when the machine starts: $30 gives `$CE` = 4 and `$C8` + 1.
- Bank 24 $8790 (called from $D20A) needs `$FC` other than 0, `$FF` = 0, a machine number `$CD` other than $18, and held `$2A` exactly $26. Then `$FD` = 1.

An earlier try reached no machine: the game starts on a town map. To get past the name screen: enter one letter, then choose the last line (end).

To test: makers' mode (`$FC` = 1), at a machine Select + Start held: `$CE` = 4; Select + Down + Left held: `$FD` = 1.

Seen in MesenCE (26 December 2026): first shop, machine 067. Select + Start + A at the question: at $EE77 `$2A` = $B0, then `$CE` = 4, `$C8` from 0 to 1, and the shop man says おめでとうございます うちどめです.

Seen in MesenCE (26 December 2026): A at the question, then Select + Down + Left: `$FD` = 1 and the page with the name ちゅーりっぷ. Down chose とりぷるあたっく, B showed ろっく (`$F4` = 1), A started the machine. Shooting by itself was not watched.

### The switch `$07CB`

$CD0E keeps Select and Start of the held buttons, so one of them is enough. $E141 runs once per frame in a shop; with `$FC` and `$07CB` not 0 it leaves out $E184 (sends a customer off) and $E268 (moves them). The customers are 8 bytes each from `$0400`.

Seen in MesenCE (26 December 2026): first shop, `$07CB` set by hand. With $30 all customers were at the same places after 600 frames; with 0 they walked about.
