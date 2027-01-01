# Vegas Dream (U)

Vegas Dream (USA).nes

- MD5: 7255fc9db3a8f66b6625eb74fd0e1ce5
- SHA1: 4a0362c56711b6b78cb10ed2a149dbe13cc891eb
- SHA256: 867a9862dbcc3529c023554a491b392e7efb67fee1ea7d72eb93f3b4e6453e26

## Secrets

### Test screens

1. Begin a game and go on until the casino screen **GAME SELECT** with the four cards Black Jack, Roulette, Slot machine and Keno.
2. There press **Up, Down, Right, Left, Up, Down, Right, Left, A, B, A, B, B**. These must be the first buttons you press on this screen. A sound tells you that it worked.
3. Go to a card with **Left** or **Right**.
4. Hold **A** and press **Start**:
   - **Keno**: SOUND TEST. **Up** and **Down** change the number, **A** plays, **B** stops.
   - **Slot machine**: FACE TEST, shows the people of the game.
   - **Roulette**: a slot machine with rows of zeros, probably a test of the machine.
   - **Black Jack**: a picture of a man and a woman at a swimming pool, with text. It is probably an ending.
5. Or hold **A and B** and press **Start**: MESSAGE test, shows the texts of the game in English or Japanese.

No way back was found; press Reset to leave.

Confirmed: tried in the emulator. The Japanese version, [Viva! Las Vegas](../../japan/u-z/viva-las-vegas.md), has another code.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C401, RESET $FF00, IRQ $C4B4.

Status: **read in the code; tests in MesenCE are noted below.** All places that look at the buttons were read.

Pad routine: the controllers are read at bank 7 $C537. `$9B` = held buttons of both controllers together, `$9C` = new.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

Correction: this was the result of the script only. A secret was found later by reading the code; see the end of this file.

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words in the program

These words were found as text: SOUND TEST. They can be part of an ordinary menu; no button code that leads to them was found.

### Secret: title code

Bank 7 $C1C0-$C201 writes the first 13 presses (all buttons except Start) to `$0130` and compares them with $C1F5. `$C8` counts them; sound $36 confirms. After that, Start with A held (`$9B`) starts mode `$4F` = 7, 8, $0A or $0B by the menu line `$A6`; with A+B held mode $0C (jump table $C282). Sound test: $DA3B, numbers 0 to $49.

To test: watch `$C8` = $0D, then `$4F`.

Seen in MesenCE (26 December 2026): The code does not belong to the title screen, as this file said before, but to the casino screen GAME SELECT (`$4F` = 3; bank 7 $C134 is its start). For the test that screen was opened by writing 3 to `$4F`; the code and the choices were then typed with the controller. `$C8` = $0D, and `$4F` became $0B (SOUND TEST), $0A (FACE TEST), 8 (slot machine), 7 (swimming pool) and $0C (MESSAGE). The list at $C1F5 is 08 04 01 02 08 04 01 02 80 40 80 40 40, so Right comes before Left; this file had them the wrong way round.

Read again on 31 December 2026: the other places with `$9B` and `$9C` are the menus, the names and the four games, each for one button. The words EPIC/SONY RECORDS at bank 7 $CD69 are only the mark that shows if the saved games are still good. Reset looks at no buttons.
