# Othello (U)

Othello (USA).nes

- MD5: 1e217e1d6a886835cf16456ee2ebe10a
- SHA1: 8d81ec749bdf987841c944e7e4c9465a252579f0
- SHA256: 583b601310d6b9bc5ef18969118991f763d17a9a6e2d78047018f31d6cb7cc91

## Secrets

### Hidden board editor

Build your own position and play on from there. You need two controllers.

1. Choose BLACK, WHITE or MANUAL and go on to the last menu, the one with the time limit. Do not hold Select in the first menu.
2. On **controller 1** hold **B + Select**. On **controller 2** hold **A + Right**.
3. Press **A** on controller 1 and keep all five buttons held until the game board appears. **Start** must not be held.
4. The board is empty and has a cursor. The **D-pad** moves it, **A** puts a disc of one colour and **B** one of the other.
5. **Start** begins the game from your position.

Confirmed: tried in the emulator.

### Slot game after a two-player game

A last chance for the one who is behind.

1. Play a game for two players (MANUAL) to the end.
2. The game says GAME END, PUSH START BUTTON. Do not press Start: the discs must not be counted yet. Hold **Select** on controller 1 and press **A** on controller 1 or 2.
3. SLOT GAME appears. Each player gets one turn; the one who pressed A goes first. **B** stops the reels, which choose the colour of a disc and its square.
4. Then the discs are counted, so the winner can change.

Confirmed in the emulator up to the reels. The end of it comes from reading the code.

### A fifth level

Not a button code: if you beat the highest level (4), the next game is played at level 5, which is not in the menu. Beating that shows an ending.

Not tried yet: this comes from reading the game's code.

## Technical details

Mapper 0, 2x16K PRG, 1x8K CHR. NMI $D6B4, RESET $8000, IRQ $804E.

Status: **from code; checked in MesenCE in December 2026.**

Buttons: `$06`/`$07` held, `$08`/`$09` new. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

- Board editor: bank 0 $869A, `$06` = $E0 and `$07` = $81 about 20 frames after the time menu is confirmed. It clears `$0101`; $81FE then calls $9755 instead of putting the four starting discs. With `$0101` = 0 the computer also uses no opening book and there is no congratulation after a win.
- Slot game after a game: $8A3C, $8B67.
- Level 5: `$0122` = 5.
- SLOT mode: the menu part of the Japanese version is still there ($844B, $8475, `$0103`), but the branch to the game was removed: the loop $822C-$823F has no caller. Here it only starts an ordinary game for two without the time menu.

Seen in MesenCE: the editor opened with an empty board and a cursor.

Seen in MesenCE (31 December 2026): the slot game. A game for two players was ended quickly with the board editor (one disc). With Select + A at GAME END, PUSH START BUTTON the reels appeared (for example "E" and "7", a square of the board) with PUSH 'B'.
