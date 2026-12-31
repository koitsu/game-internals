# Ms. Pac-Man (U)

Ms. Pac-Man (USA) (Namco).nes

- MD5: 67e0acb6d58ff6ed027e6b0e3a059074
- SHA1: e6083431010eca48f541f68dde960b342f9043c1
- SHA256: 66a71b9a8c21ce00f74c2646688f61015143dbf714d3d52a8a1d3237c352d4ad

## Secrets

None that a player can reach. The game still contains a test menu (CHAR TEST, OBJ TEST, SOUND TEST), but the switch that allows it is always off.

This comes from reading the game's code; nothing was tried in the emulator.

## Technical details

Mapper 0, 2x16K PRG, 1x8K CHR. NMI $C107, RESET $FFF7, IRQ $C198.

Status: **scanned automatically; the part below that has its own section was then read by hand.** Nothing was run.

Pad routine: the controllers are read at bank 1 $C1D4. Buttons in `$00`, `$02`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### The leftover test menu

Menu at bank 1 $C69B (state `$30` = 1). The title screen opens it with Select held and A pressed, but only if bit 80 of `$8D` is set ($C563 to $C573). The only place that writes `$8D` is $C091, and it writes 0. With the bit set, Select + Start would also restart the game ($C09C). To see the menu, `$8D` = $80 would have to be set by hand in an emulator.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words in the program

These words were found as text: SOUND TEST. They can be part of an ordinary menu; the scan found no button code that leads to them. See the section above, read by hand.
