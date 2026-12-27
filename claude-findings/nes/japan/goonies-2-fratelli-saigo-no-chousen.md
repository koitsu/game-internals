# Goonies 2 - Fratelli Saigo no Chousen (J)

Goonies 2 - Fratelli Saigo no Chousen (Japan).nes

- MD5: 2cad59bad6950aef63c044045a3f5b37
- SHA1: 3e82d15d5a66b053e8139e2989c0a7d49937e37a
- SHA256: 5e4c732b6388e0aa6cec5bdb79bd8e4692771d7b0d252c836827b4878aa60fd1

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C07C, RESET $C008, IRQ $C0C9.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $D0E4. Buttons in `$04`, `$75`, `$6F`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
