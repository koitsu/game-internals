# Wheel of Fortune - Junior Edition (U)

Wheel of Fortune - Junior Edition (USA).nes

- MD5: 1d739541dd502a2becb5d9ae9042961e
- SHA1: aaf2397cf3d0080e89df096d2dc46a4e5f043f89
- SHA256: ea9fd35029afcf1444a670c20c2f23295ba3fa4b6c5a0f426da49b005c0095bb

## Secrets

None found. The button tests of the whole game were read in the code. Nothing was tried in the emulator.

## Technical details

Mapper 7, 8x16K PRG, no CHR ROM. NMI $FC48, RESET $FF90, IRQ $FC5E.

Status: **read in the code; no secret found.** Every use of the button variables that the tools find, Reset and the names or passwords were read in the code; the rest of the game (enemies, levels) was not read line by line. Nothing was run.

Pad routine: the controllers are read at bank 0 $879E. Buttons in `$21`, `$20`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The word that the script found is only a mark in the RAM: with it the game sees after Reset that it was already running.

The three Wheel of Fortune games for the NES use the same program for the buttons: about ten tests of single buttons for the title, the menus and the turns of the players.
