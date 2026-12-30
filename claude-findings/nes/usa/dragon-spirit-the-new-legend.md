# Dragon Spirit - The New Legend (U)

Dragon Spirit - The New Legend (USA).nes

- MD5: 3e853bb7b009559ef8824ab27a54d19b
- SHA1: e702ecbdc094c03cd0def87cbd39b8d9d2fbb047
- SHA256: cfa64af416cb3e54e078d09bc0ea42cc6c7476040ee6f41d4d0806f77ef0e0c1

## Secrets

### Sound test

A list of the game's music and sounds that you can play (SOUND TEST).

You need two controllers.

1. On controller 2, hold **A + B + Up** (no other button).
2. Keep holding and switch the console on, or press Reset. SOUND TEST appears instead of the title screen.

In the sound test, use controller 1: **Right** and **Left** change the number, **A** plays it.

Confirmed: tried in the emulator.

### Stage select

Start in any of the 9 areas. It is hidden inside the sound test.

1. Open the sound test as described above.
2. On controller 2, press **Up, Up, B, Down, Down, B**. A new line should appear.
3. On controller 2, press **Right** or **Left** to choose the area.
4. On controller 1, press **Start**.

Confirmed: tried in the emulator.

### 20 lives

1. Start a new game and play the opening stage. It does not matter if you win or die.
2. The story text and one more screen follow. On controller 2, hold **A + B** (no other button).
3. Keep holding until that last screen ends and the first area begins (you can skip it with **Start** on controller 1). The game now shows 20 lives instead of 2.

Confirmed: tried in the emulator. In which part of the second step the buttons must be down exactly was not tested, so hold them all the time.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $CE2C, RESET $FFD1, IRQ $FFD1.

Status: **scanned automatically; the part below that has its own section was then read by hand.** Nothing was run.

Pad routine: the controllers are read at bank 7 $DAA5, bank 7 $DB42. Buttons in `$28`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: sound test at power-on

The game is run by the state number `$36` (tables at bank 7 $CFAF and $CFD2). The start-up code sets it to $10. State $10 is $D326: `lda $2B; cmp #$C8`. `$2B` is controller 2, held (A=80 B=40 Up=08). If it matches exactly, the next state is 2, otherwise 0 (title). The code waits for one screen interrupt first, so the controllers have been read once by then.

State 2 ($CFF5) prints message $9C. Message $9C is entry $4E of the table at bank 0 $A990 and holds the text SOUND TEST. State 3 is the loop: Right/Left change `$034F` from 0 to $36, A stops the music and plays that number.

### Secret: stage select in the sound test

In state 3 the new presses of controller 2, `$29`, are compared with the table at $D10B: `08 08 40 04 04 40` (Up, Up, B, Down, Down, B); `$034D` counts the right ones. After the sixth, `$034E` becomes 1. From then on Right and Left on controller 2 change the area `$47`/`$55` from 0 to 8, and Start on controller 1 sets state $11, the start of an area, with two lives (`$51` = 2). A wrong button sets the count back to 0.

### Secret: 20 lives

After the opening stage (`$47` = $0E) come the states $17, $18, $21 and $22. When state $22 ends, $D529 tests `$2B` for exactly $C0 (A+B on controller 2) and writes $20 to `$51`. `$51` holds the lives as a two-digit decimal number ($D34D prints it with two digits), so this means 20.

### Leftover: test keys on controller 2

The routine at $D9D7 changes weapons and other things in the game with controller 2, but nothing calls it. It cannot be used.

### Result of the automatic scan: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words in the program

These words were found as text: SOUND TEST. They can be part of an ordinary menu; the scan found no button code that leads to them. See the section above, read by hand.

Seen in MesenCE (26 December 2026): SOUND TEST 00 opened, `$36` = 3. The buttons were held through a Reset. Held from power-on they did not work in the test.

Seen in MesenCE (26 December 2026): in the sound test Up, Up, B, Down, Down, B on controller 2 set `$034E` = 1 and a second number, 01, came up. Right three times made it 04, and Start began the game in a desert area.

Seen in MesenCE (26 December 2026): the opening stage was lost without touching anything; the title then said GOLD DRAGON. A + B on controller 2 were held from there on and Start was pressed: AREA 1 THE PALEOZOIC ERA, REST 20, `$51` = $20.
