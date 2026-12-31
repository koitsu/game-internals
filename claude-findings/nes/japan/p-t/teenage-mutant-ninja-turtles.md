# Teenage Mutant Ninja Turtles (J)

Teenage Mutant Ninja Turtles (Japan).nes

- MD5: 00201e9b1b2d2c608d3a2bdd7bd64fba
- SHA1: 50f5f0a4b143c98391a1bae8fb7c15bee32a078a
- SHA256: 944f69e76ead428902fbf2c98c0b93a42e78c1856c8ec42e9a0a7968d5fd33a4

## Secrets

### Codes on the title screen

- **Nine lives:** press **Right** 3 times, **B** 3 times, **A** 3 times.
- **Stage select:** press **Left** 3 times, **B** 3 times, **A** 3 times.
- **Both:** press **Left, Right**, then **B** 3 times, **A** 3 times.

Then press **Start** once, wait for SELECT YOUR TURTLE and choose with **A**. If you press **Start** again there, the code is lost.

Confirmed: tried in the emulator.

### The stage select screen

- **Left** and **Right** change the stage.
- **Up** and **Down** change a second number. What it means was not checked.
- **Select** switches "no damage" on and off.
- **B** gives you more lives.
- **A** starts the game.

Confirmed: tried in the emulator.

## Technical details

Mapper 25, 16x16K PRG, 32x8K CHR. NMI $FE2B, RESET $FD86, IRQ $0050.

Status: **from code, not yet run.** The parts at the end were read in the code; the rest of the game was only scanned automatically.

Pad routine: the controllers are read at bank 15 $FF42. Buttons in `$0436`, `$05B0`, `$04`, `$02`, `$00`, `$01`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

Correction: this was the result of the script only. A secret was found later by reading the code; see the end of this file.

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words in the program

These words were found as text: SECRET, STAGE SELECT. They can be part of an ordinary menu; no button code that leads to them was found.

### Secrets: three title codes

Bank 15 $CAF3-$CB20 follows three codes at once (new presses `$38`, positions `$03EC`-`$03EE`; pointers $CAC6; tables $CACC, $CAD6, $CAE0). The result goes to `$25` (table $CAC3 `01 80 81`).

- `$25` bit 0: `$4E` = 9 instead of 2 ($D150).
- `$25` bit 7: stage select screen $D8B5 (called at $D17C; text $0E, bank 14 $8114). `$42` = stage (0 to $0A), `$B4` = second number, `$06D6` = no damage (read at bank 14 $8F2C and bank 15 $EAA4, $EBF4), `$4D`/`$4E` = lives. More settings at $D9ED (`$066F` line, `$066E` value) belong to the weapons.

To test: watch `$25`.

Seen in MesenCE (26 December 2026): the codes were entered on the title (frame 400) and followed by one Start and A. Right x3, B x3, A x3: `$25` = 1 and `$4E` = 9. Left x3, B x3, A x3: `$25` = $80 and STAGE SELECT 1. Left, Right, B x3, A x3: `$25` = $81, STAGE SELECT 1 and `$4E` = 9. A begins the game. With a second Start on SELECT YOUR TURTLE `$25` became 0. A later stage and the settings of the select screen were not tried.
