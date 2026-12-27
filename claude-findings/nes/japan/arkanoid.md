# Arkanoid (J)

Arkanoid (Japan) (En).nes

- MD5: 938bdfa998998d36acf2e2dd8fa737d7
- SHA1: d8c083039d7aa8b3525276bce0ee238ce4a3cf05
- SHA256: 27aa7a13ecdf13311cf982f35fd2d2949f9956ef34d97d8abd1311052dc49036

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 3, 2x16K PRG, 2x8K CHR. NMI $80A0, RESET $8000, IRQ $809B.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $8C55. Buttons in `$04`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
