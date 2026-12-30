# President no Sentaku (J)

President no Sentaku (Japan).nes

- MD5: 1946f4b1f546f20ec087cca3db4f0d5a
- SHA1: cd3bbd566b53ddbf080552e3e6509830702d8ea4
- SHA256: 86949444917cbdfdc131213012a4cdeb1cf96e44e91acce522e7ea10479710ff

## Secrets

### Button codes on the title menu

On the title menu the game counts how often you press **A** and **B**. The order does not matter. Do not wait too long, or the title goes away.

#### Sound test

1. On the title menu press **A** 2 times and **B** 2 times.
2. Press **Start**. SOUND TEST PROGRAM opens.
3. **Left** and **Right** go from music to sound effects, **Up** and **Down** change the number, **A** plays, **B** stops, **Start** leaves.

#### Staff scene

1. On the title menu press **A** 3 times and **B** 3 times.
2. Press **Start**. The names of the makers are shown.

#### Start in a later chapter

1. Put the marker on the first line (new game).
2. Press the buttons for the chapter:
   - Chapter 2: **A** 6 times and **B** 6 times
   - Chapter 3: **A** 10 times and **B** 9 times
   - Chapter 4 (the last): **A** 13 times and **B** 4 times
3. Press **Start**.

#### Extra events

Also with the marker on the first line: **A** 4 times and **B** 4 times, **A** 6 times and **B** 2 times, or **A** 8 times and **B** 2 times, then **Start**. Each one makes a different extra event happen now and then during the game. One of them gives you money. What the other two do exactly is not known.

Confirmed: the sound test, the staff scene and chapters 2, 3 and 4 were tried in the emulator. The three codes for the extra events are accepted, but we did not play long enough to see an event.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $F06D, RESET $FFB0, IRQ $F931.

Status: **from code; tests in MesenCE are noted below.** The parts at the end were read in the code; the rest of the game was only scanned automatically.

Pad routine: the controllers are read at bank 15 $F627. Buttons in `$00`, `$17`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

Correction: this was the result of the script only. A secret was found later by reading the code; see the end of this file.

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It stopped at the places listed below; on a short look they are ordinary (menus, movement, pause or leaving a screen). A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Places with more than one button

- bank 2 $A930: `ldy 00; sbc 0C,x; cmp B61C,x; rol 40AE`

### Words in the program

These words were found as text: SOUND TEST. They can be part of an ordinary menu; no button code that leads to them was found.

### Words compared with memory

Most of these are marks that show if the memory survived a reset (kept high score) or belongs to this game:

- bank 15 $C8B6: "HOT-B"

### Secrets: counted presses on the title menu

Title menu: bank 1 $85DB. `$04` counts A, `$03` counts B, `$5E` is the time limit. After Start:

- Bank 15 $C155: A 2, B 2: sound test $ECE6. A 3, B 3: staff scene ($C5B4, bank 1 $871C).
- Bank 15 $C761 (new game): A 6, B 6: `$6103` = 1. A 10, B 9: `$6103` = 2. A 13, B 4: `$6103` = 3.
- Same place: A 4, B 4: `$6108` = 1. A 6, B 2: `$6108` = 2. A 8, B 2: `$6108` = 4.

`$6108` is used in bank 13 with a chance of 10%: $A321 adds 100 to the money `$6140`; $A33E changes `$614A`; $A3A2 fills `$6286`-`$6288` from the table $A636. The meaning of the last two was not worked out.

To test: watch `$03`, `$04`, `$6103` and `$6108`.

Seen in MesenCE (26 December 2026): after the first Start (menu START / CONTINUE). A x2, B x2: SOUND TEST PROGRAM (`$03` = $64). A x3, B x3: a night picture with a glass of wine (`$03` = 3); the names were not waited for. A x6, B x6: a list of Japanese car makers, `$6103` = 1. A x13, B x4: a list with foreign car makers, `$6103` = 3.

Seen in MesenCE (26 December 2026): A x10, B x9: a list with フィアッド, ルノーウ, ワーケン and ベンズ, `$6103` = 2. A x4, B x4: `$6108` = 1. A x6, B x2: `$6108` = 2. A x8, B x2: `$6108` = 4. The start of the game looks the same as without a code.
