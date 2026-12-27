# Tecmo Bowl (J)

Tecmo Bowl (Japan).nes

- MD5: a58a2158861f6c040ccc95818a140dbe
- SHA1: 8d0be2da821e1bb082929bd06385b1f98da341e5
- SHA256: d6895fad0688fa33310495abe81a8f5676e1af7212b23913c812c0f22338e15f

## Secrets

No secret was found. The word DEBUG is only part of the names of the makers.

The rest of the game was only checked by a script, and nothing was tried in the emulator.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C060, RESET $BFE0, IRQ $C060.

Status: **from code, not yet run.** The parts at the end were read in the code; the rest of the game was only scanned automatically.

Pad routine: the controllers are read at bank 7 $C211. Buttons in `$0F`, `$10`, `$0D`, `$0E`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

The open points were read by hand later; see the end of this file.

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words in the program

These words were found as text: DEBUG. They can be part of an ordinary menu; no button code that leads to them was found.

### The word DEBUG

It is "DEBUGER" in the staff list at bank 1 $A43A.
