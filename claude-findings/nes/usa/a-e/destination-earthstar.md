# Destination Earthstar (U)

Destination Earthstar (USA).nes

- MD5: 9a6becb044f9533ef4d42340be199881
- SHA1: e9e6e5c5958d94a1ae3b28d6db36263cfb0d6b6f
- SHA256: 1ed802b58ee5c84b0d113ae5813ada654c318d00cf42e5173dbba2908650fc39

## Secrets

All of this is done on **controller 2**.

### Switch the test buttons on

1. During the game hold **Select + Down** on controller 2.
2. With these held, press and let go of **B** three times.
3. Let go of Select and Down. You hear a sound: controller 2 now works.

If you pressed B more or less than three times, nothing happens and you can start again.

Confirmed: tried in the emulator.

### Finish the stage at once

Switch the test buttons on, then press **A + Start + Right** on controller 2. The game goes on as if you had beaten the stage.

Confirmed: tried in the emulator.

### Repair the ship

Switch the test buttons on, then press **B + Select + Left** on controller 2. All damage is gone.

Confirmed: tried in the emulator.

### Nine ships

1. Switch the test buttons on.
2. In the caves, where you see your ship from the side, press **B + Select + Left** on controller 2. You now have 9 ships. You can do it again at any time.

Confirmed: tried in the emulator (3 ships became 9). Without these buttons the number stayed.

### From cave to cave without the fight in space

1. Switch the test buttons on.
2. In the caves press **A + Up + Right** on controller 2. You hear a sound.
3. Go on to the end of the cave. The next cave begins at once, and the flight through space between them is left out.

Confirmed: tried in the emulator, but the end of the cave was brought near by hand. Without the buttons the flight in space came as usual.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $C2A0, RESET $8000, IRQ $D36F.

Status: **read in the code; tests in MesenCE are noted below.** All places that look at the buttons were read.

Pad routine: the controllers are read at bank 1 $D862. `$47` = held buttons of controller 1, `$48` = of controller 2.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Two cheats

- Press **A + Start + Right** (`$48` = $91) in the game: bank 0 $826E sets bit 0 of `$18` and fills `$3B`, `$3C` and `$3F` with high values: energy, shield or weapons. (Not so, see below.) Letting go of the buttons is needed before it works again (`$37`).
- **B + Select + Left** ($62): bank 1 $D06A sets `$D4` to 0, which looks like your damage: it is repaired.

### Other places with more than one button

- bank 1 $DD00: `lda 47; and #C4; cmp #C4; beq DD19; ldy #FF; sty 0652; ldy #FF; sty 0651` (A + B + Down)
- bank 0 $826E: `lda 48; cmp #91; bne 828A; lda #FF; sta 37; lda 18; ora #01; sta 18` (A + Start + Right)
- bank 1 $D069: `lda 48; cmp #62; bne D073; lda #00; sta D4; lda 0691; ora 03CA; ora 0692` (B + Select + Left)
- bank 1 $D4D5: `lda 48; and #24; cmp #24; bne D4F8; lda 48; and #40; bne D4F1; lda 38` (Select + Down)
- bank 1 $EECC: `lda 48; cmp #91; bne EEDF; lda #FF; sta 37; lda 18; ora #40; sta 18` (A + Start + Right)
- bank 1 $F1F2: `lda 48; cmp #89; bne F1FF; sec; ror 03A6; jmp F209; lda 48; cmp #62` (A + Up + Right)
- bank 1 $F1FF: `lda 48; cmp #62; bne F20D; lda #09; sta 65; sec; jsr B7C9; rts` (B + Select + Left)

### Read again in the code (26 December 2026)

**`$48` is controller 2** and `$47` controller 1 (bank 1 $D862-$D8CE). While `$39` = 0, only B, Select and Down of controller 2 are let through (`and #$64` at $D8CC), so none of the three-button combinations can work before controller 2 is unlocked.

**The lock:** bank 1 $D4D5, called from $D481. While `$48` has Select + Down: B held sets `$3A` = 1; when B is let go `$3A` is added to `$38`. When Select + Down are no longer both held: with `$38` = 3, `$39` becomes 3 and a sound is played ($B7C9); with any other number `$38` and `$39` go back to 0. `$39` = 3 stays.

**A + Start + Right** ($91): `$18` bit 0 (bit 6 at $EECC), `$3B`/`$3C` = $FFCD, `$3F` = $80. These are not energy or weapons: it is the same request as after a beaten boss (bank 0 $9E79; $FFCD is a jump), so the stage ends.

**B + Select + Left** ($62): `$D4` counts the damage up to 6. In the other kind of scene $F1FF sets `$65` = 9 instead. **A + Up + Right** ($89) sets bit 7 of `$03A6`; what that does was not followed.

To test: in the game, controller 2: Select + Down held, B three times, let go: `$39` = 3. Take a hit, B + Select + Left: `$D4` = 0. A + Start + Right: `$18` bit 0 set, the stage ends.

Seen in MesenCE (26 December 2026): controller 2, Select + Down held, three times B, all let go: `$39` = 3. `$D4` was set to 3 by hand; B + Select + Left made it 0. A + Start + Right: the view changed to the ship from outside and the stage was over. Without the first step the same buttons did nothing (`$D4` stayed 3 and the stage went on).

### The two combinations in the caves

- Bank 1 $F1FF: `$48` = $62 sets `$65`, the number of ships, to 9. ($EC63 gives 3 at the beginning, $DDEE takes one away.)
- Bank 1 $F1F2: `$48` = $89 sets bit 7 of `$03A6`. At the end of the cave ($F711) $F5E9 looks at it: if it is set, the stage `$5F` goes up by 1 and the next cave is built ($F639, one more ship). If not, or after the last stage, $F60C ends the scene, and the view from the ship comes. $E18A looks at the same bit.
- A + B + Down on controller 1 at $DD00 (two values are written to `$0651` and `$0652`, which are read nowhere) only moves a group of sprites to other places. What they show was not followed.

Seen in MesenCE (31 December 2026): test buttons on (`$39` = 3), A + Start + Right to get into the first cave. B + Select + Left: `$65` from 3 to 9, and 9 on the screen. A + Up + Right: `$03A6` = $FF; then `$064B`, the place in the cave, set to $F0 by hand: $F5F5 ran and a brown cave came. Control run without A + Up + Right: $F60C ran and the big ship in space came.

Read again on 31 December 2026: the other places are flying, shooting and the pause. Controller 2 is looked at only for these combinations.
