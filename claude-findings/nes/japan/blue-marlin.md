# The Blue Marlin (J)

Blue Marlin, The (Japan).nes

- MD5: 729062d5f2c5bb0194eee76ea76c77f7
- SHA1: a53670a4bb906453a1111e975af8159cbae424d0
- SHA256: f87ce902fa90be7f58bbae1c93a1e1c982a414eac27b99816b8b33530b56ae3d

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $E124, RESET $E000, IRQ $E1B4.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C030. Buttons in `$46`, `$48`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words compared with memory

Most of these are marks that show if the memory survived a reset (kept high score) or belongs to this game:

- bank 7 $E057: "MEGUMI.MY.LO"
