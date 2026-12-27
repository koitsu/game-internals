# Max Warrior - Wakusei Kaigenrei (J)

Max Warrior - Wakusei Kaigenrei (Japan).nes

- MD5: 5d1fda404b62df64d2cb120d784fab4a
- SHA1: 60826aefaf6b604bcd3ffcc758d0c9fcf1272498
- SHA256: 5cdda3d0c15dcdec36db998b6f71fba886c7fb7ed13a1600fa7517c38ff64775

## Secrets

None that a player can reach. The game still contains the text of a sound test, but nothing in the program shows it any more.

This comes from reading the game's code; nothing was tried in the emulator.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $F556, RESET $F3F6, IRQ $F913.

Status: **scanned automatically; the part below that has its own section was then read by hand.** Nothing was run.

Pad routine: the controllers are read at bank 7 $F900. Buttons in `$5F`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### The leftover sound test

The text is at bank 5 $9F26. As in the American version (Isolated Warrior), no call, jump or table that leads to it was found.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words in the program

These words were found as text: SOUND TEST. They can be part of an ordinary menu; the scan found no button code that leads to them. See the section above, read by hand.
