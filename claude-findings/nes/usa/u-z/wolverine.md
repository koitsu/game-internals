# Wolverine (U)

Wolverine (USA).nes

- MD5: 5ba2a9f2fa252b6c124b1f9092d78785
- SHA1: 8d16c69ec3f38803240eb9d181662772b166cd4b
- SHA256: d7e854b1ba6e0db0c2ec43d55e1a6cc1d26c135a5610710a39a88e6ee64b7c89

## Secrets

No secret that you can use was found. The words CHEAT ON are left over in the game, but the game never shows them, and no code for a cheat was found.

All places where the game looks at the buttons were read in the code. Nothing was tried in the emulator.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $07FD, RESET $FF50, IRQ $FCFF.

Status: **from code: all places that look at the buttons were read; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 7 $FB02. Each button has its own variable with its last 8 frames: `$0499` A, `$0498` B, `$0497` Select, `$0496` Start, `$0495` Up, `$0494` Down, `$0493` Left, `$0492` Right; controller 2 has `$049A` to `$04A1`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Text CHEAT ON

Bank 0 $A0E4 has the text **CHEAT ON**. The three controller variables `$0497`, `$0498` and `$0499` are checked together right before it ($A06F, $A0A8). The combination was not found by the scan. The way to it is the open question for this game.

### Words in the program

These words were found as text: CHEAT. They can be part of an ordinary menu; see above.

### CHEAT ON is not used

Correction: the open question above is answered. The text at bank 0 $A0E4 (mapped at $80E4) is not referred to anywhere in the program.

Correction: `$0497`, `$0498` and `$0499` are not three controllers. Each button has its own variable with its history, bit 7 = now: `$0499` A, `$0498` B, `$0497` Select, `$0496` Start, `$0495` Up, `$0494` Down, `$0493` Left, `$0492` Right. The checks at $A06F and $A0A8 only mean "A, B, Select or Start skips the logo".

The flag `$04AA` next to the text is only ever cleared ($80E9).

Read again on 31 December 2026: the other places go through eight small routines (bank 7 $CF53 to $CFAB), one for each button, and no place asks for a combination. `$C22A` and `$C24F` only ask whether Left or Right has been held for 7 frames. `$04AA` would switch off sounds and the loss of a life (bank 7 $F3E4, bank 0 $816E), but the game can only clear it. Reset ($FF50) looks at no buttons.
