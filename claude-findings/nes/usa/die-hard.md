# Die Hard (U)

Die Hard (USA).nes

- MD5: 34f66e6a463780fc7f24f4451ae9493e
- SHA1: 4bf2b91e90d6358c1839ac8bd394609e5f10d4cc
- SHA256: 30c2aeb97434f05aa58488da412ca1cc33ebd3a72354d3d76765e1e461834bad

## Secrets

### Continue after GAME OVER

You can go on after you lose, with full life. You can do this two times in one game.

1. Lose the game and wait for the GAME OVER picture with the text.
2. Hold **A**, **B** and **Down**.
3. While you hold them, press **Start**. All four buttons must be down together, and no others.
4. A new screen says CONTINUE and NEW GAME and counts down from 9. Press **Start** on CONTINUE.

If you press only Start in step 3, the game goes back to the title and never tells you that you could continue.
It does not work when six or more of the locks have been opened.

Confirmed in the emulator. (The defeat was set there by hand.)

### Look at the story pictures

The game shows its story pictures one after another before it starts.

1. On the screen with BEGINNER and ADVANCED, hold **Select**, **Up** and **Left**. The arrow jumps to ADVANCED; that is normal.
2. Keep holding them and tap **Start** very quickly. Start must be up again after about 1/20 of a second, so it can take a few tries.
3. Keep holding Select, Up and Left until the first picture appears.

The pictures change, but the text below them can stay the same. After the pictures the game starts as usual.

Confirmed in the emulator.

### Make the clock run fast

The locks of the vault open much faster while you hold the buttons. This only makes the game harder.

1. During the game press **Start** for the status screen.
2. Hold **A**, **B** and **Select**. Time runs quickly while you hold them.
3. Press **Start** to go back. The lock number at the bottom right can be higher now.

Confirmed in the emulator.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C207, RESET $C000, IRQ $C2E4.

Status: **three secrets found by reading the code.** All were tried in the emulator.

Pad routine: the controllers are read at bank 7 $C630. Buttons in `$71`, `$28`, `$50`, `$72`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

`$71` holds the newly pressed buttons and `$72` the held ones.

- **Continue:** bank 4 $87AF runs on the game over screen (`$049A` = `$0F`). When Down is held, `$72` must be exactly `$D4` (A+B+Start+Down), and then `$40` = 1. Otherwise `$71` is cleared, so Start does nothing.
  Bank 6 $B905: if `$AD` (locks) is 6 or less, `$40` is not 0 and `$0784` (continues left, 2 at the start of a game) is not 0, picture `$0A` with menu `$2D` is shown. Continuing lowers `$0784` and sets the life `$AC` to `$10`.
- **Pictures:** bank 5 $97B8 waits one frame after the difficulty menu and compares `$72` with `$2A` (Select+Up+Left). If equal, it shows pictures 0 to 15, 21 and 22 with text 8. If not, $CF = 1 and the game starts.
- **Clock:** bank 4 $8079, status screen: while `$72` = `$E0` (A+B+Select), it calls the clock routine $F1BC once more per frame. The clock is `$AF`, `$B0`; the lock number is `$AD`.
  Bank 2 $A3BE has the same test on the screen that shows the floor and the time. There the screen stays, and the clock runs, for as long as the buttons are held (from code only).

Seen in MesenCE (26 December 2026): the continue screen (CONTINUE x2) after `$AC` = 0 and `$049A` = `$0F` were set by hand, and the game going on with `$AC` = `$10` and `$0784` = 1. With Start alone the title came back. The pictures, with Start down for 1, 2 and 3 frames; with a longer press `$72` was `$3A` and they did not come. The clock, L1 to L2 in 300 frames; without the buttons it stood still.
