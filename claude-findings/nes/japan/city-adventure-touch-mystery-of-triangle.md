# City Adventure Touch - Mystery of Triangle (J)

City Adventure Touch - Mystery of Triangle (Japan).nes

- MD5: 71708ce7de5ffa575ae9ec0d43f53cd7
- SHA1: f805588a6104f8ce50acbe493b5dff3dedf3cce5
- SHA256: f77fbbaf67349128c2690a013cc0fab6332ce2aec6763c7d6dea7d04ca14a6af

## Secrets

### Sound test

A list of the game's sounds that you can play (SOUND TEST, NUMBER).

You need two controllers.

1. Hold **A + B** on controller 1 and **A + B** on controller 2.
2. Keep all four held and switch the console on, or press Reset.
3. Let go when SOUND TEST appears.

In the sound test, **Right** and **Left** change the number, **A** plays, **B** stops. There are 22 numbers. No way out was found; press Reset.

Confirmed: tried in the emulator.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C090, RESET $F396, IRQ $C102.

Status: **scanned automatically; the part below that has its own section was then read by hand.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C3FE. Buttons in `$01`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Secret: sound test

The start-up code clears the memory, runs a few set-up routines and calls bank 7 $F042 once ($F3F3), before the opening. $F042 reads the controllers and needs `$01 & 3 = 3` and `$02 & 3 = 3`: A and B on both controllers (this game reads with ROR, so A=01 B=02). It then loads a palette from $F07F and calls far routine $0A (`lda #$0A; jmp $C7EE` at $F079). In the text drawing order the numbers mean bank * 32 + routine, so this is bank 0, routine 10.

Bank 0 finds its routines through the table at $BE6B. Entry 10 is $BDA7: it prints the lines that start at $B344 (table $B31D, offset $27), SOUND TEST and NUMBER, and then loops: Right or Left change the number `$51` from 1 to $16, A plays the entry of table $BE43, B stops the sound ($97D4). The loop has no exit.

### Result of the automatic scan: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words in the program

These words were found as text: SOUND TEST. They can be part of an ordinary menu; the scan found no button code that leads to them. See the section above, read by hand.

Seen in MesenCE (26 December 2026): SOUND TEST NUMBER 01 opened; `$03C6` = 1.
