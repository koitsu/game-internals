# Magic Darts (U)

Magic Darts (USA).nes

- MD5: 3eba43103aaf4ddf0e2ab25917c45477
- SHA1: 9707b990a982117b2440d49b068b2e6cd7e5cea8
- SHA256: 8ded6b637af847a8a68ba695bcaa64a4fa4c4078bd5a63e93adfc4036aa7d6c6

## Secrets

None that a player can reach. The game still contains a tool of its makers for testing sounds (FAMICOM SOUND DEBUGER), but nothing in the program starts it.

This comes from reading the game's code; nothing was tried in the emulator.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $FFCB, RESET $FF8A, IRQ $FFCE.

Status: **scanned automatically; the part below that has its own section was then read by hand.** Nothing was run.

Pad routine: the controllers are read at bank 1 $8232. Buttons in `$04B9`, `$04BB`, `$04E0`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### The leftover sound tool

"FAMICOM SOUND DEBUGER / MMC1 VERSION" and its labels (KEY, OCT, STP, GTE, PRG, VOL) are drawn by routines inside the sound program, as in the Japanese version. Nothing calls them.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words in the program

These words were found as text: DEBUG. They can be part of an ordinary menu; the scan found no button code that leads to them. See the section above, read by hand.
