# Wurm - Journey to the Center of the Earth! (U)

Wurm - Journey to the Center of the Earth! (USA).nes

- MD5: 3cfa999a5722485ed89f2bb977a1bec3
- SHA1: a5e46acf32bb280684147d7bb40c019491eed062
- SHA256: 296d49f9fba88f3abf721ac98f7879050ab3134c3786a35ce175ec2492209d35

## Secrets

### Sound test

1. Wait for the title screen.
2. Hold **A, B and Up** together on **controller 2**. SOUND TEST opens.
3. **Left** and **Right** change the number, **Select** changes between music and sound effects, **A** plays, **B** stops, **Start** goes back.

Confirmed: tried in the emulator.

### Stage select and a life that never ends

1. Wait for the title screen.
2. Hold **A, B and Up** on controller 1 and **A, B and Down** on controller 2, all at the same time. STAGE SELECT opens.
3. Press **B** to go to the next stage (1-1 to 5-5).
4. Press **Select** to switch TEST on. You still lose fuel, shield and life, but at zero you do not die.
5. Press **Start** to begin.

Confirmed: tried in the emulator, TEST in one of the stages with the vehicle. With TEST the game went on with no fuel and no shield. Without it GAME OVER came.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $EB5F, RESET $E000, IRQ $EF0A.

Status: **read in the code; tests in MesenCE are noted below.** All places that look at the buttons were read.

Pad routine: the controllers are read at bank 7 $EC8C. `$06` / `$07` = held buttons of controller 1 / 2, `$08` = new of controller 1.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

Correction: this was the result of the script only. A secret was found later by reading the code; see the end of this file.

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words in the program

These words were found as text: SOUND TEST, STAGE SELECT. They can be part of an ordinary menu; no button code that leads to them was found.

### Secrets on the title screen

Title: bank 7 $F536. Held buttons: `$06` controller 1, `$07` controller 2.

- $D2DC: `$07` = $C8: mode `$35` = $16, sound test.
- $F59A: `$06` = $C8 and `$07` = $C4: `$34` is set, stage select. B raises the stage `$D2` (20 stages), Select toggles `$B3`. `$B3` prevents damage at $C6FA.

To test: watch `$34`, `$D2`, `$B3` and `$35`.

Seen in MesenCE (26 December 2026): SOUND TEST with BGM and S E opened (`$35` = $17). With both pads STAGE SELECT 11 stood over the title; `$34` = $1E, `$D2` = 1. That you take no damage was not checked.

### What TEST really does

Correction: `$B3` does not prevent damage, as this file said before. Bank 7 $C6EB takes the damage from `$CA` (and the code before it takes fuel from `$C8` / `$C9`). Only when nothing is left, $C6FA looks at `$B3`: if it is not 0, the routine reports that you are still alive.

Seen in MesenCE (31 December 2026): fourth stage of the list, `$C8` = 16 and `$CA` = 3 set by hand. With TEST: both went to 0 ($C6F6 and $C6DA ran), the vehicle flew on and later picked up new shield. Control run without TEST: $C6FE ran and GAME OVER came.

Read again on 31 December 2026: the other places are menus and play. The five passwords at $D4AF (0000, 3196, 3569, 1719 and 1024) are the ordinary ones of the five parts of the story; every other number starts at the beginning. Reset looks at no buttons.
