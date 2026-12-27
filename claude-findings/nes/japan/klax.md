# Klax (J)

Klax (Japan).nes

- MD5: e910f1909d556a2df0110286bec87c93
- SHA1: 2c58fc111293afc3da8cb118c583931b19762414
- SHA256: 71c76e200124706eedbb10c0803fa80cf9615d1809fc466f2d16819facf4c6c7

## Secrets

None found. The sound test is an ordinary item: the third line of the title menu opens a screen called STUFF with DRUM TEST, BLOB BALL, SOUND TEST and EXIT. Choose with Up and Down, start with A.

This comes from reading the game's code; nothing was tried in the emulator.

## Technical details

Mapper 4, 8x16K PRG, 8x8K CHR. NMI $F900, RESET $FDCD, IRQ $E3C2.

Status: **scanned automatically; the part below that has its own section was then read by hand.** Nothing was run.

Pad routine: the controllers are read at bank 3 $AD32, bank 7 $ED32. Buttons in `$97`, `$8F`, `$93`, `$90`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### The words SOUND TEST

They are part of the STUFF screen in the screen table at bank 1 $A563. The title menu at bank 0 $B317 keeps the line in `$044C`; line 2 does `jmp $9820`, the STUFF menu. There line 0 is the drum test (A, B, Select play sounds 5, 6, 7), line 1 blob ball, line 2 the sound test and line 3 the exit. The title menu is reached with no code.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words in the program

These words were found as text: SECRET, SOUND TEST. They can be part of an ordinary menu; the scan found no button code that leads to them. See the section above, read by hand.
