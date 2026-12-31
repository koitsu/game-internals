# Matou no Houkai - The Hero of Babel (J) (disk)

Matou no Houkai - The Hero of Babel (Japan).fds

- MD5: c99707b5b9cc8520d83870eed967c1b2
- SHA1: 02df4afc38dd8420873a8074c1389dce380ad1f6
- SHA256: cca9fcc960aa41a4841f393c6b5ca9455e8c201373fcb4d8c66cce3078a1ab5d

## Secrets

None found. The word DEBUG in the game belongs to the credits: it thanks the people who tested the game.

This comes from reading the game's code; nothing was tried in the emulator.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **scanned automatically; the part below that has its own section was then read by hand.** Nothing was run.

Pad routine: the disk system BIOS reads the controllers. Buttons in `$F8`, `$F5`, `$F6`, `$F7`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### The word DEBUG

The text is "DEBUG PLAY / MANY FRIENDS", a line of the credits.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words in the program

These words were found as text: DEBUG. They can be part of an ordinary menu; the scan found no button code that leads to them. See the section above, read by hand.
