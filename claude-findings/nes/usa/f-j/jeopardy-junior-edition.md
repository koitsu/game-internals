# Jeopardy! Junior Edition (U)

Jeopardy! Junior Edition (USA).nes

- MD5: e8b036f2612287ca05913537eff513c2
- SHA1: 5b4a9d5f3f125740d7bbd582e54dc55714576289
- SHA256: bcb9efdd66169e3c986867c89dbec76e67d211f5f6b7b11c8d953c0957c4a389

## Secrets

None found. The button tests of the whole game were read in the code. Nothing was tried in the emulator.

## Technical details

Mapper 7, 8x16K PRG, no CHR ROM. NMI $E4B1, RESET $FF94, IRQ $E4C0.

Status: **read in the code; no secret found.** Every use of the button variables that the tools find, Reset and the names or passwords were read in the code; the rest of the game (enemies, levels) was not read line by line. Nothing was run.

Pad routine: the controllers are read at bank 0 $9014. Buttons in `$1A`, `$19`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The word that the script found is only a mark in the RAM: with it the game sees after Reset that it was already running.

The three Jeopardy! games for the NES use the same program for the buttons. Only ordinary uses were found: the loop of the title, the menus and the automatic repeat of a held button.
