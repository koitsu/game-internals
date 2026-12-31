# Palamedes (J)

Palamedes (Japan).nes

- MD5: 8e322c84bb4a97a0a35faeb29bbe4f74
- SHA1: 3686d20e72a08c7d131a64af93442aa379bf34be
- SHA256: dc147607bfc0aabe1925772877e61a86274f469a2302f8dd43b1acb1dfbb33d3

## Secrets

### Sound test

1. Wait for the title screen.
2. Hold **A** and **B** on **controller 2**.
3. While you hold them, press **Start** on controller 1. The SOUND TEST opens.
4. **Up** and **Down** choose a tune. **A** or **Start** plays it, **B** stops it. Choose EXIT to go back to the title.

Confirmed: tried in the emulator.

### Demo test (see the ending)

This shows the little scenes after a stage and the ending.

1. Wait for the title screen.
2. Hold **A** and **Right** on **controller 2**.
3. While you hold them, press **Start** on controller 1. The DEMO TEST opens.
4. Choose STAGE CLEAR 1, 2 or 3, LEVEL CLEAR or ENDING and press **A** or **Start**. EXIT goes back.

Confirmed: tried in the emulator.

LEVEL SELECT is an ordinary menu of the game, not a secret. The [American version](../../usa/p-t/palamedes.md) has the same two tests.

## Technical details

Mapper 1, 2x16K PRG, 4x8K CHR. NMI $C055, RESET $BFD0, IRQ $C0C1.

Status: **from code, not yet run.** The parts at the end were read in the code; the rest of the game was only scanned automatically.

Pad routine: the controllers are read at bank 1 $C203. Buttons in `$04`, `$06`, `$07`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

Correction: this was the result of the script only. A secret was found later by reading the code; see the end of this file.

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words in the program

These words were found as text: LEVEL SELECT, SOUND TEST. They can be part of an ordinary menu; no button code that leads to them was found.

### Secrets: sound test and demo test

When Start is pressed on the title, bank 1 $C933 looks at the buttons held on controller 2 (`$07`):

- `and #C0; cmp #C0` (A+B): `$48` = $1D, sound test. Screen program $CC41, controls $AB47, text $42 at $AA86.
- $C940, `and #81; cmp #81` (A+Right): `$48` = $1E, demo test. Screen program $CC44, controls $AB9C, text $43 at $AAE1.

State table: $C8C9. LEVEL SELECT is text $18 (bank 0 $A8BF) of the ordinary menu.

To test: watch `$48` for $1D and $1E.

Seen in MesenCE (26 December 2026): SOUND TEST with BGM 1 to 3, GAME OVER, WIN, MENU, VICTORY and EXIT opened; `$48` = $1D.

Seen in MesenCE (26 December 2026): DEMO TEST (`$48` = $1E) opened; the line ENDING played a scene with two people on a stage and an audience.
