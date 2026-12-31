# Viva! Las Vegas (J)

Viva! Las Vegas (Japan).nes

- MD5: 7c79410e33e2d32ff7c58ae2fd0a5af0
- SHA1: 584806a24fd0aa31e2f3b6ec41ae7f509cfa8165
- SHA256: 11d5188ac8bff41ed7313f56c3b359c97822329a9743d341d170400b7f0d89b4

## Secrets

### Test screens

1. Begin a game and go on until the casino screen **GAME SELECT** with the four cards Black Jack, Roulette, Slot machine and Keno.
2. There press **B, A, A, B, A, A, B, A, A, A, B, A, B**. These must be the first buttons you press on this screen. A sound tells you that it worked.
3. Go to a card with **Left** or **Right**.
4. Hold **A** and press **Start**:
   - **Keno**: SOUND TEST. **Up** and **Down** change the number, **A** plays, **B** stops.
   - **Slot machine**: FACE TEST, shows the people of the game.
   - **Roulette**: a slot machine with rows of zeros, probably a test of the machine.
   - **Black Jack**: a picture of a man and a woman at a swimming pool, with text. It is probably an ending.
5. Or hold **A and B** and press **Start**: MESSAGE test, shows the texts of the game in English or Japanese.

No way back was found; press Reset to leave.

Confirmed: tried in the emulator. The American version, [Vegas Dream](../../usa/u-z/vegas-dream.md), has another code.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C3FE, RESET $FF00, IRQ $C4B1.

Status: **from code, not yet run.** The parts at the end were read in the code; the rest of the game was only scanned automatically.

Pad routine: the controllers are read at bank 7 $C534. Buttons in `$02`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

Correction: this was the result of the script only. A secret was found later by reading the code; see the end of this file.

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words in the program

These words were found as text: SOUND TEST. They can be part of an ordinary menu; no button code that leads to them was found.

### Secret: title code

The same program as in the American version. The table is at bank 7 $C1F2 `40 80 80 40 80 80 40 80 80 80 40 80 40`, the first 13 presses are in `$0130`, `$C8` counts them. After that, Start with A held (`$9B`) starts mode `$4F` = 7, 8, $0A or $0B by the menu line `$A6`; with A+B held mode $0C (jump table $C27F).

To test: watch `$C8` = $0D, then `$4F`.

Seen in MesenCE (26 December 2026): The code does not belong to the title screen, as this file said before, but to the casino screen GAME SELECT (`$4F` = 3; bank 7 $C134 is its start). For the test that screen was opened by writing 3 to `$4F`; the code and the choices were then typed with the controller. `$C8` = $0D, and `$4F` became $0B (SOUND TEST), $0A (FACE TEST), 8 (slot machine), 7 (swimming pool) and $0C (MESSAGE).
