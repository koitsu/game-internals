# Rainbow Islands - The Story of Bubble Bobble 2 (J)

Rainbow Islands - The Story of Bubble Bobble 2 (Japan).nes

- MD5: 5772b9af3bf7efa401dbf620af591f55
- SHA1: 4353b46dac24244e1f48ec9231631011567c67e3
- SHA256: 4297801650429ff7da7ae6c8a754de45a17b4b2b45f770dfad86e2461509f1a3

## Secrets

### Sound test

1. On the title screen press **Up, Left, Right, Down, A, B, A, Up**. SOUND SELECT opens.
2. **A** goes to the next number, **B** goes back, **Start** plays.

Confirmed: tried in the emulator.

### Choose the round

1. On the title screen press **Left, B, Right, Up, Down, Left, Right, B**.
2. Press **A** to change the number (1 to 7).
3. Press **Start** to begin there.

Confirmed: tried in the emulator.

### All power-ups

This works only once in a game.

1. While you play, press **Start** for a pause.
2. Press **B, A, A, Up, Down, Down, B, Right**.
3. Press **Start** again. You have three power-ups at once. Which ones exactly was not checked; one is a helper that follows you.

Confirmed: tried in the emulator.

### The boss of the eighth island gives up

1. When its boss appears, tap **Select** again and again. It works for about one second, and again each time the boss changes its direction.
2. One hit is now enough.

Confirmed in part: tried in the emulator, but the fight was put together by hand and not reached by playing. One press of Select was seen to work, and the next hit finished the boss. Without Select its energy stayed full. That the whole fight ends with this was not seen: the boss may have a second form.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $E438, RESET $DB4A, IRQ $E481.

Status: **read in the code; tests in MesenCE are noted below.** All places that look at the buttons were read.

Pad routine: the controllers are read at bank 7 $DC8B. `$F5` / `$F6` = new buttons of controller 1 / 2, `$F7` / `$F8` = held.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Words in the program

These words were found as text: SOUND SELECT. They can be part of an ordinary menu; no button code that leads to them was found.

### Secrets: three codes

New presses (`$F7`) go into a list of eight, newest first, at `$05AD`-`$05B4` (bank 7 $D850). $D86A compares it with a table (pointers $D885). The tables are also newest first:

- $D88B `08 80 40 80 04 01 02 08`: sound select ($D7EE), number up to $28.
- $D893 `40 01 02 04 08 01 40 02`: round select ($D8A3). `$05AA` goes up by one, `$0502` is the round.
- $D89B `01 40 04 04 08 80 80 40`: in the pause ($E3F3, $D7CD). `$24` gets its three low bits set. Bit 1 is the helper that follows; bit 2 seems to be speed; the names were not read from the item code. `$05B5` lets it work only once.

To test: watch `$05AA`, `$05FD`, `$24` and `$05B5`.

Seen in MesenCE (26 December 2026): on the title the first code shows SOUND SELECT 00, the second one WORLD 1 (`$05AA` = 1). A game was not started from there.

Seen in MesenCE (26 December 2026): in the pause of WORLD 1X1 the code set `$24` from 0 to 7 and `$05B5` to 1. What the three power-ups do was not seen.

### Select against the boss of world 8

`$0502` is the island, counted from 0. Bank 5 $8040 starts the boss of the island from the table $8052; the last entry is $9F10. Its energy is `$38` = $20 ($9F36). While bit 2 of `$39` is set ($9FE3), $A102 runs: `lda F5; cmp #20; bne; lda #01; sta 38`. So a new press of Select leaves the boss one point of energy. This is counted for $20 pictures of the boss at first and for $18 later (`$45`), and the boss only moves in every second frame, so one press can be missed. The bosses of the other islands have no such code.

Seen in MesenCE (31 December 2026): island and boss set by hand (`$0502` = 7, `$05A8` = 1) and the fade at $9F73 taken out, because it did not end there. Select tapped eight times: $A108 ran once and `$38` went to 0. Control run with Up instead of Select: $A108 did not run, `$38` stayed $20.

The [American version](../../usa/p-t/rainbow-islands-the-story-of-bubble-bobble-2.md) has the same code at the same address.

Read again on 31 December 2026: the other places with `$F5` and `$F7` are the game, the menus, the pause and the record list. Reset ($DB4A) looks at no buttons.
