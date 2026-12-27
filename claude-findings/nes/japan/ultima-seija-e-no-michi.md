# Ultima - Seija e no Michi (J)

Ultima - Seija e no Michi (Japan).nes

- MD5: ce4fd507ef40d7cb074e0b1b2cba7654
- SHA1: 31734807975bb307e7884e6e4cad344ee5b95e92
- SHA256: 2a8f60cfd47b77188697ec1faf90bc0804aea721d9da4a8b71d161368cf528fb

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $EFFE, RESET $FFDA, IRQ $FFDA.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 15 $F2C7. Buttons in `$F9`, `$F8`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
