# Ultima - Warriors of Destiny (U)

Ultima - Warriors of Destiny (USA).nes

- MD5: 8c27c610e914af7bc3d647585687621b
- SHA1: a3d327951eb241ffe123ee8bb6862692e695f761
- SHA256: 43bc37291f55ab612cdbd3ed8917aa40913b38e7e4f6ceffe3366e968cbeb9ab

## Secrets

None found. The button tests of the whole game were read in the code. Nothing was tried in the emulator.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $CE4B, RESET $C000, IRQ $FC1C.

Status: **read in the code; no secret found.** Every use of the button variables that the tools find, Reset and the names or passwords were read in the code; the rest of the game (enemies, levels) was not read line by line. Nothing was run.

Pad routine: the controllers are read at bank 0 $9AEA, bank 15 $CDEB. Buttons in `$01`, `$02`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The list at bank 4 $9448 holds things and signs on the map that the game treats in the same way, not buttons.

`$01` is held, `$02` newly pressed. The uses are the menus, the questions, walking and the cursor.
