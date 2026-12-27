# Just Breed (J)

Just Breed (Japan).nes

- MD5: 2b64f4e1ed39b5fca9741021a46d1ceb
- SHA1: 516264328536f3d21594a0ec761a7eaa54cdd0db
- SHA256: 1b7c6a038454c1f2fa05e2c63030ce9f8e5b0d612405ed5cc5f5e461d6cbc7e0

## Secrets

None found. The word DEBUG was a mistake of the script: these letters are only a chance match in the game's data.

The rest of the game was only checked by a script; nobody read all of its code and nothing was tried in the emulator.

## Technical details

Mapper 5, 32x16K PRG, 32x8K CHR. NMI $E143, RESET $E000, IRQ $E2C4.

Status: **scanned automatically; the part below that has its own section was then read by hand.** Nothing was run.

Pad routine: the controllers are read at bank 0 $A937, bank 30 $8297. Buttons in `$0A`, `$0C`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### The word DEBUG

The match at bank 24 $982E is in data that is not text. The controllers are read at bank 30 $828B into `$0A` and `$0B`; the uses looked at are ordinary.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It stopped at the places listed below; on a short look they are ordinary (menus, movement, pause or leaving a screen). A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Places with more than one button

- bank 5 $951D: `bit 0C; cmp (D2),y; jmp BB6A; lsr 0D18`

### Words in the program

These words were found as text: DEBUG. They can be part of an ordinary menu; the scan found no button code that leads to them. See the section above, read by hand.
