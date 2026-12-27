# Isolated Warrior (U)

Isolated Warrior (USA).nes

- MD5: 0b8cee97f6fd1e49900088cf7b0f4454
- SHA1: bc8c3e0cc9e85397fe1bfb16e0864a361335e6c4
- SHA256: 63586169116820193022ac726e5105d66b3ffd4c3374889728b37e9390b458f6

## Secrets

None that a player can reach. The game still contains the text of a sound test, but nothing in the program shows it any more.

This comes from reading the game's code; nothing was tried in the emulator.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $F592, RESET $F432, IRQ $F94F.

Status: **scanned automatically; the part below that has its own section was then read by hand.** Nothing was run.

Pad routine: the controllers are read at bank 7 $F93C. Buttons in `$5F`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### The leftover sound test

"SOUND TEST", "BGM NO", "EFT NO" are at bank 5 $9F2A, right after a routine that prints numbers. No call, jump or table that leads to them was found; the entry at bank 5 $800F (`jmp $9F08`) has no caller either.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words in the program

These words were found as text: SOUND TEST. They can be part of an ordinary menu; the scan found no button code that leads to them. See the section above, read by hand.
