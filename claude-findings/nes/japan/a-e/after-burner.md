# After Burner (J)

After Burner (Japan).nes

- MD5: 01ea62e551b3709deceaae5d3c0623a4
- SHA1: 2ab2e4adc4c039be1189d20efcff1971778a412a
- SHA256: 39ebf799007a0aee2c73c664026c711dc7f78c17f108962b9aef834dd69e0f50

## Secrets

This game reads A and B of controller 1 the other way round. The codes below are already corrected for that.

### Continue

1. Wait until the opening is over and the title picture stands still.
2. Press **B** 7 times, **A** 7 times and **Up** 7 times. A sound tells you that it was right.
3. Press **Start**. You go on from the stage where you were. This works up to 3 times, also after Reset.

Press nothing else on the title before the code, and do not wait longer than about 15 seconds.

Confirmed: tried in the emulator.

### Sound test

1. Wait until the title picture stands still.
2. Hold **A** (and no other button) and press **Start**.
3. A screen with 18 choices opens. The direction buttons choose, **A** plays, **B** stops. **A** on the last line leaves.

Confirmed: tried in the emulator.

### The makers' list

1. Let the title and the demo run through 6 times without pressing anything.
2. When the title picture stands still again, press **A** 4 times, **B** once, **Up** 2 times, **Down** 6 times, then **Start**.
3. The list STAFF! comes with the names of the makers, then the demo.

Confirmed: tried in the emulator.

### Up and down swapped

Hold **B on controller 2** and press **Start** on the title. Keep B held until the stage begins. Up and down are swapped for flying.

Confirmed: tried in the emulator.

### Another set of stages

On the title hold **A + Left** on controller 2. Then press **A + B + Select + Start + Right** on controller 1, all five in the same moment. You get another list of stages and speeds, probably the hardest.

Confirmed: tried in the emulator.

## Technical details

Mapper 68, 8x16K PRG, 32x8K CHR. NMI $E4B7, RESET $DABB, IRQ $DABB.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: the controllers are read at bank 7 $C4B0. held `$F7` (pad 1) / `$F8` (pad 2), new `$F5` / `$F6`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The title screen remembers your last button presses (from `$0683`, bank 4 $84C2) and compares them when you press **Start** ($84FB).

### Secret 1: continue

On the title screen press **A 7 times, B 7 times, Up 7 times**, then **Start**. You go on from the stage where you were (`$9F`), up to **3 times** ($8501-$852F, table $85AE).
A sound plays when the code is right ($84E2). (The game itself is content with 6 times Up; the sound needs the 7th.)

The stage is kept when you press Reset, because RESET leaves the memory alone if `$0680`/`$0681` are $77 $33 ($85D1).

### Secret 2: sound test

On the title screen **hold B and press Start** (nothing else held, $8564). A screen with 18 choices opens ($963B):
the D-pad chooses, B plays, A stops, and B on the last line leaves.

(A and B are swapped in this section and in the others for controller 1, see "Read again in the code".) Tried in MesenCE: B held and Start pressed on the title started the game normally, twice. So something in the steps for the sound test is still wrong or missing.

### Secret 3: hidden screens

Let the title screen and the demo run through **6 times** (`$06B6`), then on the title press **B 4 times, A, Up 2 times, Down 6 times** and **Start** ($8530, table $85C4).
A sequence of screens is shown ($947D), then the demo. From code only I cannot say what is on them.

### Secret 4: buttons held when a game starts

| Held when the game begins ($DBB5) | What you get |
|---|---|
| **B on controller 2** | up and down are swapped for flying (`$98`, $C4F0-$C52D); a message is shown |
| **A+B+Select+Start+Right on controller 1, and A+Left on controller 2** | stage set 3 instead of the normal one (`$D5` = 3). It has its own list of stages and speeds (bank 0 $8F16), so probably the hardest |

### Read again in the code (26 December 2026)

**The main mistake was the button order.** The pad routine for controller 1 ends with $C4FC (always run): `lda $F5; and #$3F; ... rol; and #$80; bcc; ora #$40`. It swaps bit 7 and bit 6. So in `$F5` and `$F7` **A = $40 and B = $80**; the other bits are as usual. `$F6`/`$F8` (controller 2) are not changed: A = $80, B = $40. ($C512 does the same for Up and Down when `$98` is set.)

With this the tables read:

- $85AF: `80` x7, `40` x7, `08` x7 = B 7 times, A 7 times, Up 7 times.
- $8564: `lda $F7; cmp #$50` = **A + Start**, not B + Start. This is why the test with B + Start only started the game.
- $85C4: `40` x4, `80`, `08 08`, `04` x6 = A 4 times, B, Up twice, Down 6 times.
- Controller 1 $F1 and controller 2 $82 at $DBDC are not affected (both A and B are held; controller 2 is read directly).

When Start counts: $84FB looks at the codes only while `$E4` = $41 (the finished title picture, set at $812F) and `$1C` is not $66. $8123 first draws the title and then waits 4 times 255 frames; after that `$1C` = $66 and the colours start to change ($8173). So the window is about 1000 frames (17 seconds). Start during the opening (`$E4` = $43, $37 to $40) or after the window only jumps to the title picture again ($856D), and the window begins anew. Presses are written down ($84C2) only in the same window, from place 0 of the list, which is filled in a ring of 21. So the code must be the first 21 presses.

In the sound test $96F9 (`$F5` and $80 = **B**) stops and $971C (`$F5` and $40 = **A**) plays, or leaves on line $11; so this is the other way round than written in the old part.

To test the sound test: press Start once in the opening, wait 2 seconds, hold A, press Start: `$F7` = $50 at $8564, the program goes to $963B, `$E4` = $42.

To test the continue: B 7, A 7, Up 7 on the title: sound $1B ($84F5); Start: bit 7 of `$ED` = 1 and `$ED` & 7 goes up by 1.

To test the hidden screens: `$06B6` = 6, code, Start: the program reaches $947D, `$E4` = $70.

To test the last two: $DBB5 is reached after the title; hold until the stage begins: `$98` = $FF, or `$D5` = 3.

Seen in MesenCE (26 December 2026): 600 frames after power-on (`$E4` = $41) A held + Start: `$E4` = $42 and the list with 18 lines.

Seen in MesenCE (26 December 2026): the 21 presses and Start changed `$ED` from 0 to 1. The stage after a real game over was not looked at.

Seen in MesenCE (26 December 2026): (1) `$06B6` was set to 6 by hand, then the code and Start: `$E4` = $70 and two pages STAFF! came, with PROGRAM, MUSIC and so on. (2) B held on controller 2 from before Start: `$98` = $FF. With Up held the plane stayed high; without the code Up made it dive. (3) $DBDC runs 4 frames after Start. All buttons pressed in the same frame: `$D5` = 3, and the first stage began. With Start 5 frames earlier `$D5` stayed 0. How the other stages differ was not looked at.

Seen in MesenCE (26 December 2026): the kept stage `$9F` was set to 5 by hand on the title. With the code and Start the game began in that stage (a runway between trees, `$9F` = 5, later 6; `$ED` = 1). With Start alone it began in the first stage (`$9F` = 0, then 1). A game over in a later stage was not played, and the limit of 3 times was not tried.
