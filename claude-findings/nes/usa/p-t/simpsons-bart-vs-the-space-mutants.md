# The Simpsons - Bart vs. the Space Mutants (U)

Simpsons, The - Bart vs. the Space Mutants (USA) (Rev 1).nes

- MD5: 6240378c2b110fc714465f3f192d6c33
- SHA1: ad3bd4e6329e832a4ef25ce52d33e91ab29d35c8
- SHA256: 889131210f87181d261f2292000f56472dccfa7df9335ef2ec2684655facb87b

Simpsons, The - Bart vs. the Space Mutants (USA).nes

- MD5: fdd25b4ca6dab32a0ed64d40bd5e2cf1
- SHA1: 16178e984a18cecfb0bed8aaa0a5e8e4b4135a9e
- SHA256: 3a7e15090420eca39f8d67c52affeb1a98559380a2d761453cf5c6af9db8351d

## Secrets

### Sound test as an item

One of the things Bart can carry is called SOUND TEST.

1. Play the second level, the shopping mall where you collect hats. Go to its second part, to the seventh screen. The right place is the last bit at the **right edge of that screen**.
2. Jump there with **A** and let go of A. While Bart is in the air, press **Up, B, Down**, one after the other. All three must be done before he lands.
3. A hat falls down, and you have the item SOUND TEST. It is already chosen.
4. **Up** and **Down** choose a number from 1 to 32. **Start** plays it.

By the code you can do it again for one more hat each time.

Confirmed: tried in the emulator. We made the code work at the start of the level; the right place comes from reading the game's code.

### A hidden hat

1. In the same level, one screen before the one above (the sixth screen of the second part), stand in the **middle of the ledge**.
2. Press **A 8 times**. For each jump Bart must look in the right direction when you press A: **left, right, left, right, left, left**. For the last two it does not matter. Land in the middle of the ledge each time.

A hat falls down. This can be repeated.

Confirmed: tried in the emulator. We made the code work at the start of the level; the right place comes from reading the game's code.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $CEDE, RESET $FFF1, IRQ $CF29.

Status: **from code; tests in MesenCE are noted below.** The parts at the end were read in the code; the rest of the game was only scanned automatically.

Pad routine: the controllers are read at bank 7 $D1AA. Buttons in `$0461`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

Correction: this was the result of the script only. A secret was found later by reading the code; see the end of this file.

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words in the program

These words were found as text: SOUND TEST. They can be part of an ordinary menu; no button code that leads to them was found.

### Version: first release

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $CEDE, RESET $C000, IRQ $CF29.

The scan gives the same result as for the first ROM.

The addresses above the version sections are those of `Simpsons, The - Bart vs. the Space Mutants (USA) (Rev 1).nes`.

### Secret: the item SOUND TEST

Addresses for Rev 1. In the first release some of them are a little higher (for example `$058D` instead of `$058C`, `$04F5` instead of `$04F4` and `$DE69` instead of `$DE60`).

Correction: the words are no menu. SOUND TEST is the name of item $0A in the item list (pointers bank 7 $E131, text $E19E).

- Bank 0 $A4C6 is the handler of one special place. While Bart is not on the ground (`$4D` is not equal to `$04F4`), new presses (`$0461` and `$0597`) are compared with $A4C4 `08 40 04` (Up, B, Down; position `$EB`). Landing or a wrong press starts again. When it is complete and `$058C` is 0, item $0A is added ($DE60), so `$058C` becomes 1.
- The handler is in the list of places at bank 0 $A05E (`23 F1 FF C6 A4`). This is entry $19 of the screen list $9E3A, which seems to go by the screen number `$4F`. The first level has entries 0 to $0C, the next group starts at $13. So it is probably a screen in the middle of level 2.
- With the item chosen (`$0592` = $0A), Up and Down change `$058C` from 1 to $20 (bank 7 $E211). Using it plays the sound `$058C` - 1 ($E241).

To test: go to the screen with `$4F` = $19, jump and press Up, B, Down in the air. The exact spot on this screen was not worked out, so try several. Watch `$EB` go to 3 and `$058C` go to 1.

### Read again: the exact places

- The list $9E3A belongs to level `$065E` = 4 (hats). Entry for screen $19 (`$053B`): `F1 FF`, so Bart's X (`$053A`) must be $F1 to $FF, at any height. The handler begins at $A4C7.
- $A4ED also drops a hat (picture $94), every time; the item is added only while `$058C` = 0. $DE60 chooses the item at once.
- **Hidden hat:** handler $A486, screen $18, X $6B to $79, Y $6B or $6C. `$DE` counts the presses of A, `$E3` keeps the direction of each (`$0453` bit 6). `$E3` AND $FC = $AC drops the hat ($A4B7).

Seen in MesenCE (26 December 2026): Rev 1, level reached by a changed program, and the tests for the place replaced by fixed values (PRG $1E297, $1E2CE, $1E2C1). A let go, then Up, B, Down in the air: `$EB` = 1, 2, `$058C` = 1, then SOUND TEST 32 after Down. With A held down during the three presses it did not work. Eight times A with the directions: $A4B7 ran and a hat fell.
