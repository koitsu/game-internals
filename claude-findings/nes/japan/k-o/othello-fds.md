# Othello (J) (disk)

Othello (Japan) (DV 2).fds

- MD5: fced232e14f91e740794e106aef8e324
- SHA1: ad4217f2e2292e5dd56ffae804e86f49301c0f60
- SHA256: 9b5f7a6356d6f2d3acc682d51d44bfdbd02e9eb0e34b2c8080afacbc2c51d499

Othello (Japan) (DV 3, 5) (Disk Writer).fds

- MD5: 78e7560f0c34cd1e4d66e3bafa634192
- SHA1: 335d7571fbdf63f6daf2a731489b287da8642eea
- SHA256: a6084406c132cb3d4edc16b3c2d64d730f0a1c36f791a6a5d9da076f402b0102

## Secrets

### Hidden board editor

Build your own position and play on from there. You need two controllers.

1. Choose BLACK, WHITE or MANUAL and go on to the last menu, the one with the time limit. Do not hold Select in the first menu.
2. On **controller 1** hold **B + Select**. On **controller 2** hold **A + Right**.
3. Press **A** on controller 1 and keep all five buttons held until the game board appears. **Start** must not be held.
4. The board is empty and has a cursor. The **D-pad** moves it, **A** puts a disc of one colour and **B** one of the other.
5. **Start** begins the game from your position.

Confirmed: tried in the emulator with the version DV 3, 5.

### SLOT mode

A game of luck for two players. It is not in the menu.

1. In the first menu (BLACK, WHITE, MANUAL) hold **Select** and press **A** or **Start**. The word SLOT appears.
2. The two players take turns. **B** stops the reels, and a disc is put on the square that they show.

If you hold **Select** and press **B** instead of A, one light runs over the whole board.

Not tried yet: this comes from reading the game's code. The menu was tried in the cartridge version.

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

Famicom Disk System image, 1 side. No mapper.

Status: **from code; the board editor and the slot game after a game confirmed in MesenCE (DV 3, 5).**

Buttons: `$06`/`$07` held, `$08`/`$09` new. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

- Board editor: file 2 $7626 (DV 2) or $7630 (DV 3, 5); the flag is `$6009` instead of `$0101`. The empty board is drawn at $8776 (DV 2) or $8787 (DV 3, 5).
- SLOT mode: $73D3, $73FE, flag `$600B`, branch at $7185.
- Slot game after a game: $7A10, $7B3D (DV 3, 5). In DV 2 this place was not read; it is assumed to be the same.

### Seen in MesenCE

Seen in MesenCE (31 December 2026): the slot game. A game for two players was ended quickly with the board editor (one disc). With Select + A at GAME END, PUSH START BUTTON the reels appeared (for example "E" and "7", a square of the board) with PUSH 'B'.
