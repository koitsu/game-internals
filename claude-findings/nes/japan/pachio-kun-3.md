# Pachio-kun 3 (J)

Pachio-kun 3 (Japan).nes

- MD5: 31bcf61e6c1fe3d75416aead0045ff11
- SHA1: db05d391e9065ccd9efc0629864b2a762911d582
- SHA256: f1353ebf5742c69e81ebbe2c0555ce155b9bf83bebd95a341031a21c5622a304

Pachio-kun 3 (Japan) (Rev 1).nes

- MD5: e4f96912e6ed12f0d15ad4c7ade21384
- SHA1: 82508cbaafd85abcbe08cb39f47e54687f509013
- SHA256: 38bbd0ee53d1cccbeb3a6c50c96c16f714891cf88d455f62abe4133da1db303f

## Secrets

### Switch on the makers' mode

1. Hold **A on both controllers** and switch the game on. Keep A held for about two seconds. Press nothing else.
2. On the next screen hold **B + Start on controller 1** and **B on controller 2**. A sound plays.

Confirmed: tried in the emulator.

### Jump to the end of the game (makers' mode)

1. With the makers' mode on, make a new record or choose an old one. The king speaks to you.
2. When he has said では くぎをよくみて ぱちんこに とりくむんじゃ! ("now look well at the nails and get to work") and the small arrow blinks, hold **Select + Start** and press **A**. Keep the three buttons down until the map or the king comes back.
3. Speak to the king again. He says that all the work is done and gives you the last task: the sliding picture puzzle PACHINKO LAND.

Confirmed: tried in the emulator.

### Win a machine at once (makers' mode)

1. Go to a machine in a shop and press **A**. The game asks あそびますか? (do you want to play?).
2. Hold **Select + Start** and press **A** for はい (yes). Keep them held for about a second.

The machine counts as beaten.

Confirmed: tried in the emulator.

### Machine test (makers' mode)

1. Go to a machine and press **A**. At the question hold only **Select** and press **A** for はい (yes).
2. A black page with the name of a machine comes. Choose one of 20 machines with **Up** and **Down**.
3. **B** switches ろっく (lock) on or off. **A** or **Start** plays the machine.
4. With the lock on, hold **Right** in play to give the shot some strength. The balls are then shot by themselves. **Start** switches the lock off and on.

Confirmed: tried in the emulator.

## Technical details

Mapper 4, 16x16K PRG, 16x8K CHR. NMI $C000, RESET $CD30, IRQ $CF5C.

Status: **from code; switching on the makers' mode was run in MesenCE, its functions were not.**

Pad routine: the controllers are read at bank 15 $C0EC. `$29` new, `$2A` held, `$2C` controller 2 held.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: the makers' mode

1. **Switch on while holding exactly A on both controllers** (bank 15 $D057).
2. **On the next screen hold exactly B+Start on controller 1 and B on controller 2** ($D07E).

A sound plays and `$F4` is set. Then:

| Where | Buttons | What it does |
|---|---|---|
| $CD6A | Select+Start at the start of the map part | The king takes all 15 shops as finished ($D136, was read wrongly as a password check) |
| $F0E4 | Select+Start | The machine counts as beaten at once: `$C1` = 4, the game's own result for a finished machine, and your count `$BC` goes up by 1 ($F134) |
| $F0E4 | Select | Opens a machine test (bank $1A $8000), see below |
| $EC80 | B+Up+Down | Puts another customer at the machine you have chosen, as in Pachio-kun 2 (not possible on a normal pad) |

The Up+Down+Select check of Pachio-kun 2 and 4 is not in this game.

**The machine test** lets you play any of 20 pachinko machines, from ダイス (Dice) to ボクジョウ (Ranch):

| Button | What it does |
|---|---|
| Up / Down | choose the machine (`$C0`, names at bank $1A $81DC) |
| Left / Right | a number from 0 to 54 (`$BD`). It goes back to its old value when you leave, so it seems to change nothing |
| B | switches ロック (lock) on or off (`$E1`), see below |
| A or Start | plays the machine |

**With the lock on, the machine plays by itself**: a ball is shot every 16 frames without holding A (bank 15 $D72B), and the strength of
the shot (`$063E`, 0 to 99, Right and Left) stays where you put it. Normally it slowly drops ($D7B9). If the lock was on when you started
the machine, Start switches it off and on during play ($D716). All of this is from code only.

The game also switches the lock on by itself in one event during play ($EEBB, with a message) and off again at $EEA5. I did not work out what that event is.

Seen in MesenCE: `$F4` becomes 1. I did not try the functions in the table.

### Version: PRG1

Same result: the 96 uses of the button variables are the same. One routine moved from $F919 to $EB74, and other addresses in bank 15 can differ too.

### Read again: when the buttons are looked at

- Password: $CD6C reads the held buttons right after the start menu; with `$F4` set, Select + Start ($30) goes to `$07CC`.
- Machine: $F0CF waits for the end of the tune, then $F0E0 reads `$2A` once: $30 gives `$C1` = 4 and `$BC` + 1, exactly $20 opens the test.
- Lock: $D722 shoots a ball every 16 frames only if the strength `$063E` is not 0 and `$C1` = 0.

To test: makers' mode (`$F4` = 1), sit down at a machine with Select + Start held through the tune: `$C1` = 4. With Select only: the test opens; B: `$E1` changes; in play `$063E` above 0: balls by themselves.

Seen in MesenCE (26 December 2026): $CD6A reads the held buttons once, just after the first talk with the king, not in the start menu. Select + Start held there: `$07CC` = $30. $D138 then does not count the 15 shops, and the king opens the picture puzzle. Without the buttons he says that 15 shops are left.

Seen in MesenCE (26 December 2026): $F0E0 runs 12 frames after A at the question, before the machine is drawn; A may be held too. Select + Start: `$C1` = 4, `$BC` from 0 to 1, and the shop man says おめでとうございます うちどめです.

Seen in MesenCE (26 December 2026): Select + A at the question: the test page opened with the name おいなりさん; Down chose another machine, B showed ろっく (`$E1` = 1), A started the machine and balls were shot without A (`$063E` = $11).
