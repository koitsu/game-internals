# Gegege no Kitarou - Youkai Dai Makyou (J)

Gegege no Kitarou - Youkai Daimakyou (Japan).nes

- MD5: 8b69945f04b7d8971183078e8885093c
- SHA1: c26a3c8bf3756ada0c79dc38fba39e1c6ee45bb0
- SHA256: 08a61df8a6e81e51605d3359029e09e37662d39b9a82921199ccf89d78b19778

## Secrets

### Endless lives

You still get hurt and die, but you never lose a life, so there is no game over.

1. Wait for the title screen.
2. Hold the first set of buttons from the table and press **Reset** while you hold them.
3. Wait for the title screen again, and do the same with the next set, six times in all:

| Reset | Hold |
|---|---|
| 1 | **B + Left** |
| 2 | **B + Right** |
| 3 | **B + Up + Down + Left** |
| 4 | **B + Down** |
| 5 | **B + Right** |
| 6 | **B + Up + Right** |

- The third set needs Up and Down together. A normal controller does not allow that; you need a special or a worn-out one.
- Nothing on the title screen tells you that it worked.
- After one mistake you must switch the console off and start again.
- One more Reset switches the trick off.

The buttons stand for the letters of the name BANDAI.

Confirmed: tried in the emulator.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $8537, RESET $800A, IRQ $8549.

Status: **from code; run in MesenCE, with a comparison without the trick.**

Read again for this ROM: its program code is byte for byte the same as in the dump used before, so everything here applies. Only the graphics differ.

Pad routine: the controllers are read at bank 1 $EC46. `$EB`/`$EC` hold the buttons, `$ED`/`$EE` the ones before.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

This is the Japanese version of Ninja Kid.

### Secret: endless lives (spell BANDAI with the Reset button)

**What it does: you can die as often as you like and never lose a life, so there is no game over.** You still get hurt and die as usual;
you just start again with the same number of lives.

How to do it:

**Hold a set of buttons, press Reset, and do this six times, each time with the next set:**

| Reset | Buttons | Value | Letter |
|---|---|---|---|
| 1 | B+Left | $42 | B |
| 2 | B+Right | $41 | A |
| 3 | B+Up+Down+Left | $4E | N |
| 4 | B+Down | $44 | D |
| 5 | B+Right | $41 | A |
| 6 | B+Up+Right | $49 | I |

The bytes of the buttons are the letters of the name **BANDAI** in the ROM (bank 0 $8004). `$F0D3`, called from the Reset code at
$802A, compares the last buttons read with the next letter.

- After the sixth one `$FB` becomes $FF. When the hero dies, bank 0 $8222 looks at it and then does not take 1 from the lives (`$B2`).
- The game over screen also looks at `$FB` and would end at once ($86D0), but with endless lives you do not get there.
- Nothing on the title screen tells you that it worked.
- One mistake locks the trick until you switch the console off.
- One more Reset after success switches it off again.

The third set needs Up and Down together. A normal pad does not allow that, so it needs a special pad, or one that is worn
out.

Buttons other than Start and Select are stored only on the title screen (`$1E` not 0), so hold them there before each Reset.

Seen in MesenCE: the hero stood still in the first stage until enemies killed him. Without the trick the lives went 2, 1, 0 and then GAME OVER. With it he
died and came back, and the number stayed at 2.
