# Dragon Fighter (J)

Dragon Fighter (Japan).nes

- MD5: d1a0eb0a935ba834d6dea962c101516f
- SHA1: 48fbf93deaa9487780626a84021f7dc729d6cb0f
- SHA256: bce6e4cf29db398dc6c4a9d29b0bb8d3f5fa678fa24bb584361379ef02a2636d

## Secrets

### Sound test

On the title screen hold **A + B** and press **Start**.

Confirmed: tried in the emulator.

### Choose the stage

1. Hold **A + B** on controller 1 from the moment you switch on, and keep holding for about 40 seconds until you hear a sound on the title screen.
2. Let go of the buttons.
3. Hold a button on controller 2 (see the list) and press **Start** on controller 1.

| Held on controller 2 | Stage |
|---|---|
| nothing or Right | 1 |
| Left | 2 |
| Down | 3 |
| Up | 4 |
| B | 5 |
| A | 6 |

Confirmed: tried in the emulator.

### Look at the game's figures (OBJ TEST MODE)

1. Do steps 1 and 2 above.
2. Press nothing for about 13 seconds, until the title gives way to the next picture of the opening.
3. There hold **B + Select** and press **Start**.

**A + Select** and **Start** opens the sound test instead.

Tried, but it did not work: a normal game starts. It seems that the finished game never comes to this place.

### A third code on the title

On the title screen press **A, A, A, A, B, B, B, B, A, B, A, B, A, B, A, B** on controller 1, then **Start**. The small text at the bottom of the title turns from blue to red when the code is right.

The game becomes harder:

- The shots of many enemies fly much faster (2.5 instead of 1.5 pixels per frame).
- Defeated enemies never leave an item.

Faster shots were seen in stages 1, 3, 4 and 5. In the parts of stages 2 and 6 that were played, no enemy fired this kind of shot.

Confirmed: tried in the emulator.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C103, RESET $C000, IRQ $C000.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: the controllers are read at bank 7 $C7A7. held `$06`/`$07`, new `$04`/`$05`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret 1: sound test

On the title screen **hold A+B and press Start** (bank 5 $8DC3). The **SOUND TEST MODE** opens (text at bank 5 $9579).

Seen in MesenCE (26 December 2026): A+B and Start on the title open SOUND TEST MODE. The other functions were not tried.

Seen in MesenCE (26 December 2026): the stage select works. **Correction: hold A+B on controller 1 from the moment you switch on**, not only when the title appears, and keep holding for about 40 seconds. The game notes the held buttons once at the start (`$79`, bank 7 $805B) and only then counts the 30 seconds ($8D90). Holding A+B from the title screen on did nothing. After that, Up on controller 2 with Start on controller 1 began a later stage with another background.

### Secret 2: stage select and test functions

1. When the title screen appears, **hold A+B on controller 1 and keep holding**. After about 30 seconds the game sets `$34` = $C0 and plays a sound ($8DF3; the exact time depends on the counter `$3E`/`$3F`).
   Let go of the buttons then (with A+B still held, Start would open the sound test).
2. **Hold a button on controller 2 and press Start** on controller 1 ($8DD1, table $8EDB):

| Held on controller 2 | Stage |
|---|---|
| nothing or Right | 1 |
| Left | 2 |
| Down | 3 |
| Up | 4 |
| B | 5 |
| A | 6 |

The test functions stay on:

- **Pause during the game**: another pause routine is used ($CE41), which reads controller 2 as well. It looks like a slow or single-step mode; I did not follow it. (Removed from the game, see below.)
- On the next opening screen **hold B+Select and press Start** for the **OBJ TEST MODE** (a viewer for the game's objects), or **hold A+Select and press Start** for the sound test ($8E75).

### Read again in the code (26 December 2026)

**The pause of the test mode does not exist any more:** nothing calls $CE41; every jump goes to $CE40, which is an `RTS`. So there is no slow or single-step mode in the finished game.

**OBJ TEST:** bank 5 $8E45 runs in the opening screen after the title and needs `$34` = $C0. The held buttons must be exactly $70 (B + Select + Start) for `$02` = $0A, or $B0 (A + Select + Start) for `$02` = $0B, the sound test. A button pressed during the wait starts the game or the opening again.

**New: a code of 16 presses.** Bank 5 $8E13 compares every new press on the title with the table $8E35, counter `$7A`: A A A A B B B B A B A B A B A B. When it is complete `$7B` = 1. Then $8D85 sets `$36` = $40 at the start, and in banks 1 to 3 ($80EB, $80E4, $80D9) every new object of one kind gets 2 more in `$0360,x`. What this does is written at the end.

To test: (1) after the sound (`$34` = $C0) wait for the next picture, B+Select+Start: `$02` = $0A. (2) The 16 presses on the title: `$7A` counts to 16, `$7B` = 1.

Seen in MesenCE (26 December 2026): the 16 presses on the title set `$7B` = 1 and the first stage began. No difference was seen in the first seconds.

Seen in MesenCE (26 December 2026): OBJ TEST: B + Select + Start with `$34` = $C0 was tried on the title, in the pictures that follow it and in the demo; a normal game or nothing came. The code at $8E45 to $8E63 did not run once in 20,000 frames without buttons. $8E75 runs, but when the title comes back `$34` is 0 again. So it looks as if this code can no longer be reached.

Seen in MesenCE (26 December 2026): what the third code does. (An earlier version of this text said that enemies shoot more often and move faster. That was a wrong reading of the two places below.)

- Title: $8D85 sets `$36` = $40 instead of $3F, and the text at the bottom becomes red.
- Banks 1 to 3 ($80EB, $80E4, $80D9): a new object of the kind $0A, an enemy's shot (made at $E794), gets 2 more in `$0360,x`. $DFED uses that as the line of the speed tables ($E046, $E056): line 4 instead of 2, so $28 instead of $18 in 1/16 pixel per frame. Measured: straight shots moved 50 pixels in 20 frames with the code and 30 without.
- Bank 7 $EDC6 runs when a defeated enemy has finished exploding. Normally it becomes an item by chance ($EDF4; `$04C8,x` holds the chance, 0 = never). With `$7B` this part is skipped, so there are no items. Instead a last shot at the player ($EDD5) is written there for odd frames (`$40`), but this place was reached only in even frames (all of 286 times in stage 2), so the shot never comes.

Counted in all six stages with the same buttons, code entered on the title or not: items left by enemies 0 with the code, 6 without (stages 2 and 5). $EDD5 did not run once. The number of shots ($EE71) shows no clear difference: stage 3 33 and 36 with, 67 and 50 without; stage 4 39 with, 22 without; stage 5 29 and 34 with, 30 and 15 without. Energy was kept full by hand.
