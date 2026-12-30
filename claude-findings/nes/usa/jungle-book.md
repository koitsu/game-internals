# The Jungle Book (U)

Jungle Book, The (USA).nes

- MD5: a41e90140349c06b8d57c5e7b0320fb1
- SHA1: 4606ba90a6bd026b13ac70ab2885ee047e9db868
- SHA256: 26072022a09d4c98b89fe958e06322d9cb72974c9dbdd5cbd941d28843359ce4

## Secrets

### Cheat menu

1. On the title screen press **Select** for the options and go down to MUSIC/EFFECTS TEST. **Left** and **Right** change the number, **A** plays it.
2. Play these sounds in this order: **40, 30, 20, 19, 18, 17, 16, 15**. The cheat menu opens at once.
3. **Up** and **Down** choose a line, **Select** switches it on or off:
   - SOLID BOTTOM MODE (you do not fall out of the level)
   - NO ENERGY LOSS
   - INFINITE LIVES
   - INFINITE TIME
   - SINGLE GEM MODE
   - FORCE BONUS LEVEL
4. **Left** and **Right** choose the level. **Start** begins the game.

After that you can open the menu again on the title screen: hold **A** and **B** and press **Select**.

Confirmed: tried in the emulator. What SOLID BOTTOM MODE does is guessed from its name.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $EEF3, RESET $EFF5, IRQ $EEE5.

Status: **from code, not yet run.** The parts at the end were read in the code; the rest of the game was only scanned automatically.

Pad routine: the controllers are read at bank 7 $EFCA. Buttons in `$03CC`, `$03CD`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Hidden cheat screen

Bank 6 $B9C0 has the texts of a hidden screen: **JUNGLE BOOK CHEAT STATUS** and SOLID BOTTOM MODE with "O" for on. It is the makers' cheat menu. No button combination that leads to it was found by the scan. The way to it is the open question for this game.

### Words in the program

These words were found as text: CHEAT. They can be part of an ordinary menu; see above.

### Words compared with memory

Most of these are marks that show if the memory survived a reset (kept high score) or belongs to this game:

- bank 7 $F066: "EUROCOMx"

### How the cheat screen is opened

Correction: the way to the screen is known now, and the open question above is answered.

- The sound line of the title menu is `$0341` (0 to 41). Each time a sound is played, bank 7 $FF26 (called at bank 2 $883B) compares it with the table $FF4E `1D 13 09 08 07 06 05 04 FF` (number minus 11). `$0388` is the position.
- When it is complete, `$031E` = 1 and bank 2 $817B goes to $8917; $892A draws the text of bank 6 $B9C0.
- With `$031E` = 1, A+B held (`$03DB`, `$03DA`) and a new Select (`$03D3`) on the title opens it again.
- The switches are in `$0317` (masks bank 2 $8A78 `80 40 20 10 08 04`), the level in `$035D` (0 to 17; 11 is skipped).

To test: watch `$0388`, `$031E` and `$0317`.

Seen in MesenCE (26 December 2026): the eight sounds were played on the line MUSIC/EFFECTS TEST; `$0388` went up to 7 and the last sound opened JUNGLE BOOK CHEAT STATUS (`$031E` = 1), with the six lines OFF and LEVEL : JUNGLE BY DAY. The effect of the lines was not tried.
