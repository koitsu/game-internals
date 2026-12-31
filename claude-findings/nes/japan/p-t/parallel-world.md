# Parallel World (J)

Parallel World (Japan).nes

- MD5: 25e5bae892d5214df671ce3edbe2ab06
- SHA1: 58e0b0f6eddc49f83cda556b2c364bb02fbe8f76
- SHA256: 4102de3d2d5a070299cc77eeaadab31159e2943aeb8473f1f47e78fec816a4fc

## Secrets

### Picture passwords

The third line of the title menu opens a password screen with 4 rows of 4 pictures. Three special passwords do something else than the normal ones.

How to enter one: move with the **d-pad**. On each place press **A** to go to the next picture (**B** goes back). From an empty place, press **A** this many times:

- 1 = ═, 2 = ║, 3 = ╝, 4 = ╚, 5 = ╔, 6 = ╗, 7 = ╣, 8 = ╩, 9 = ╠, 10 = ╦, 11 = ╬

"0" below means: leave the place empty. Press **Start** when the picture is done.

#### Unlimited lives

The game starts at once, and you never lose a life.

- Row 1: 5, 6, 5, 6
- Row 2: 4, 0, 0, 3
- Row 3: 5, 0, 0, 6
- Row 4: 4, 3, 4, 3

#### Sound test

- Row 1: 5, 1, 1, 6
- Row 2: 9, 1, 1, 7
- Row 3: 2, 0, 0, 2
- Row 4: 3, 0, 0, 3

**Up** and **Down** choose the number (1 to 22), **B** plays, **A** stops. Press Reset to leave.

#### See the ending

- Row 1: 5, 1, 1, 6
- Row 2: 2, 5, 6, 2
- Row 3: 2, 0, 2, 2
- Row 4: 4, 1, 3, 2

Confirmed: tried in the emulator.

### Start in a later round

1. Open the password screen as above.
2. Press **B** on **controller 2**. Each press moves the start one round further, up to 9. Nothing on the screen tells you.
3. Enter a password and press **Start**.

Confirmed: tried in the emulator.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $E006, RESET $E009, IRQ $E00C.

Status: **from code, not yet run.** The parts at the end were read in the code; the rest of the game was only scanned automatically.

Pad routine: the controllers are read at bank 7 $E146. Buttons in `$F5`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

Correction: this was the result of the script only. A secret was found later by reading the code; see the end of this file.

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words in the program

These words were found as text: SOUND TEST. They can be part of an ordinary menu; no button code that leads to them was found.

### Secrets: three special passwords and controller 2

The third choice of the title menu (`$DC` = 2) opens the screen of bank 7 $CD59. Start checks the 16 pictures (`$0330`...) at $CDA9 with the compare routine $CE97.

- Pointer $CEE1, picture $CF77: sound test (`jmp $D0CB`, then $E470).
- Pointer $CEE3, picture $CF87: ending (bank 6 $9017, the same as after the last round at bank 7 $F40F).
- Pointer $CEE5, picture $CF97: `$DF` = 1, unlimited lives. Bank 6 $AAF3 and $AB0D then skip the decrease of `$49`/`$4A`.

The empty place has the value $13. The nine normal passwords are in the table $CECF.

At $CD73 a new press of B on controller 2 raises the starting round `$30` by one, at most to 9. From 5 on, normal passwords lead to the next area ($CDFF).

To test: watch `$DF`, `$30` and `$48`.

Seen in MesenCE (26 December 2026): the three picture passwords were typed with the controller. Unlimited lives: `$DF` = 1 and the start of WORLD 01. Sound test: the screen SOUND TEST. Ending: a picture of the sky and the sea. Losing a life was not tried.

Seen in MesenCE (26 December 2026): three presses of B on controller 2 on the password screen made `$30` = 3. With the password for unlimited lives the title said WORLD 01, `$30` was still 3 and the game began.
