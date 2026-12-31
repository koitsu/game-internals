# Family Trainer 5 - Meiro Daisakusen (J)

Family Trainer 5 - Meiro Daisakusen (Japan).nes

- MD5: 6415d4fc07e68a3605dd37c2d72c59bf
- SHA1: 2ed7d9b26d159e14173913a75cc536097b741019
- SHA256: 4a6fd99d7c011da60da7bd1db9ea57cc66115a72456c6348e9c37ddd954c6332

## Secrets

### The magic sentence

The game asks for a password that is one long sentence:

**THE BURIED GLITTERY PYRAMID.**

You get it letter by letter. On the password screen where you start the game, the number of letters that you type from the beginning of the sentence decides the stage: 1 letter for stage 1, 2 letters for stage 2 and so on (spaces do not count as a stage of their own). In another place the game wants the whole sentence, with the full stop.

Not tried yet: this comes from reading the game's code. Where the second place is was not found out; it is probably the end of the game.

## Technical details

Mapper 70, 8x16K PRG, 16x8K CHR. NMI $D0A1, RESET $CF31, IRQ $FFF0.

Status: **read in the code.** Nothing was run.

Pad routine: the controllers are read at bank 7 $CAA9. Buttons in `$0311`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

- The sentence is at bank 0 $9151, 28 characters (A = 50, space = 6C, full stop = 6A). What was typed is at `$054E`, its length in `$BA`.
- $916D: every typed character must be the same as in the sentence; then `$3E` (the stage) = the length, corrected for the spaces.
- $9118: the length must be 28 and all characters right; then `$C2` + 1.
