# Heracles no Eikou II - Titan no Metsubou (J)

Heracles no Eikou II - Titan no Metsubou (Japan).nes

- MD5: 43e6f72cca35e5c53cb7c9c146095bea
- SHA1: 323e3e343d284174aca39941608ce11490128262
- SHA256: ad3dbe9909bc5742388f89d78c1f9995c1813458151738beea1a0e6bfecc1d55

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $C3B7, RESET $FFD0, IRQ $C449.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 15 $C5A4. Buttons in `$B5`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words compared with memory

Most of these are marks that show if the memory survived a reset (kept high score) or belongs to this game:

- bank 14 $A38C: "deco"
