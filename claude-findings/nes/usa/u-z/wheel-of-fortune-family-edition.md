# Wheel of Fortune - Family Edition (U)

Wheel of Fortune - Family Edition (USA).nes

- MD5: 76727b5d02a01c2ebd5185c74c22afba
- SHA1: bf9ba30d9b54701bf744eb3284c0b5937fbd6533
- SHA256: b1932d5cdf35e1ecd4e1cb778c82ac472bb51bc85f15f7b1351b36000c3a754c

## Secrets

No secret was found. The word CHEAT is only part of the puzzles that you must guess.

The rest of the game was only checked by a script, and nothing was tried in the emulator.

## Technical details

Mapper 7, 8x16K PRG, no CHR ROM. NMI $FC48, RESET $FF90, IRQ $FC5E.

Status: **from code, not yet run.** The parts at the end were read in the code; the rest of the game was only scanned automatically.

Pad routine: the controllers are read at bank 0 $8781. Buttons in `$21`, `$20`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

The open points were read by hand later; see the end of this file.

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words in the program

These words were found as text: CHEAT, SECRET. They can be part of an ordinary menu; no button code that leads to them was found.

### The word CHEAT

It is in two of the puzzle phrases (bank 4 $AB58 and $B93F).
