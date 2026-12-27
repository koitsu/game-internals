# Rollerball (U)

Rollerball (USA).nes

- MD5: e0431927fabb77c6d107629e295efc98
- SHA1: 3176158dedaa0864e0ba00335e987b183805fd1c
- SHA256: 074ba126f1baf080510ab4b635221ea49b946e636256a480bb4f82c0eea86beb

## Secrets

No secret was found. The word DEBUG is only part of the names of the makers ("DEBUGGERS").

The rest of the game was only checked by a script, and nothing was tried in the emulator.

## Technical details

Mapper 1, 8x16K PRG, 4x8K CHR. NMI $C073, RESET $C000, IRQ $C05E.

Status: **from code, not yet run.** The parts at the end were read in the code; the rest of the game was only scanned automatically.

Pad routine: the controllers are read at bank 7 $DF2D. Buttons in `$0C`, `$0A`, `$0B`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

The open points were read by hand later; see the end of this file.

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words in the program

These words were found as text: DEBUG. They can be part of an ordinary menu; no button code that leads to them was found.

### Words compared with memory

Most of these are marks that show if the memory survived a reset (kept high score) or belongs to this game:

- bank 7 $C13D: "SUPRA"

### The word DEBUG

It is "DEBUGGERS" in the staff list at bank 5 $B72B.
