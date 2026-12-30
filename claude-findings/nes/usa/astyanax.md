# Astyanax (U)

Astyanax (USA).nes

- MD5: ac72a7f485e40843a8ce28136ff670f6
- SHA1: 684d5c6dd88df406af2ee8f4b56efb713e065d03
- SHA256: 258e35984b39aee9110caaa57d334c7c77c53e0183175eb4ac9a3ecf63e63a2b

## Secrets

Press **Start** once first, so that the title says PUSH START BUTTON. Enter one of the codes and press **Start** again.

### Sound test

**Down, Right, Left, Up, Down, Right, Left**, then **Start**. There are 19 numbers.

Confirmed: tried in the emulator.

### Cutscene viewer

**Up, Up, Down, Down, Down, A**, then any button except Start, then **Start**. **Select** chooses one of 8 scenes, **Start** shows it.

Confirmed: tried in the emulator.

### Stage select

**Down, Left, Right, B, B, B**, then any button except Start, then **Start**. **Select** chooses one of 10 stages (2-1 to 6-2), **A** starts it.

Confirmed: tried in the emulator.

### Enemies cannot hurt you

**Up, Up, Up, Down, Left, Right**, then any button except Start, then **Start**. In all games until you switch off or press Reset, touching an enemy or a shot does nothing. Holes should still cost a life.

Confirmed: tried in the emulator.

### A ninth scene

In the cutscene viewer press **B, A, A, B, A, Up, Down**, then **Start**. The viewer shows a scene which is not among the 8 choices: the ending, where the princess thanks Astyanax.

Confirmed: tried in the emulator.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $E0D0, RESET $E000, IRQ $E1C3.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: the controllers are read at bank 7 $E31D. new `$F9`, held `$FB`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secrets on the title screen

Enter one of these on the title screen, then press **Start**:

| Code | What you get |
|---|---|
| **Down, Right, Left, Up, Down, Right, Left** | **sound test** with 19 numbers |
| **Up, Up, Down, Down, Down, A, B** | **cutscene viewer**: Select chooses 1 of 8 scenes, Start shows it |
| **Down, Left, Right, B, B, B, B** | **stage select**: Select chooses 1 of 10 stages, A starts it |
| **Up, Up, Up, Down, Left, Right, Up** | **no hits from enemies** in the game you start next (probably fully invincible) |

The game keeps the last 8 presses in `$055B`-`$0562`. In the last three codes the final button is not checked, so any button except Start will do there.
Each list starts with one more button which is not checked either; the programmers probably meant the codes to be 8 long
(Up+Down+Right+Left twice, Up 3 Down 3 A B, and so on).

Seen in MesenCE (26 December 2026): the sound test (BGM, EFFECT), the cutscene viewer and the stage select all open. The viewer lists **DEMO 3 to DEMO 10** (eight scenes); the stage select lists 2-1 to 6-2 (ten stages), and 3-1 started. Press Start once first, so that the title says PUSH START BUTTON. The code against hits was entered, but no fight was tried.

### Secret: a ninth scene

In the cutscene viewer press **B, A, A, B, A, Up, Down**, then **Start**. The viewer shows a scene which is not among the 8 choices. From code only I cannot say what is in it.

### Where it is in the code

Title codes: bank 6 $8749 (records), $8763 (compares, tables $87B0-$87CF). Sound test $886D, cutscene viewer bank 5 $9481, stage select $9646.
The no-hits code sets bit 0 of `$F0`; $8167 then skips the check for enemies touching you. Ninth scene: $950B, table $951E, scene bank 1 $B7C3.

### Reset

No reset trick.

### Read again in the code (26 December 2026)

The no-hits code: `$F0` bit 0 is tested in one place, $8167 (called once per frame at $8100). That routine goes through the 16 objects at `$0600,x`, compares each one with the player ($EF0C), and on contact takes energy from `$91` ($C52D, table $C5D5) and sets the hit mark in `$76` ($81AC). With the bit set the whole routine is skipped. It is the only caller of $C52D. So nothing that touches you can take energy.

`$91` is also lowered at $D676 (while `$0556` counts, every 8th frame: a slow loss of energy that belongs to an effect in the game) and at $DD78. These two do not look at `$F0`. Nothing clears bit 0 of `$F0` again except the clearing of the memory at Reset.

To test: enter the code, Start: bit 0 of `$F0` = 1. In play walk into the first enemy: `$91` stays the same and `$76` does not get bit 7.

Seen in MesenCE (26 December 2026): the code and one more button, then Start: `$F0` = 1. The first enemy stood still in front of the hero, so no touch happened.

Seen in MesenCE (26 December 2026): title after one Start, viewer code, DEMO SELECT with DEMO 3 to DEMO 10; then the seven buttons and Start: the princess says "I appreciate you risking your life" and tells that Cutie gave her life to free her. Without the seven buttons DEMO 3 came. The scene was watched for about 30 seconds.

Seen in MesenCE (26 December 2026): the code against hits, then the first stage with the hero standing among the enemies. With the code `$91` stayed at $14 (20) through all touches with the skeletons and other enemies. In the same run without the code it fell from $14 to $10, $0D, $0B, $09 and $08.
