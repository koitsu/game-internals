# Captain Saver (J)

Captain Saver (Japan).nes

- MD5: bd6709962e2d79d69fb9d0d1fb9eca07
- SHA1: 16ad7e7a010f2af8bae6cd7122b68812633f52f3
- SHA256: c2f47c77a6a055810ab62d116aea6b9d94a3a1b69e7a369b0a0df2a35947a60c

## Secrets

### Sound test

A list of the game's music that you can play, with the title SOUND MODE.

You need two controllers.

1. Switch the game on and wait for the title screen.
2. On controller 2, hold **A + B + Left**.
3. Keep holding and press **Start** on controller 1.

In the sound test, use controller 1: **Up** and **Down** choose, **A** plays, **B** stops the music. There are 17 sounds. No way out was found; press Reset.

Confirmed: tried in the emulator.

## Technical details

Mapper 48, 8x16K PRG, 16x8K CHR. NMI $E94D, RESET $E5B1, IRQ $E62C.

Status: **read in the code; tests in MesenCE are noted below.** All places that look at the buttons were read.

Pad routine: the controllers are read at bank 7 $EB4C. `$48` / `$49` = new buttons of controller 1 / 2, `$4A` / `$4B` = held.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: sound test (SOUND MODE)

On the title screen, `$48` (new buttons of controller 1) is tested for Start at bank 7 $ECCA. Then `$4B` (held buttons of controller 2) is tested for $80, $40 and $02 ($ECD0, $ECD6, $ECDC): A, B and Left. If all three are held, $ECF0 stops the music and jumps to $ED94 with A=8, which sets the main state `$18` to 8.

State 8 is entry 8 of the table after $EC61 (`$ED84` -> bank 0 $800C -> $8B8A). Its part 1 ($8C7D) draws the frame and then prints message 4 (`lda #04; jsr $C834` at $8CB5). Message 4 of the table at bank 7 $CD28 is $CD67, SOUND MODE. Part 3 ($8BDB): A plays the number in table $8DC1 for the line `$73` (0 to 16), B stops, Up and Down move the cursor. There is no other exit.

The pad routine at $EB42 reads with ROL. $EB26 puts new presses into `$48`/`$49` and held buttons into `$4A`/`$4B` (controller 1 / controller 2).

### Hidden sound test text

The ROM has the text SOUND MODE with ENEMY next to it (bank 7 $CD69), number 6 or so of the list at $CD30. Correction: it is number 4 of the list, which starts at $CD28, and the buttons that lead to it are described above.

### Words in the program

These words were found as text: SOUND MODE. They can be part of an ordinary menu; see above.

Seen in MesenCE (26 December 2026): SOUND MODE opened with PROLOGUE and STAGE 1 to 6 on the first page; `$18` = 8. The title only listens after the opening (Start skips it).

Read again on 31 December 2026: controller 2 (`$4B`) is looked at only for the sound test. Select in play ($ED37) uses a tank. The password (bank 0 $9A27 to $9B74) is only calculated: there is no list of special passwords. Reset ($E5B1) looks at no buttons and clears the memory. The American version, [Power Blade 2](../../usa/p-t/power-blade-2.md), has the same sound test.
