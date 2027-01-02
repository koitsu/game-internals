# Heracles no Eikou II - Titan no Metsubou (J)

Heracles no Eikou II - Titan no Metsubou (Japan).nes

- MD5: 43e6f72cca35e5c53cb7c9c146095bea
- SHA1: 323e3e343d284174aca39941608ce11490128262
- SHA256: ad3dbe9909bc5742388f89d78c1f9995c1813458151738beea1a0e6bfecc1d55

## Secrets

### The name that the game refuses

Call yourself **へらくれす** (Heracles) and choose おわり. The game does not accept it: the name is cleared and you must enter another one. It gives no reason.

Confirmed in the emulator: this name was cleared, and other names were accepted.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $C3B7, RESET $FFD0, IRQ $C449.

Status: **read in the code and tried in MesenCE.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line.

Pad routine: bank 15 $C595. Held buttons in `$B5`, those of the picture before in `$B7`; the directions as a number in `$AA`. Controller 2 is not read.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

14:$813C compares the finished name `$7500` with 27 31 12 34 17 (へらくれす; 0B = あ) and jumps back to $80B2, the start of the name screen. The four bytes at `$7FE0` compared at 14:$A38C only show whether the save RAM holds a game. 14:$A985 is the letter wheel.

Seen in MesenCE (1 January 2027): with 27 31 12 34 17 in `$7500` to `$7504`, おわり brought all five back to the empty sign $7A, and the place `$749A` back to 1. Control with あああああ: the game went on to the menu.

The other uses of `$B5` are ordinary: ending a text, the menus and walking. When `$7051` is set, the game moves by itself in a scene ($C5CA). This is the only name that the game looks for.
