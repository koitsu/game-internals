# Space Harrier (J)

Space Harrier (Japan).nes

- MD5: c3711c1beb2fb0a4775ad2a1a680afa7
- SHA1: 9d57a43070d80a8e99dedb4811a9fe9213ea7a11
- SHA256: d9ab501fe8e39858076c5721e718a18dd9a37f547a0ebdcdc9287da2a7c4b79a

## Secrets

### Sound test

1. On the title screen press **Start** once, so that the menu appears.
2. Press **Right, Left, Down, Up**. SOUND TEST opens.
3. **Up** and **Down** choose, **A** or **B** plays. EXIT leaves.

A wrong press does no harm.

Confirmed: tried in the emulator.

### Continue after game over

1. When you lose your last life, GAME OVER is shown for about 13 seconds. Do not press A or B in this time.
2. While it is shown, press **Right, Left, Down, Up**. You go on with 3 lives. This works two times in a game.
3. Or press **Up, Down, Left, Right**. This also works two times.
4. Or press **Down, Down, Up, Up**. This works as often as you like.

Confirmed: tried in the emulator. Each of the three codes gave 3 new lives. How often each one works comes from reading the code.

## Technical details

Mapper 1, 8x16K PRG, no CHR ROM. NMI $C098, RESET $FFD9, IRQ $C14E.

Status: **from code; tests in MesenCE are noted below.** The parts at the end were read in the code; the rest of the game was only scanned automatically.

Pad routine: the controllers are read at bank 7 $C262. Buttons in `$E5`, `$E7`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

Correction: this was the result of the script only. A secret was found later by reading the code; see the end of this file.

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words in the program

These words were found as text: SOUND TEST. They can be part of an ordinary menu; no button code that leads to them was found.

### Secrets: sound test and continue codes

- Title menu (`$35` = 1), bank 7 $FA63: table $FB4B `01 02 04 08`, position `$03D6`. When it is complete, bit 6 of `$63` is set and $E634 goes to state 8 ($E720), the sound test.
- Game over loop, bank 7 $EE79-$EEAE (only if bit 1 of `$6D` is set): tables $FB3C `01 02 04 08` (counter `$03D8`, two times), $FB41 `08 04 02 01` (counter `$03D9`, two times) and $FB46 `04 04 08 08` (no limit). Then bit 4 of `$63` is set and $EEC6 gives three lives (`$5F` = 3). A or B ends the loop.

To test: watch `$63`, `$03D6` and `$5F`.

Seen in MesenCE (26 December 2026): SOUND TEST with 15 lines opened. `$63` was 0 when read.

Seen in MesenCE (26 December 2026): the waiting time after game over (loop at $EE79) needs bit 1 of `$6D`. In stage 1 it was not set: GAME OVER came and the codes did nothing. With the bit set by hand Right, Left, Down, Up gave 3 lives and the game went on with a new score. The other two codes were not tried.

Seen in MesenCE (26 December 2026): corrected: the waiting time comes every time the last life is lost in the usual way. Bank 7 $F9DB sets bit 1 of `$6D` when `$5F` reaches 0. The earlier test had set `$5F` by hand and so jumped over this. This time all lives were lost in stage 1 without help: GAME OVER came, and the loop with the codes ran (32 x 25 = 800 frames long). Right, Left, Down, Up; Up, Down, Left, Right; and Down, Down, Up, Up each gave `$5F` = 3, and the game went on in stage 1 with a new score. Without a code `$5F` stayed 0.
