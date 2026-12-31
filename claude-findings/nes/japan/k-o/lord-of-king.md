# The Lord of King (J)

Lord of King, The (Japan).nes

- MD5: 981307ac6aebd18f27a575b5a6814edc
- SHA1: 9945b83bc322872bf309a580bd56c60b747d3c25
- SHA256: b3d0538ca21578d96916ad8ab10d427e9475a5e6182c638cd72ba0848bed84b4

## Secrets

The first four codes are for the title screen. The American version, [Astyanax](../../usa/a-e/astyanax.md), has the same codes.

### Sound test

1. On the title screen press **Down, Right, Left, Up, Down, Right, Left**.
2. Press **Start**. There are 19 numbers to listen to.

Confirmed: tried in the emulator.

### Watch the cutscenes

1. On the title screen press **Up, Up, Down, Down, Down, A, B**.
2. Press **Start**.
3. **Select** chooses one of 8 scenes, **Start** shows it.

There is a **ninth scene**: in this viewer press **B, A, A, B, A, Up, Down**, then **Start**. It shows a woman and a man talking.

Confirmed: tried in the emulator.

### Stage select

1. On the title screen press **Down, Left, Right, B, B, B, B**.
2. Press **Start**.
3. **Select** chooses one of 10 stages, **A** starts it.

Confirmed: tried in the emulator.

### No hits from enemies

In the game you start next, enemies no longer hurt you. Falling into a hole still costs a life.

1. On the title screen press **Up, Up, Up, Down, Left, Right, Up**.
2. Press **Start**.

Confirmed: tried in the emulator.

## Technical details

Mapper 18, 8x16K PRG, 16x8K CHR. NMI $E0D7, RESET $E000, IRQ $E262.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: the controllers are read at bank 7 $E3AB. new `$F9`, held `$FB`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The Japanese version of [Astyanax](../../usa/a-e/astyanax.md), with the same codes.

### Secrets on the title screen

Enter one of these on the title screen, then press **Start**:

| Code | What you get |
|---|---|
| **Down, Right, Left, Up, Down, Right, Left** | **sound test** with 19 numbers |
| **Up, Up, Down, Down, Down, A, B** | **cutscene viewer**: Select chooses 1 of 8 scenes, Start shows it |
| **Down, Left, Right, B, B, B, B** | **stage select**: Select chooses 1 of 10 stages, A starts it |
| **Up, Up, Up, Down, Left, Right, Up** | **no hits from enemies** in the game you start next (holes still kill you) |

The game keeps the last 8 presses in `$055B`-`$0562`. In the last three codes the final button is not checked, so any button except Start will do there.
Each list starts with one more button which is not checked either; the programmers probably meant the codes to be 8 long
(Up+Down+Right+Left twice, Up 3 Down 3 A B, and so on).

### Secret: a ninth scene

In the cutscene viewer press **B, A, A, B, A, Up, Down**, then **Start**. The viewer shows a scene which is not among the 8 choices. It shows a woman and a man talking.

### Where it is in the code

Title codes: bank 6 $878A (tables $87D7-$87F6). Cutscene viewer bank 5 $8F01, stage select $90C9. The no-hits code sets bit 0 of `$F6`. Ninth scene: $8F8E, table $8FA1.
I compared these parts with the American version. The check of `$F6` during play is at bank 0 $8167.

### Reset

No reset trick.

Seen in MesenCE (26 December 2026): the code opens the sound test. Start must be pressed once first to reach the title screen.

Seen in MesenCE (26 December 2026): the menu DEMO SELECT opens, with the numbers 3 to 10. The ninth scene plays too.

Seen in MesenCE (26 December 2026): the menu STAGE SELECT opens, with stages from 2-1 to 6-2.

Seen in MesenCE (26 December 2026): in the same walk through the first room the life bar stayed full with the code (20 hearts). Without it, it fell to 17 and then 16 hearts. A fall into a hole still cost a life. The code sets bit 0 of `$F6`; bank 0 $8167 then skips the test for hits.
