# Pachicom (J)

Pachicom (Japan).nes

- MD5: bbad2bac49150d5b7cadf22a9c05b532
- SHA1: 12b5e271725fc3ffe2aa9bb892102e92ccefda30
- SHA256: a931dbda6edc4f65ad6b3d2a6fc162b78b586f724e647832bd13fa233610260b

## Secrets

No secret that you can use was found. There is a hidden message of the programmers inside the game (jokes and names, in Japanese written with our letters), but the game never shows it. You can only see it by opening the game file on a computer.

The rest of the game was only checked by a script, and nothing was tried in the emulator.

## Technical details

Mapper 0, 2x16K PRG, 1x8K CHR. NMI $8003, RESET $86E0, IRQ $8006.

Status: **from code, not yet run.** The parts at the end were read in the code; the rest of the game was only scanned automatically.

Pad routine: the controllers are read at bank 0 $899D. Buttons in `$9A`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

The open points were read by hand later; see the end of this file.

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words in the program

These words were found as text: DEBUG. They can be part of an ordinary menu; no button code that leads to them was found.

### The word DEBUG

"DEBUGGER" is part of a long text at bank 0 $8010-$86DF: a message of the programmers and their names. Nothing in the program refers to it. The buttons (`$9A`) are only used in the ordinary way.
