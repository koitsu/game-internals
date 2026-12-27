# Defender II (U)

Defender II (USA).nes

- MD5: 001717c1a6b499c24d576dfa5248cebc
- SHA1: 4a72d1e9b95a855a70a713e06a50ec0c85ef9f00
- SHA256: 56220eda8957836cc4979202c12404af691b789598786b54b0aeeb19523909d5

## Secrets

None found. Most of the game was only checked by a script, and nothing was tried in the emulator.

The word DEBUG is part of a hidden signature of the programmer. The game never shows it.

## Technical details

Mapper 0, 1x16K PRG, 1x8K CHR. NMI $CAA1, RESET $C983, IRQ $CA9E.

Status: **scanned automatically; the part below that has its own section was then read by hand.** Nothing was run.

Pad routine: the controllers are read at bank 0 $C44B. Buttons in `$19`, `$00`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### The word DEBUG: a signature in the program

At $C645 the program has the text "DEBUGED BY TOSHIO SENGOKU ( Intelligent Systems ) 1987/07/31 15:00". It stands between two routines and nothing in the code points to it. It is a note of the programmer, not a debug mode.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words in the program

These words were found as text: DEBUG. They can be part of an ordinary menu; the scan found no button code that leads to them. See the section above, read by hand.
