# Magic Darts (J)

Magic Darts (Japan).nes

- MD5: 6248f372783a2101c6b00780b3a46a8d
- SHA1: 2c59b2018b9c3314d55e61d79ca2490fc78e67bc
- SHA256: 6fef645b147404548543ecc6fece7e255bb424c7e7170aa7bccb57fa32431d0e

## Secrets

None that a player can reach. The game still contains a tool of its makers for testing sounds (FAMICOM SOUND DEBUGER), but nothing in the program starts it.

This comes from reading the game's code; nothing was tried in the emulator.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $FFCB, RESET $FF8A, IRQ $FFCE.

Status: **scanned automatically; the part below that has its own section was then read by hand.** Nothing was run.

Pad routine: the controllers are read at bank 1 $8232. Buttons in `$04B9`, `$04BB`, `$04E0`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### The leftover sound tool

"FAMICOM SOUND DEBUGER / MMC1 VERSION" and its labels (KEY, OCT, STP, GTE, PRG, VOL) are drawn by routines inside the sound program: bank 7 $CAEE, $CBAC, $CCAE and $CD05, with a copy in bank 3. Nothing calls them.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words in the program

These words were found as text: DEBUG. They can be part of an ordinary menu; the scan found no button code that leads to them. See the section above, read by hand.
