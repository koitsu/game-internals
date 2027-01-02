# Hector '87 (J)

Hector '87 (Japan).nes

- MD5: 89fc3dcf4db9e9a3ab2c1c691b7ac16b
- SHA1: 0dbddb9c347c0a122adce09348b15c3d5b73e3ec
- SHA256: 29536f419a91cbdd93ee437339519f528eafdf0d028da801ba1c8f76e5beb02e

## Secrets

None found that you can reach with buttons. The button tests were read in the code.

A stage select of the makers is still in the game. It says SHOOTING GAME HECTOR TEST, HISTORY 1, and you choose from 1 to 6 with Up and Down. But no button leads to it: we saw it only by changing the program in the emulator.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $DB5E, RESET $D867, IRQ $DBA1.

Status: **read in the code; no secret found.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line. The unused stage select was run in the emulator.

Pad routine: bank 7 $D8EC. Held: `$38` and `$39`, together in `$3C`. New: `$3A` and `$3B`, together in `$3D`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Unused: stage select

Bank 7 $F4EA shows the screen, $F539 changes the stage `$61` (0 to 5) with Up and Down, and Start goes to $DE1C, the start of the game. The code before it ends with `jmp $F6B5` (the title) at $F4E7, and nothing else in the program goes to $F4EA.

Seen in MesenCE (1 January 2027): with the jump at $F4E7 changed to $F4EA in the memory of the emulator, the screen came, Up twice made HISTORY 3, and Start began a stage that looks different from the normal first one.

### The other button tests

The title (Select, Start), the choice of the game (Up, Down, Select, Start), the pause ($E101), leaving the record list and the end of a timed game (Select, $E0C7). Flying and shooting take both controllers together. Reset looks at no buttons.

The American version, [Starship Hector](../../usa/p-t/starship-hector.md), has the same button tests and the same unused screen at $F328.
