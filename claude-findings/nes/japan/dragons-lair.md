# Dragon's Lair (J)

Dragon's Lair (Japan).nes

- MD5: a54e0bdacb3fd86d6c327c3d02245a60
- SHA1: 365a75d779e2259306e4aa995faa4761a41a8a4d
- SHA256: 0952921522c7341afecd7afdb2294acd06f2b081616770237786fa793b68f7c0

## Secrets

None found. Most of the game was only checked by a script, and nothing was tried in the emulator.

The words ROUND SELECT are not a hidden menu: the script found them inside BACKGROUND, FOREGROUND, SELECTED.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $E894, RESET $FEA2, IRQ $E84C.

Status: **scanned automatically; the part below that has its own section was then read by hand.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C173. Buttons in `$032F`, `$032E`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### The words ROUND SELECT: leftover text of a PC program

Bank 4 $B380-$B4C0 holds text such as "INVALID NUMBER OF CHARACTERS TO READ", "BACKGROUND FOREGROUND SELECTED TITLE", "COLOR MUST BE", "CREATE_BUFFER" and "CREATE_WINDOW". These are messages of a program on the makers' computer (a text editor, by the look of it) that ended up in unused space of the ROM. The game does not use them.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words in the program

These words were found as text: ROUND SELECT. They can be part of an ordinary menu; the scan found no button code that leads to them. See the section above, read by hand.
