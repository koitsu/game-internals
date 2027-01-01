# Quarter Back Scramble (J)

Quarter Back Scramble (Japan).nes

- MD5: 0f06086f8d959d0cdd5b1db4ca7b7d1b
- SHA1: 3d8e03e19a7ee8db0ec5eaf1e671804dbbae04de
- SHA256: 7e39bcf0d62838a47a94c5bd6071ac84e926d1e9ce1ed1cdc0588486e029bd7b

## Secrets

### Sound test

1. Wait until the opening has finished and the title screen is complete.
2. Hold **A**. While you hold it, press **Right, Up, Left, Down, Right, Down, Left, Up**.
3. Let go of A and hold **B**. While you hold it, press the same again: **Right, Up, Left, Down, Right, Down, Left, Up**. SOUND TEST opens.
4. **Up** and **Down** choose the line, **Left** and **Right** the number, **B** plays, **A** stops.

A wrong press does no harm. Just go on with the right one.

Confirmed: tried in the emulator.

### A game of one minute

1. Start a game, so that the menu GAME TIME appears (15, 10 or 5 minutes). Move to **5 MINUTES**.
2. Hold **Down** on **controller 2**.
3. On controller 1 hold **Up** (the choice goes to 10 minutes), then hold **Select** as well (it goes back to 5 minutes).
4. Keep all three held and press **B** on controller 1. The line now says **1 MINUTE**. Do it again to get 5 minutes back.

What counts is that Up, Down, Select and B are down together on the two controllers while 5 MINUTES is chosen, and that B is the last one.

Confirmed: tried in the emulator. Without B the line stayed at 5 minutes. The game itself was not played.

### A drum recorder in the sound test

Open SOUND TEST (see above). The screen does not say so, but you can now play drums on **controller 2** and record them:

- **B, Up, Down, Left** and **Right** on controller 2 each play a drum, and **A** plays a sound effect.
- **Start** on controller 1 begins to record. Play on controller 2, then press **Start** again to stop.
- **Select** on controller 1 plays your recording back, in the same rhythm.

Confirmed: tried in the emulator. Five drums were recorded, and Select played five drums. Without a recording Select played nothing.

### Players that nobody steers (not understood)

1. Choose **2PLAY**, so that GAME TIME comes.
2. Hold **B + Up** on **controller 2** and press **Start** on controller 1.

By the code, no player on the field then follows the controllers: all of them move by themselves, and the two of you only make the choices.

Partly confirmed: in the emulator the game accepted the buttons, and in the game for one player it did not. The effect comes from reading the code; we did not get as far as the match.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C156, RESET $BFD0, IRQ $C1B6.

Status: **read in the code; tests in MesenCE are noted below.** All places that look at the buttons were read.

Pad routine: the controllers are read at bank 7 $C2DD. `$04` / `$05` = new buttons of controller 1 / 2, `$06` / `$07` = held.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Words in the program

These words were found as text: SOUND TEST. They can be part of an ordinary menu; no button code that leads to them was found.

### Secret: sound test

Bank 0 $81B0 compares the held buttons (`$06`) with the table $8204 `81 88 82 84 81 84 82 88 41 48 42 44 41 44 42 48`. `$3B` counts the right ones; a wrong one does not reset it. At 16 (`cmp #10`) `$02` becomes 2, and bank 7 $C26A goes to $F8F4 and bank 6 $BABB, the sound test. Its text is entry $11 of the list at bank 5 $8F23.

To test: watch `$3B` go from 0 to $10, then `$02` = 2.

Seen in MesenCE (26 December 2026): SOUND TEST with MUSIC and EFFECT opened on the title; `$3B` = $10, `$02` = 2.

### One minute

Bank 0 $8833, when B is new in the GAME TIME menu: `$06` OR `$07` = $6C (B + Select + Up + Down) and `$12` = 2 (third line) switch `$0743` between 1 and 0 and write the digit. At $8976 `$0743` = 0 turns the time `$072A` = 5 into 1.

Seen in MesenCE (31 December 2026): with the four buttons `$0743` = 0, the line 1 MINUTE, and `$072A` = 1 after Start. Control run without B: `$0743` = 1, 5 MINUTES and `$072A` = 5.

### Drum recorder

Bank 6 $BC45, called in every picture of the sound test. $BC4C: the new buttons of controller 2 start one of five samples ($BCA8, table $8080) or sound 7. $BCCB: Start switches `$67` (record), Select `$68` (play). The buttons and the pauses between them are written to $043E up to $07C0 ($BD59), $FF is the end.

Seen in MesenCE (31 December 2026): Start, then B, Up, Down, Left, Right and A on controller 2, Start: `$0440` on = `40 00 0A 08 00 0A 04`. Select: `$68` = 1, $BCA8 ran 5 times, then `$68` = 0. Control run with the same drums but no recording: Select ran $BCA8 0 times.

### B + Up on controller 2

Bank 7 $CF8E, one moment after GAME TIME: if `$0771` has bit 1 (2PLAY) and `$07` has $48 (B + Up), `$06F4` = 1. Bank 7 $ECF5 then puts $FF into `$AC` and `$AD`, the numbers of the two players that are steered; $DB31, $F423, $F6D7, $F82C and bank 3 $9FF4, $A0A1 go the way of a game without people.

Seen in MesenCE (31 December 2026): 2PLAY with B + Up held: `$06F4` = 1. Control runs: without the buttons 0, and 1PLAY with them 0.
