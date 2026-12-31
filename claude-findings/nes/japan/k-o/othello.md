# Othello (J)

Othello (Japan).nes

- MD5: 1f47e4b13c8a8b4c0b0a7065dcacf44d
- SHA1: 2717989f03dce50e318e740e58eef88dc5743c07
- SHA256: 0ab269862e2063651a7b39460cea06bc21453418b92b157fd31c900105b2e625

## Secrets

### Hidden board editor

Build your own position and play on from there. You need two controllers.

1. Choose BLACK, WHITE or MANUAL and go on to the last menu, the one with the time limit. Do not hold Select in the first menu.
2. On **controller 1** hold **B + Select**. On **controller 2** hold **A + Right**.
3. Press **A** on controller 1 and keep all five buttons held until the game board appears. **Start** must not be held.
4. The board is empty and has a cursor. The **D-pad** moves it, **A** puts a disc of one colour and **B** one of the other.
5. **Start** begins the game from your position.

Confirmed: tried in the emulator. (That the buttons are accepted was tried here; the empty board was seen in the American version, which has the same code.)

### SLOT mode

A game of luck for two players. It is not in the menu.

1. In the first menu (BLACK, WHITE, MANUAL) hold **Select** and press **A** or **Start**. The word SLOT appears.
2. The two players take turns. **B** stops the reels, and a disc is put on the square that they show.

If you hold **Select** and press **B** instead of A, one light runs over the whole board.

Confirmed: the word SLOT appeared in the emulator. How the game goes on comes from reading the code.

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

Mapper 185, 2x16K PRG, 1x8K CHR. NMI $D23D, RESET $8000, IRQ $805E.

Status: **from code; checked in MesenCE in December 2026.**

Buttons: `$06`/`$07` held, `$08`/`$09` new. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

- Board editor: bank 0 $8633, `$06` = $E0 and `$07` = $81, clears `$0101`; the empty board is drawn at $96F8.
- SLOT mode: $83EB tests Select in `$06`, $8415 stores 1 (A, Start) or 2 (B) in `$0103`; the game loop is chosen at $81B1. It ends when the board is full, one colour is gone, or after 160 turns.
- Slot game after a game: $89F8, $8B1E.
- Level 5: `$0122` = 5. The last screen shows a hint "PUSH 'A' AND 'B' BUTTON TO START NEW GAME" when Start is pressed ($A72D).

Seen in MesenCE: `$0101` became 0 with the editor buttons, and the menu showed SLOT.

Seen in MesenCE (31 December 2026): the slot game. A game for two players was ended quickly with the board editor (one disc). With Select + A at GAME END, PUSH START BUTTON the reels appeared (for example "E" and "7", a square of the board) with PUSH 'B'. After Start, when the winner is shown, Select + A did nothing.
