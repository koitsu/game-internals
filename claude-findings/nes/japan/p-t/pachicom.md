# Pachicom (J)

Pachicom (Japan).nes

- MD5: bbad2bac49150d5b7cadf22a9c05b532
- SHA1: 12b5e271725fc3ffe2aa9bb892102e92ccefda30
- SHA256: a931dbda6edc4f65ad6b3d2a6fc162b78b586f724e647832bd13fa233610260b

## Secrets

None found that a player can use. There is a hidden message of the programmers inside the game (jokes and names, in Japanese written with our letters), but the game never shows it. You can only see it by opening the game file on a computer.

The button tests of the whole game were read in the code. Nothing was tried in the emulator.

## Technical details

Mapper 0, 2x16K PRG, 1x8K CHR. NMI $8003, RESET $86E0, IRQ $8006.

Status: **read in the code; no secret found.** Every use of the button variables that the tools find, Reset and the names or passwords were read in the code; the rest of the game (enemies, levels) was not read line by line. Nothing was run.

Pad routine: the controllers are read at bank 0 $899D. Buttons in `$9A`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### The word DEBUG

"DEBUGGER" is part of a long text at bank 0 $8010-$86DF: a message of the programmers and their names. Nothing in the program refers to it. The buttons (`$9A`) are only used in the ordinary way.

### Reset

$893F compares `$00`-`$05` with the six bytes at $8040 (`BearG'`). If they are still there, the memory has survived, and `$06`-`$1D` are kept after Reset; otherwise everything is cleared ($8959). No button is read there.
