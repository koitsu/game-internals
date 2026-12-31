# Pro Yakyuu - Family Stadium (J)

Pro Yakyuu - Family Stadium (Japan).nes

- MD5: 44136ec9b9f08271413ac2194a855129
- SHA1: 5a5eb70fa5eb303e999a5b05b036cffb4b6c9941
- SHA256: 628a9144d2d33e59d3301168d1608d53bf07b6e716ae6888a3fd3a972496463f

## Secrets

### Memory editor of the makers

Two controllers are needed, and controller 1 must be able to press **Up and Down together** (a normal one cannot, unless it is worn out).

1. Hold **Up + Down** on controller 1.
2. On controller 2 press **Right, Left, Down, Up**. A wrong button starts the row again.
3. Press **B** on controller 2.

Small numbers appear at the right edge of the screen: an address in the memory and what is stored there. On controller 2 **Up** and **Down** choose a digit, **Left** and **Right** change it, and **A** writes the number into the memory. **B** hides the numbers again.

Partly confirmed: the numbers appeared in the emulator. Changing the memory comes from reading the code.

## Technical details

Mapper 206, 4x16K PRG, 4x8K CHR. NMI $F062, RESET $F000, IRQ $F000.

Status: **read in the code; the button row was tried in MesenCE.**

`$09`/`$0A` held, `$0B`/`$0C` new. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

Bank 3 $ECF2, called in every frame of the main loop ($F059), in all scenes. `$0183` starts as 1 and must match the new button of controller 2 (`$0C`): 01, 02, 04, 08, while `$09` has both bits of $0C. When it reaches $10 it becomes 0 and stays so. Then B on controller 2 toggles `$0111`.
$ED45: `$12` cursor (0 to 5), `$10`/`$11` address, `$13` value; A stores at $EE11.

The '87 version does not have this code. Famista '89 has the same editor, on a third controller.

### Test notes

`$0183` went from 1 to 0 after the four buttons and B set `$0111` to 0; the numbers were drawn over the title.
