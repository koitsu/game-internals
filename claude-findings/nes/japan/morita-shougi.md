# Morita Shougi (J)

Morita Shougi (Japan).nes

- MD5: 14c6b68473ca30bb7371d4683f955891
- SHA1: 9cba3f9e5077c5216cefb57ac0915058683d0fd7
- SHA256: 364b687c0e7c82758b959680d0820fb8da61f0331c4f079d9d3ac82194754f3a

## Secrets

### Erase the saved game

Careful: this deletes a saved game.

1. On the title screen hold **A + B + Up**.
2. Press **Start** as well.

A sound plays, and the board is set up new. Without this code the last game is still there after Reset, with its moves and clocks.

Confirmed: tried in the emulator.

## Technical details

Mapper 1, 8x16K PRG, 1x8K CHR. NMI $FF10, RESET $FF2B, IRQ $FF2B.

Status: **from code; tests in MesenCE are noted below.** The part below was read in the code; the rest of the game was only scanned automatically.

Pad routine: the controllers are read at bank 0 $8DAD, bank 0 $8E45. Buttons in `$16`, `$15`, `$17`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Erase the saved game

On the title screen hold **A + B + Start + Up** (`$15` = $D8): bank 0 $8097 goes to $A644, and `$7F3A` in the save memory becomes $FF. It clears the saved game. Do not try it with a saved game you want to keep.

### Other places with more than one button

- bank 0 $8097: `lda 15; cmp #D8; beq 80B6; lda 14; and #10; bne 80C8; jsr 92A1; lda 0300` (A + B + Start + Up)

### Read again

The title loop at bank 0 $8097 needs `$15` to be exactly $D8 in one frame; so hold A + B + Up first and press Start last. At $80B6 `$7F3A` = $FF, sound 2, a short wait, then the game starts. Bank 1 $803D goes on with a saved game only when `$7F3A` = $80 and its checksum ($C2B9) is right. So the saved game is gone.

To test: with a saved game (`$7F3A` = $80) use the buttons on the title: `$7F3A` = $FF.

Seen in MesenCE (26 December 2026): the program ran $80B6 with the four buttons. There was no real saved game, so the loss itself was not seen.

Seen in MesenCE (26 December 2026): a game was begun and one move made (pawn to 5-6), then Reset. With Start alone the move, the clocks and the count "1" were there again. With A + B + Up held and then Start the board was in its first position, the clocks showed 0 and the count was 0. Afterwards `$7F3A` is $80 again, because the game marks the new, empty board as saved.
