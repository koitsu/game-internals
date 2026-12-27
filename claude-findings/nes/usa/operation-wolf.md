# Operation Wolf (U)

Operation Wolf (USA).nes

- MD5: a68296d29297d360c14a715d5df7ce3b
- SHA1: 93fb18259cf60bb3b38cd191fa35dd3ecf10d1ca
- SHA256: f072d8fe9c81804b6e641e6845f08ac53e4ce88acf373ef1f7f8fb92259bcbd0

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

A test mode of the developers is left in the game. In it, **Select** ends the stage and **Right** on controller 2 goes on in a menu. No way to switch it on was found.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C0EA, RESET $C010, IRQ $C23C.

Status: **from code, not yet run.**

Pad routine: $FD56. `$F5` / `$F6` controllers 1 and 2 new, `$F7` / `$F8` held. $FB19 reads the light gun into `$14` / `$15`.
A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret codes found

No sequence is compared anywhere, and no combination of held buttons does anything special.

### Leftover: test mode

If `$9B` were not 0, the game would have two more functions:

- **Select** during play ends the stage ($D30B).
- **Right on controller 2** sets `$70` and goes on in a menu ($A4EB in bank 6).

Six places read `$9B`, but no code was found that writes it, so this mode cannot be switched on.

### Other checks

| Where | Buttons | What for |
|---|---|---|
| bank 6 $A2A1 | gun trigger or Start | begin; whichever is used picks gun or controller |
| $D7AA | Start, Select | screen with five settings after beginning with the controller; Select changes the setting |
| $C17F | Start | pause |
| $C417, $C460, bank 6 $AD0C, $AD4C | A, B, trigger | shoot, grenade |
| bank 6 $AB6F to $ABDA | D-pad | move the sight |
| bank 6 $B843 to $BF5B | A, trigger | go on after messages |

### Reset

No button is read there. RAM is cleared.
