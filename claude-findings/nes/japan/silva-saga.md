# Silva Saga (J)

Silva Saga (Japan).nes

- MD5: 5fb256cc3cba58cabb2ba49a39dd9fe4
- SHA1: 44337b32ab3452b3b6f0811e7de826f6df3bdc28
- SHA256: 05ead8c0b81ebce6c616a9352a778f661304e7f91efa026d517c62477e886c28

## Secrets

No secret that you can use was found. A test screen for the sound program (FAMICOM SOUND DEBUGER) is still inside the game, but nothing opens it.

The rest of the game was only checked by a script, and nothing was tried in the emulator.

## Technical details

Mapper 4, 16x16K PRG, 32x8K CHR. NMI $C000, RESET $FBC3, IRQ $C186.

Status: **from code, not yet run.** The parts at the end were read in the code; the rest of the game was only scanned automatically.

Pad routine: the controllers are read at bank 11 $A523, bank 15 $D9AB. Buttons in `$05`, `$CE`, `$0100`, `$0101`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

The open points were read by hand later; see the end of this file.

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It stopped at the places listed below; on a short look they are ordinary (menus, movement, pause or leaving a screen). A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Places with more than one button

- bank 7 $848D: `lda CE; cmp B3C4,x; dec 20; dec B6,x`

### Words in the program

These words were found as text: DEBUG. They can be part of an ordinary menu; no button code that leads to them was found.

### The word DEBUG

"FAMICOM SOUND DEBUGER / MMC1 VERSION 1" is a test screen that came with the sound program in bank 8 (start $AE60, screen $ADAA, controls $AB40; it copies the buttons from `$04E5` to `$066D`). Nothing calls it.
