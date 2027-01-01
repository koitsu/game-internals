# CrossFire (J)

CrossFire (Japan).nes

- MD5: 4ec167833dc01d8c90da8b6998aa3074
- SHA1: b079cb110e6095a46d97781f946be8b15195d006
- SHA256: 1eeefd822029964987846162d8578dfacadec178c4d247e95af5a8798418648e

## Secrets

### Choose the round

1. On the title screen wait for PUSH START BUTTON.
2. On controller 1 press **Select, Select, A, B, B, Select, B, Select, A** and then **Start**.
3. A black screen shows the number 1. **A** raises it (up to 5), **B** lowers it, **Start** begins there.

**Select** instead of Start begins there with the help described below, so you do not die (this comes from reading the code only).

Confirmed: tried in the emulator.

### You do not die when your energy is gone

1. On the title screen wait for PUSH START BUTTON.
2. Press **B, B, B, A, B, Select, Select, B, A, A, Select** and then **Start**.
3. The game starts as usual. When your energy has gone down to nothing, you just go on.

Confirmed: tried in the emulator.

### Both together

On the title screen press **Select, B, Select, B, A, B, B, A, B, B, Select, Select** and then **Start**. You can choose the round and do not die either.

Confirmed: tried in the emulator. The choice of the round was seen; the energy was only tested with the code above.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $C191, RESET $C010, IRQ $C241.

Status: **read in the code and tried in MesenCE.** Every use of the button variables that the tools find, Reset and the names or passwords were read in the code; the rest of the game (enemies, levels) was not read line by line.

Pad routine: the controllers are read at bank 7 $C35B. Buttons in `$31`, `$3A`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Three button codes ending with Start

On one screen (bank 3 $8D29) every new press is written down in `$0623` and counted in `$0622`, up to 16. When you press Start, $8DEA compares the list with three codes at $8E42 (first byte = number of presses):

| Code | Effect |
|---|---|
| Select, Select, A, B, B, Select, B, Select, A, Start | bit 5 of `$38` |
| B, B, B, A, B, Select, Select, B, A, A, Select, Start | bit 0 of `$38` |
| Select, B, Select, B, A, B, B, A, B, B, Select, Select, Start | both |

- Bit 5: bank 0 $8071 sets the stage counter `$05C4` to 1 instead of the usual start.
- Bit 0 stays set in play (bank 0 $80AE keeps it): $8775 and $939A then skip a piece of code each. What you notice of it is not known; it may be help for the player.
- The screen has a timer (`$74` / `$75`). Which screen it is was not worked out.

Seen in MesenCE (26 December 2026): the codes are entered on the **title screen** as soon as PUSH START BUTTON is there. The first code (`$38` = $20) shows a black screen with the number 1 before the game: a choice of the round. Up did not change the number; how to change it was not found. The second code (`$38` = 1) shows nothing special at the start. The third sets both.

Seen in MesenCE (26 December 2026): **A** raises the round number on the black screen (2 was shown), Start begins.

### Read again in the code (26 December 2026)

**Choice of the round:** bank 1 $81FF-$824E: A adds 1 to `$05C4` (at most 5), B takes 1 away (at least 0), Start leaves. **Select** ($820D-$8217) also starts the game, but sets bit 0 of `$38` first. So on the black screen Select instead of Start gives the second help too.

**Bit 0 of `$38`:** tested at bank 0 $8775, $89C5-$89E4 and $9395, each time together with `$05C2`. `$05C2` is a stock from 0 to 8, 4 at the start, shown on the screen by bank 7 $FCEA, used up at bank 7 $FAF1 and bank 0 $A00B, and filled at bank 6 $9335. Without the bit the action is refused at `$05C2` = 0; with the bit it is still done. Which move it is was not proved from code (a strong attack or a special move).

To test: second code: `$38` = 1. Play until `$05C2` = 0 (or set it to 0) and try the attacks; compare with a game without the code.

Seen in MesenCE (26 December 2026): `$05C2` is the energy, not a stock for a special attack. First stage, `$05C2` held at 0 by hand: without the code the hero fell dead again and again and lost his lives; with the second code (`$38` = $09, bit 0 set) he stood, jumped, ducked and shot as usual. The code is taken only on the title itself, not in the demo. What a fall into a hole does was not tried.

### Left over: an editor for the colours

Bank 2 $A1F2 is a tool of the makers. It shows the 16 numbers at `$0602` as a square of 4 x 4. The D-pad moves the mark (`$05CC`), A changes the second digit of the number ($A27A), B the first (0 to 3, $A296). Each change is copied to `$0612` and used at once. Only bank 7 $F40B jumps there, and nothing was found that calls $F40B. So no button opens it. From the code only.
