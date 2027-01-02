# Soreike! Anpanman - Minna de Hiking Game! (J)

Soreike! Anpanman - Minna de Hiking Game! (Japan).nes

- MD5: 0e6ef0120c2a908a164134358dfda4e0
- SHA1: f3643b64674bfeff327cf529d37f0f10e591d106
- SHA256: ade4b0de03d241043c96921de22f5fda36a002f3cafd7de07bfa1016ba3b3109

## Secrets

### Hidden sound test

1. Hold **Select** and switch the game on. Keep holding until the first picture has appeared completely, then let go. The story does not begin.
2. **Left and Right** change the number of the sound. The screen does not show it; you begin at 0.
3. **A** plays it and **B** stops it.

Only Reset leads out of it. Do not go below 0: the game does not check the number.

Confirmed: tried in the emulator. Without Select the story begins as always.

### The "Congratulations!" picture and all small games in a row

1. On the title, choose the third line, サブ・ゲーム (sub game).
2. Hold **Select** and press **Start** or **A**.
3. A picture appears with everybody from the game and CONGRATULATIONS! in moving colours. You do not have to win anything for it.
4. Press A, or wait. Then the small games come, one after the other, without the menu where you choose them. The first is the one with the cards.

Confirmed: tried in the emulator with A, up to the first game. Without Select the normal menu of the small games comes, and with Select on the second line the normal password page. The order of the later games is from the code only.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $F4DC, RESET $FE00, IRQ $FED3.

Status: **read in the code and tried in MesenCE;** every use of the button variables that the tools find was read in the code; the rest of the game was not read line by line.

Pad routine: the controllers are read at bank 7 $F615. New buttons in `$38`, held ones in `$30`, from both controllers and the one in the expansion port together. `$13` and `$14` are the same with A and B only.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### The sound test

Reset goes to bank 0 $AE01, the opening. When its first picture has faded in, $AE55 looks at the held Select: with it, it jumps to $B87B. That is a loop without an end: A plays the sound `$58` ($FE9D), B calls $FE8D (silence), Left and Right change `$58`. Nothing else jumps there.

### The small games in a row

Bank 0 $B0C8 is the title menu, `$20` = the line. A, B or Start choose. For line 2, $B10E looks at the held Select: with it, it calls $BCD9 (the picture; it waits for A or B or about 17 seconds) and then $8000, $8612, $8F7B, $95A3, $9A94, $AA89 and $A29F, and goes on at $B12C, the normal menu. $8F7B, $8000 and $8612 are the three small games of that menu (table at $B1AF). The others are called in the main game from bank 7 (around $D3F4, $D79E and the table at $D4CE).

Seen in MesenCE (1 January 2027): with Select held from the start, $B87B ran and $AE5E did not; three times Right made `$58` 3, and A played sound 3. In the control $AE5E ran and $B87B did not. With Select on line 2, $B114 and $BCD9 ran and the picture was there, then the card game. In the controls (no Select, or line 1 with Select) neither ran.
