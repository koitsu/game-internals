# North & South - Wakuwaku Nanboku Sensou (J)

North & South - Wakuwaku Nanboku Sensou (Japan).nes

- MD5: 7040a3508acce79073707a23548c3f0c
- SHA1: 3183426f0ee7622d1a053c75381e3421ab38b9bd
- SHA256: e8c80bff0d5eb1fa2f421de0003f57e7d2e9c308fc934ebc64b0825e757e3cf6

## Secrets

### Hidden sound test

1. Switch the game on. Press nothing before the code: one other button blocks it until you switch on again or press Reset.
2. On the opening or title screen press **Up, Up, Down, Down, Left, Right, Left, Right, B, A**.

A music room opens. It has 32 songs and shows the notes while they play.

- **Left** and **Right** choose one of five buttons on the screen, **A** or **B** presses it.
- Quick keys: **Up**, **Down** and **Start** press a button directly, **Select** changes the colours.
- The first button on the screen leaves the room.

Confirmed: tried in the emulator.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $ECC4, RESET $E800, IRQ $EB8C.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: the controllers are read at bank 7 $EBC6. new `$F5`, held `$F7`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: Konami code

In three of the menus before the battle the game watches for **Up, Up, Down, Down, Left, Right, Left, Right, B, A** (bank 6 $BB08, table $BB31). The first wrong press blocks it (`$7B01`).
With the code the game clears ``/`` and the lowest bit of ``, calls another routine and then behaves as if you had pressed A ($BB3B). From code only I cannot say what you get.

Tried in MesenCE (26 December 2026) without success: on the menu with the two flags and the photographer the code was blocked (`$7B01` = 1).

### Read again: a sound test

The code calls bank 6 $A1B1 (only from $BB4D): the sound test. It copies the sound registers from `$0610` on to `$7BF0` to show the notes. Song number `$7BD0`, number of songs `$7BCE` = $20, chosen button `$7BD9` (0 to 4); direct: Start 3, Down 1, Up 4. Button 0 sets `$7BCF` and leaves. Then the game goes on as if A had been pressed.

It is read in three loops of the opening: bank 6 $82C2, $8334 and $845D. `$7B00` counts, `$7B01` other than 0 blocks. Both are cleared at bank 7 $E71F only, at the start of the program. The earlier try came too late: `$7B01` was already 1.

To test: directly after power-on, ten buttons on the first screen: `$7B00` = $0A, `$7BCE` = $20.

Seen in MesenCE (26 December 2026): ten buttons from 90 frames after power-on: `$7B00` = $0A and the sound room with a keyboard picture came. At 8 frames after power-on it was too early (`$7B01` = 1).
