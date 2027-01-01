# Attack of the Killer Tomatoes (U)

Attack of the Killer Tomatoes (USA).nes

- MD5: f97b6e5a2137143e2ca0f006d58cd690
- SHA1: aee9881c78580ad6bda54afac39f4bea0edbee99
- SHA256: e13df3405c6cdadc5748ca19781f03344547934a7d2643844b9b482e0894cc50

## Secrets

### A private message: ROB LOVES SANDY

1. Lose all your lives while you still have a continue left (you begin with two).
2. When the screen goes black, hold **A + B + Down + Left** on controller 1 and keep holding.
3. Instead of TRY AGAIN you read **ROB LOVES SANDY**.

Confirmed: tried in the emulator.

### Slow motion and single steps

1. In a stage press **Start**. The game stops.
2. Press **Select**. The game moves on by one picture only and stops again. Every press is one step.
3. Hold **Select**: after about a second the steps come by themselves, about five in a second.

The other buttons work during a step, so you can walk in slow motion.

Confirmed: tried in the emulator.

### Test functions that are switched off

The program still has the makers' buttons for "cannot be hurt" (**A + B + Start**), "the counter does not run" (**A + Start**) and "end the stage" (**B + Start + Up**). All three are switched off in the cartridge and do nothing.

Tried, but it did not work: they are blocked in the finished game.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $CF63, RESET $FFF1, IRQ $CFC4.

Status: **read in the code and tried in MesenCE.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line.

Pad routine: the controllers are read at bank 7 $D2B8. Buttons in `$0461`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Test functions in the pause

All of these are for the pause or a text screen (held and new buttons in `$0461`):

- **A + B + Start** (bank 7 $EE74): switches bits 6 and 7 of `$04CF` on or off. With bit 6 on, $F1E9 no longer takes anything from `$0722`, which is your energy: **you cannot be hurt**. With bit 7 on, the counter `$0718` at $F500 never runs down.
- **A + Start**: switches only bit 7.
- **B + Start + Up** (bank 7 $D6D6): sets bit 0 of `$26`, which ends the stage. (Switched off, see below.)
- **A + B + Down + Left** on the text screen (bank 2 $B34D): shows another text ($B586).

One more condition was not worked out: the code at $EE5D looks at `$04D0` and a byte at $CF62 first, so a part of it may be switched off in the finished game.

**Correction: A + B + Start and A + Start cannot work in this cartridge.** Right before them the code at $EE68 tests the fixed ROM byte $CF62. It is $80, so the game always jumps over both checks (`bit CF62; bmi EE92`). The makers switched them off. Tried in MesenCE (26 December 2026): `$04CF` stays 0, in play and in the pause. B + Start + Up was tried once in the pause and did nothing (`$26` stayed 0).

### Read again in the code (26 December 2026)

**A + B + Down + Left**: bank 2 $B325 chooses a text and puts its address into `$EA`/`$EB`. `$0716` = 0 (opening): $B519, the names of the makers. `$0716` not 0 and `$EA` = 0: $B5B9, DESIGNED BY ROB & FRANK HARRIS LAM. `$EA` not 0: normally $B55B, **TRY AGAIN**; with `$0461` = $C6 (held, exactly these four): $B586, **ROB LOVES SANDY**. `$EA` is made 1 at bank 0 $8AFA, when the lives `$0718` are 0 and a continue is left (`$0717`, 2 at the start, $837E). $8AFA also sets the lives back to 3. The buttons are read once, when the text starts ($A9EF).

**B + Start + Up is switched off too.** $D6BD: when `$30` is 5 or more, $D6CD tests the same fixed byte $CF62 = $80 and `bmi` always leaves before the buttons are compared. When `$30` is below 5, Start alone does the same thing (it ends the scene): the demo and the opening.

To test: `$0718` = 0 and `$0717` = 1 or 2 when you lose a life; hold the four buttons; `$EA` = $86 and `$EB` = $B5 when the text starts.

Seen in MesenCE (26 December 2026): `$0718` = 0 and `$0717` = 2 were set by hand. The four buttons were held from the moment of $8AFA (last life lost): `$EB` = $B5 and the words ROB LOVES SANDY came in place of TRY AGAIN.

### Single steps in the pause

`$05A7` = $C0 is the pause. Bank 7 $F3EF (and the same code at bank 0 $8812), called by every stage loop: in the pause a new Select (`$04CA`) makes `$05A7` = $40, the stage runs once, and $F610 makes it $C0 again. With Select held, `$07F0` and `$07F1` count until the same is done.

Seen in MesenCE (31 December 2026): running to the right, then Start, Right still held. Without Select the place of the player `$50` stayed $87 for 80 frames. After four presses of Select it was $8B, $8A, $89, $88, and the picture had moved. With Select held for about 110 frames the step at $F423 was made 5 times.
