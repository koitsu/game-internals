# Star Wars (J)

Star Wars (Japan) (Namco).nes

- MD5: 6f71e1f0bbbca2163006f3ea4da77d31
- SHA1: d0f38e67fa7b8e0493b2a629d7240adeb48cdf21
- SHA256: 2a41e73c8e0bbffa6703e0f6dc8f9ffc39b8a3da44ebdb4b77c336a955081a68

Star Wars (Japan) (Victor).nes

- MD5: 35993f7a3ba036ef02d66ee7affa1e5b
- SHA1: aa4b3d1985ce79fc8527be3261a33b1806c722f0
- SHA256: 2ec8df2f55553a7ec78d1e07d7c46fb16a8a35393c3f00839a4406342f8056a2

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

The game's text contains the words SECRET. They may belong to an ordinary menu; no button code that leads to them was found.

## Technical details

Mapper 19, 8x16K PRG, 16x8K CHR. NMI $F0B7, RESET $F04C, IRQ $FD05.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $F2E3. Buttons in `$18`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words in the program

These words were found as text: SECRET. They can be part of an ordinary menu; no button code that leads to them was found.

### Version: Victor

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $E003, RESET $E7B0, IRQ $E000.

Scanned in the same way. Buttons in `$0316`, `$030F`, `$2F`. The addresses can be different from the first ROM.

- bank 6 $B716: `lda 7AC8,y; cmp 2F; beq B723; dey; bne B716; jmp D726; jmp D7F1; lda 0309`

The addresses above the version sections are those of `Star Wars (Japan) (Namco).nes`.
