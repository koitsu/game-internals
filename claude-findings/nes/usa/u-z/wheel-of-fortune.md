# Wheel of Fortune (U)

Wheel of Fortune (USA) (Rev 1).nes

- MD5: 817c30978f72db7cc7fe981e6feaf7a8
- SHA1: 64d3d6334f38c8b10e819fcfb874ca9dce13b5d3
- SHA256: 62961a3e62115b4a9d1006c442566025599d3dc944504f6164cedb6975c14256

Wheel of Fortune (USA).nes

- MD5: cd7ae36b41cdf1ae6274c4172d782374
- SHA1: 62b659203d3f08f91ec3c69634ed27f437423ab3
- SHA256: 9d861e03be1f19a16adecdc72213a135e4d3e5742fe052c1e4551908a5d0595a

## Secrets

None found. The button tests of the whole game were read in the code. Nothing was tried in the emulator.

## Technical details

Mapper 7, 8x16K PRG, no CHR ROM. NMI $FC43, RESET $FF90, IRQ $FC59.

Status: **read in the code; no secret found.** Every use of the button variables that the tools find, Reset and the names or passwords were read in the code; the rest of the game (enemies, levels) was not read line by line. Nothing was run.

Pad routine: the controllers are read at bank 0 $886F. Buttons in `$21`, `$20`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The word that the script found is only a mark in the RAM: with it the game sees after Reset that it was already running.

The three Wheel of Fortune games for the NES use the same program for the buttons: about ten tests of single buttons for the title, the menus and the turns of the players.
