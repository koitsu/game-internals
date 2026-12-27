# Dash Yarou (J)

Dash Yarou (Japan).nes

- MD5: 4bd78c576c3109940414d556d44219b2
- SHA1: 0ac2e0af5d8da4e474176ce5321044e51ee0d718
- SHA256: 317210ec485c869d9e6e88230f01402c5aebd94107cfeea22ac08914b6b85b49

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C089, RESET $C008, IRQ $D23D.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $DA6E. Buttons in `$0300`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
