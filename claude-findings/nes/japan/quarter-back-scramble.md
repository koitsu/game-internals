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

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C156, RESET $BFD0, IRQ $C1B6.

Status: **from code, not yet run.** The parts at the end were read in the code; the rest of the game was only scanned automatically.

Pad routine: the controllers are read at bank 7 $C2DD. Buttons in `$8D`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

Correction: this was the result of the script only. A secret was found later by reading the code; see the end of this file.

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words in the program

These words were found as text: SOUND TEST. They can be part of an ordinary menu; no button code that leads to them was found.

### Secret: sound test

Bank 0 $81B0 compares the held buttons (`$06`) with the table $8204 `81 88 82 84 81 84 82 88 41 48 42 44 41 44 42 48`. `$3B` counts the right ones; a wrong one does not reset it. At 16 (`cmp #10`) `$02` becomes 2, and bank 7 $C26A goes to $F8F4 and bank 6 $BABB, the sound test. Its text is entry $11 of the list at bank 5 $8F23.

To test: watch `$3B` go from 0 to $10, then `$02` = 2.

Seen in MesenCE (26 December 2026): SOUND TEST with MUSIC and EFFECT opened on the title; `$3B` = $10, `$02` = 2.
