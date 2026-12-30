# Gun-Dec (J)

Gun-Dec (Japan).nes

- MD5: 34863b938f73b53459c2c397a09072bc
- SHA1: 2d7ebd2b1c04acbff859aef55b49798767a028d6
- SHA256: e53f4eec4cc1aa4e41869b16e68ee315f66b0d724096c7de112e9f03af1acb83

## Secrets

### Stage select

1. On controller 1 or controller 2, hold **A**.
2. Keep holding and switch the console on, or press **Reset**. Hold until the first picture appears, then let go.
3. From now on you can press at any time on controller 2:
   - **A**: the screen STAGE SELECT with the names of the stages (21A, 21B, ...). With controller 1 choose with **Up** and **Down**, start with **A**.
   - **B**: a second selection screen that shows only a number. With controller 1 choose with **Up** and **Down**, start with **A**.

On the first screen, **Left** and **Right** also play sounds.

Confirmed: tried in the emulator.

### Slow motion

1. Hold **A** while you switch on, as above.
2. Press **B** on controller 2 to get the screen with the number.
3. On controller 2, press **Right** to make the game slower and **Left** to make it faster again. You can press several times.
4. Start with **A** on controller 1.

Confirmed: tried in the emulator.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $E5A2, RESET $E39E, IRQ $E1DA.

Status: **scanned automatically; the part below that has its own section was then read by hand.** Nothing was run.

Pad routine: the controllers are read at bank 7 $D6FA. Buttons in `$05`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: test switch at power-on

The start-up code at bank 7 $E3EE reads the controllers once: `lda $05; ora $06; bpl; lda #$01; sta $93`. `$05` and `$06` are controllers 1 and 2, held; bit 80 is A. So `$93` = 1 if A is held on either controller.

$E4C2 is called in every round of the main loop ($E449): if bit 0 of `$93` is set, a new press of A on controller 2 (`$08`) sets the state `$90` to $0C, and B sets it to $0D.

- State $0C (bank 1 $BEA7): draws message 0 of group 1 at bank 4 $AA88 (STAGE SELECT) and the names of the stages. `$85` is the line (2 to $31). The table at $BF14 gives the state and the stage for each line.
- State $0D ($E4E6): `$92` is the stage number (0 to $15), A sets state $0B, the game.
- $E530 (state $0D, only with `$93`): Right on controller 2 does `sec; rol $036F`, Left does `lsr $036F`. The main loop waits as long as `$11 and $036F` is not 0, so each 1 bit halves the speed.

### Result of the automatic scan: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words in the program

These words were found as text: STAGE SELECT. They can be part of an ordinary menu; the scan found no button code that leads to them. See the section above, read by hand.

Seen in MesenCE (26 December 2026): STAGE SELECT with 21A opened; `$93` = 1, `$90` = $0C. A stage was not started from there.

Seen in MesenCE (26 December 2026): with A held at power-on, B on controller 2 opened the number screen (00, `$90` = $0D). A began the story, and there two presses of Right on controller 2 made `$036F` = 3, two presses of Left made it 0 again.
