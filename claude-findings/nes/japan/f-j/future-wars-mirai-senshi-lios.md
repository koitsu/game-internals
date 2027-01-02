# Future Wars - Mirai Senshi Lios (J)

Future Wars - Mirai Senshi Lios (Japan).nes

- MD5: 87ad6c0ecccd9502f25841899c328bae
- SHA1: 50765e729213742611434117d50d0f774049b5d6
- SHA256: 4c7d9abde582f1130304372cd41fb5bbda31bce6af797dd94b42a299e82e9af6

## Secrets

### Sound test (broken)

1. On controller 1, hold **B + Select + Up** (no other button).
2. Keep holding and switch the console on, or press **Reset**. Hold until the sound test appears.

In the sound test: **Up** and **Down** change the number, **Left** and **Right** choose between the two lists, **A** plays it. **Start** leaves.

This does not work, and no other timing of the buttons can help. The game goes to the sound test, but a mistake of the makers stops it there: the screen stays green and no button does anything.

The sound test itself is complete. When we repaired the mistake in the emulator, it came up with its two numbers, and the buttons worked as written above.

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

Status: **read in the code and tried in the emulator; the sound test hangs because of a mistake in the program.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line.

Pad routine: bank 15 $F6DF. Held buttons in `$14` and `$15` (controllers 1 and 2), new ones in `$16` and `$17`. Controller 2 is never used.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### The button combinations

The start-up code calls them at bank 15 $F0D5: `jsr $F3AC`. So they are read once after every power-on or Reset, before the title.

$F3AC clears the memory, reads the controllers once and compares `$14` (controller 1):

- $A8 (A + Select + Up): calls bank 10 $8003 = $902C. The same routine is called at $F35F after the last stage (`$030D` = $34).
- $68 (B + Select + Up): calls bank 10 $8006 = $A234, the sound test. `$00` (0 to $11) and `$01` (0 to $13) are the numbers, `$02` chooses the list.
- $A4 (A + Select + Down): $F04E loads the save, then bank 13 $8000 is called, the start of the game.
- Anything else: bank 10 $8000, the title.

`$0306` and `$0307` hold the address to call, `$0309` the bank.

Seen in MesenCE (26 December 2026): A + Select + Up held from power-on: `$14` = $A8, and a scene with a castle, mountains and a text box came. B + Select + Up: `$14` = $68, but only a plain dark green picture was seen, so the sound test is not confirmed.

Seen in MesenCE (26 December 2026): with B + Select + Up at power-on $A234 of bank 10 ran in frame 3, but the call of $F01E further on was never reached. The screen stayed plain dark green, `$00` and `$02` stayed 0 with Up, Right, A and Start. After a Reset with the buttons held it was the same.

Seen in MesenCE (26 December 2026): A + Select + Down at power-on showed the map of the game at once, without a title. There was no saved game of our own in this test, so loading one was not seen.

### Why the sound test hangs

Pictures go to the screen through a list at `$0100`: address, length, bytes, and $FF as the end mark. The picture interrupt (NMI $F573, $F61A) copies the list ($F729) whenever its first byte is not $FF.

$F030 = $F926 makes such a list with 64 bytes. It writes the first byte at once ($F960), then fetches the 64 bytes one by one from another bank, which is slow, and writes the end mark last ($F98A). So it is safe only if it starts just after an interrupt.

- The title calls $823B first. That routine waits for the interrupt ($F01E), so the list is ready in time.
- The sound test ($A234) calls $F030 almost directly after the interrupt was switched on ($F505), without a wait. The interrupt comes before the list is ready. $F729 finds no end mark, goes on through the rest of page 1, which is also the stack, and does not return.

The time from power-on or Reset to this point does not depend on the player, so it goes wrong each time.

Seen in MesenCE (1 January 2027):

- At power-on with B + Select + Up, 48 of the 64 bytes were written when $F729 began. After that the program stayed in $F729.
- Repaired: `jsr $F006` at $A234 changed to `jsr $F01E` in the memory of the emulator, which waits for some pictures. The sound test came. Up changed `$00`, Right and Left changed `$02`, and with `$02` = $FF Up changed `$01`. A called the routines for both lists ($A291, $A2B1), and the memory of the sound program changed. We did not listen to it. Start set `$0F` to $FF and left; the screen was black 300 pictures later.
- Control, the same buttons without the change: a green screen, and `$00` stayed 0.

The other uses of the buttons are ordinary: menus, walking, the texts and Start for the pause.
