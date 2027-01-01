# Jeopardy! (U)

Jeopardy! (USA) (Rev 1).nes

- MD5: 1f8e45933144a6e258faf689e276ac71
- SHA1: 88dcee4a1fbc31ede1b3208de89e115a6acdc97b
- SHA256: 7bb325ada2e65455cc001e5019fdf0646f19035ab37ea6d8d7544cee469de38f

Jeopardy! (USA).nes

- MD5: a5148216874adfbe239b9233a0c9abd8
- SHA1: 40df1eb31448ef065ca517acf8c004f38d1e6dba
- SHA256: b1f96523eeb52ff53bc8cc66e4c4c8344acd8799d8d3b178d4ec3f482473c3c5

## Secrets

None found. The button tests of the whole game were read in the code. Nothing was tried in the emulator.

## Technical details

Mapper 7, 8x16K PRG, no CHR ROM. NMI $FEAB, RESET $FF94, IRQ $FEBA.

Status: **read in the code; no secret found.** Every use of the button variables that the tools find, Reset and the names or passwords were read in the code; the rest of the game (enemies, levels) was not read line by line. Nothing was run.

Pad routine: the controllers are read at bank 0 $8F78. Buttons in `$1A`, `$19`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The word that the script found is only a mark in the RAM: with it the game sees after Reset that it was already running.

The three Jeopardy! games for the NES use the same program for the buttons. Only ordinary uses were found: the loop of the title, the menus and the automatic repeat of a held button.
