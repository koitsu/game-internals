# Rollerball (J)

Rollerball (Japan).nes

- MD5: 128588fa9b7927e2934197207ab18627
- SHA1: 915d72a26db5be627d08591f13e726f531d51c18
- SHA256: 5dc1603b9026a5eb621c519d79e4530b94402f49690233257b6c0536ac9147a5

## Secrets

No secret was found. The word DEBUG is only part of the names of the makers ("DEBUGGERS").

The rest of the game was only checked by a script, and nothing was tried in the emulator.

## Technical details

Mapper 1, 8x16K PRG, 4x8K CHR. NMI $C056, RESET $C000, IRQ $C041.

Status: **from code, not yet run.** The parts at the end were read in the code; the rest of the game was only scanned automatically.

Pad routine: the controllers are read at bank 7 $DA4C. Buttons in `$0C`, `$0A`, `$0B`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

The open points were read by hand later; see the end of this file.

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words in the program

These words were found as text: DEBUG. They can be part of an ordinary menu; no button code that leads to them was found.

### Words compared with memory

Most of these are marks that show if the memory survived a reset (kept high score) or belongs to this game:

- bank 7 $C120: "SUPRA"

### The word DEBUG

It is "DEBUGGERS" in the staff list at bank 5 $9707.
