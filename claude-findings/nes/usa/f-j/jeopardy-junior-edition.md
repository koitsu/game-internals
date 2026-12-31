# Jeopardy! Junior Edition (U)

Jeopardy! Junior Edition (USA).nes

- MD5: e8b036f2612287ca05913537eff513c2
- SHA1: 5b4a9d5f3f125740d7bbd582e54dc55714576289
- SHA256: bcb9efdd66169e3c986867c89dbec76e67d211f5f6b7b11c8d953c0957c4a389

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 7, 8x16K PRG, no CHR ROM. NMI $E4B1, RESET $FF94, IRQ $E4C0.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 0 $9014. Buttons in `$1A`, `$19`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The word that the script found is only a mark in the RAM: with it the game sees after Reset that it was already running.
