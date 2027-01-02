# Sansuu 3 Nen - Keisan Game (J)

Sansuu 3 Nen - Keisan Game (Japan).nes

- MD5: c445c214796045ad0953fc6de530d48f
- SHA1: 41f39803504e53349a0e52e46f343365f840a276
- SHA256: a730b723bf33bb797a66fb2acabd657d399422150ce98f8b4c4f52d91f1ae6e6

## Secrets

### Give up and go back to the menu

During a round, hold **Select** and press **Start**. Instead of a pause, the round ends and the first menu comes back. Your score is kept as the last one of this game.

The round must have begun: after the picture appears, the game waits for your first button.

Confirmed: tried in the emulator. Start alone pauses, and Start again goes on. That the score is kept is from the code only.

## Technical details

Mapper 185, 2x16K PRG, 1x8K CHR. NMI $8755, RESET $8000, IRQ $805E.

Status: **read in the code and tried in MesenCE;** every use of the button variables that the tools find was read in the code; the rest of the game was not read line by line.

Pad routine: the controllers are read at bank 0 $8A0E. Held buttons in `$06` (controller 1) and `$07`, new ones in `$08` and `$09`; `$6D` is the copy for the player whose turn it is. The new ones also go as letters into a list at `$0400`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

Bank 0 $86DE runs in each of the four games. If the letter for Start comes and `$C3` is 0, it looks at the held Select on controller 1 ($86F8). With Select, $8719 copies the ten digits of the score to the place of this game and $872F restarts the menu at $8076. `$C3` is 1 while the game shows its own demo: there Start always goes back.

The other tests are the menus and the movements in the games.

Seen in MesenCE (1 January 2027): $8719 ran once and the menu was there again. With Start alone it did not run.
