# Future Wars - Mirai Senshi Lios (J)

Future Wars - Mirai Senshi Lios (Japan).nes

- MD5: 87ad6c0ecccd9502f25841899c328bae
- SHA1: 50765e729213742611434117d50d0f774049b5d6
- SHA256: 4c7d9abde582f1130304372cd41fb5bbda31bce6af797dd94b42a299e82e9af6

## Secrets

### Sound test

1. On controller 1, hold **B + Select + Up** (no other button).
2. Keep holding and switch the console on, or press **Reset**. Hold until the sound test appears.

In the sound test: **Up** and **Down** change the number, **Left** and **Right** choose between the two lists, **A** plays it. **Start** leaves.

Tried, but it did not work: the game goes to the sound test, but it gets stuck there. The screen stays green and no button does anything.

### See the ending

1. On controller 1, hold **A + Select + Up** (no other button).
2. Keep holding and switch the console on, or press **Reset**. The game shows the scene that normally follows the last stage.

Confirmed: tried in the emulator.

### Continue your saved game at once

1. On controller 1, hold **A + Select + Down** (no other button).
2. Keep holding and switch the console on, or press **Reset**. The game loads the saved game and starts without the title screen.

Confirmed: tried in the emulator.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $F00C, RESET $F000, IRQ $F000.

Status: **from code, not yet run.** The part below was read in the code; the rest of the game was only scanned automatically.

Pad routine: the controllers are read at bank 15 $F6EB. Buttons in `$14`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Correction: the button combinations are used

An earlier version of this file said that no call to this code was found. That was wrong. The start-up code calls it at bank 15 $F0D5: `jsr $F3AC`. So it runs once after every power-on or Reset, before the title.

$F3AC clears the memory, reads the controllers once and compares `$14` (controller 1):

- $A8 (A + Select + Up): calls bank 10 $8003 = $902C. The same routine is called at $F35F after the last stage (`$030D` = $34).
- $68 (B + Select + Up): calls bank 10 $8006 = $A234, the sound test. `$00` (0 to $11) and `$01` (0 to $13) are the numbers, `$02` chooses the list.
- $A4 (A + Select + Down): $F04E loads the save, then bank 13 $8000 is called, the start of the game.
- Anything else: bank 10 $8000, the title.

`$0306` is not a stage number, as written below, but the low byte of the address to call; `$0309` is the bank.

### The button combinations (older text, see the correction above)

Bank 15 $F3B0 to $F47A compares the held buttons `$14` with three combinations and sets the stage number `$0306`: **A + Select + Up** = 3, **B + Select + Up** = 6, **A + Select + Down** = 0. No jump or call to this code was found, so it may be left over from the makers and do nothing in the game.

### Other places with more than one button

- bank 15 $F3BA: `lda 14; cmp #A8; bne F3E1; sta 10; stx 11; lda 0309; pha; lda #80` (A + Select + Up)

Seen in MesenCE (26 December 2026): A + Select + Up held from power-on: `$14` = $A8, and a scene with a castle, mountains and a text box came. B + Select + Up: `$14` = $68, but only a plain dark green picture was seen, so the sound test is not confirmed.

Seen in MesenCE (26 December 2026): with B + Select + Up at power-on $A234 of bank 10 ran in frame 3, but the call of $F01E further on was never reached. The screen stayed plain dark green, `$00` and `$02` stayed 0 with Up, Right, A and Start. After a Reset with the buttons held it was the same.

Seen in MesenCE (26 December 2026): A + Select + Down at power-on showed the map of the game at once, without a title. There was no saved game of our own in this test, so loading one was not seen.
